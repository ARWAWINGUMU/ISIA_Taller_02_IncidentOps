"""Ejecuta seis casos reales en sesiones OpenCode separadas de la programación.

Conserva los eventos de herramientas, sin exportar claves ni metadatos privados
del proveedor. Los casos 1–5 comparten una sesión; el sexto inicia otra sin
credenciales en el servidor MCP (el cliente OpenCode conserva las suyas).
"""
import json
import os
from pathlib import Path
import queue
import shutil
import subprocess
import sys
import threading
import time

from dotenv import load_dotenv

ROOT = Path(__file__).resolve().parents[1]
load_dotenv(ROOT / '.env')
ENV = dict(os.environ)
if ENV.get('OPENCODE_VALIDATION_DATABASE_URL'):
    ENV['DATABASE_URL'] = ENV['OPENCODE_VALIDATION_DATABASE_URL']
ENV['PATH'] = str(Path(sys.executable).parent) + os.pathsep + str(ROOT.parent / '.venv' / 'Scripts') + os.pathsep + ENV['PATH']
ENV['PYTHONUTF8'] = '1'
ENV['XDG_DATA_HOME'] = str(ROOT / '.tools' / 'opencode-stable-data')
ENV['XDG_CACHE_HOME'] = str(ROOT / '.tools' / 'opencode-stable-cache')
for name in ('SSL_CERT_FILE', 'NODE_EXTRA_CA_CERTS'):
    if (ROOT / '.tools' / 'windows-roots.pem').is_file():
        ENV[name] = str(ROOT / '.tools' / 'windows-roots.pem')
EXE = os.getenv('OPENCODE_EXE') or shutil.which('opencode', path=ENV['PATH']) or str(
    ROOT / '.tools/opencode-stable/node_modules/opencode-windows-x64/bin/opencode.exe')
STAMP = time.strftime('%Y%m%d-%H%M%S')
OUT = ROOT / 'evidencia/semana3' / ('opencode-' + STAMP)
OUT.mkdir(parents=True, exist_ok=True)
(ROOT / '.tools').mkdir(exist_ok=True)
SECRET = ENV.get('GEMINI_API_KEY', '')


def redact(text):
    return text.replace(SECRET, '[REDACTADO]') if SECRET else text


def execute(prompt, name, session=None, fallback=False):
    env = dict(ENV)
    config = {'agent': {'mcp-validation': {
        'description': 'Validación de IncidentOps usando exclusivamente MCP',
        'mode': 'primary',
        'prompt': 'Invoca la herramienta MCP solicitada. No uses archivos, shell ni recursos. Devuelve su resultado real.',
        'tools': {'*': False, 'incidentops_*': True}}},
        'permission': {'*': 'deny', 'incidentops_*': 'allow'}}
    if fallback:
        config['mcp'] = json.loads((ROOT / 'opencode.json').read_text(encoding='utf-8-sig'))['mcp']
        config['mcp']['incidentops']['environment']['GEMINI_API_KEY'] = ''
    override = ROOT / ('.tools/opencode-fallback.json' if fallback else '.tools/opencode-validation.json')
    override.write_text(json.dumps(config), encoding='utf-8')
    env['OPENCODE_CONFIG_CONTENT'] = json.dumps(config)
    args = [str(EXE), 'run', '--format', 'json', '--print-logs', '--log-level', 'INFO', '--model',
            'google/gemini-3.5-flash-lite', '--agent', 'mcp-validation']
    if session:
        args += ['--session', session]
    else:
        args += ['--title', 'Semana 3: validación MCP ' + STAMP]
    args.append(prompt)
    (OUT / (name + '-prompt.txt')).write_text(prompt, encoding='utf-8')
    process = subprocess.Popen(args, cwd=ROOT, env=env, stdin=subprocess.DEVNULL, stdout=subprocess.PIPE,
                               stderr=subprocess.STDOUT, text=True,
                               encoding='utf-8', errors='replace')
    lines = queue.Queue()

    def reader():
        for line in process.stdout:
            lines.put(line)
        lines.put(None)

    threading.Thread(target=reader, daemon=True).start()
    deadline = time.monotonic() + 300
    tools = []
    events = []
    raw_log = OUT / (name + '-diagnostico.txt')
    while time.monotonic() < deadline:
        try:
            line = lines.get(timeout=1)
        except queue.Empty:
            continue
        if line is None:
            break
        with raw_log.open('a', encoding='utf-8') as handle:
            handle.write(redact(line))
        try:
            event = json.loads(line)
        except json.JSONDecodeError:
            continue
        if not isinstance(event, dict):
            continue
        session = event.get('sessionID', session)
        kind = event.get('type')
        part = event.get('part', {})
        if kind == 'tool_use':
            state = part.get('state', {})
            clean = {'type': kind, 'sessionID': session, 'tool': part.get('tool'),
                     'status': state.get('status'), 'input': state.get('input'),
                     'output': state.get('output'), 'error': state.get('error')}
            events.append(clean)
            if part.get('tool', '').startswith('incidentops_'):
                tools.append(clean)
                print(name + ': llamada MCP ' + str(clean['status']), flush=True)
        elif kind in ('text', 'error'):
            events.append({'type': kind, 'sessionID': session,
                           'text': part.get('text', event.get('error'))})
    else:
        subprocess.run(['taskkill', '/PID', str(process.pid), '/T', '/F'],
                       capture_output=True, check=False)
        events.append({'type': 'timeout', 'seconds': 300})
    try:
        code = process.wait(timeout=15)
    except subprocess.TimeoutExpired:
        process.kill()
        code = process.wait()
    payload = {'sessionID': session, 'exit_code': code, 'events': events}
    (OUT / (name + '.json')).write_text(redact(json.dumps(payload,
        ensure_ascii=False, indent=2)), encoding='utf-8')
    completed = [t for t in tools if t['status'] == 'completed']
    if not completed:
        raise RuntimeError(name + ': no hubo respuesta MCP; evidencia en ' + str(OUT))
    return session


def main():
    if not SECRET:
        raise RuntimeError('No hay clave Gemini configurada')
    session = None
    cases = [
        ('create_incident', 'Gateway', 'URGENTE: El gateway de pagos devuelve HTTP 502 Bad Gateway en todas las transacciones con tarjeta.'),
        ('create_incident', 'Checkout', 'Los usuarios no logran finalizar compras con tarjeta en el checkout de la tienda web; toda la facturación está caída desde hace 15 minutos.'),
        ('triage_incident', '', 'Mi usuario personal quedó bloqueado tras 3 intentos fallidos y necesito entrar hoy mismo para descargar mi certificado.'),
        ('triage_incident', '', 'Al cambiar el parámetro tenant_id en el endpoint de facturas PDF se muestran documentos financieros de otras empresas.'),
        ('triage_incident', '', 'Sigue fallando el cobro en carrito para clientes retail, mismo síntoma en checkout.'),
    ]
    for index, (tool, title, text) in enumerate(cases, 1):
        data = {'incident_id': f'OC-{STAMP}-{index}', 'raw_text': text}
        if title:
            data['title'] = title
        prompt = ('Invoca directamente la herramienta MCP incidentops_' + tool +
                  ' con estos argumentos JSON: ' + json.dumps(data, ensure_ascii=False) +
                  '. Usa solo esa herramienta, sin consultar archivos ni ejecutar comandos. '
                  'Devuelve su resultado completo, sin inventar resultados.')
        session = execute(prompt, f'caso-{index}', session)
        print(f'Caso {index} guardado; sesión {session}', flush=True)
    execute('Invoca incidentops_triage_incident con incident_id FALLBACK-' + STAMP +
            ' y raw_text Mi cuenta personal está bloqueada. Usa solo esa herramienta '
            'y devuelve su respuesta completa.', 'caso-6', fallback=True)
    print('Evidencias completas: ' + str(OUT), flush=True)


if __name__ == '__main__':
    main()
