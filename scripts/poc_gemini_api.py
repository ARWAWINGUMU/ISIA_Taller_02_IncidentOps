"""Comprueba Gemini sin mostrar la clave ni guardar vectores en disco."""
import os
import sys

import truststore

truststore.inject_into_ssl()

from google import genai  # noqa: E402 - TLS del sistema antes de importar el SDK.


def main():
    if not os.getenv('GEMINI_API_KEY'):
        print('GEMINI_API_KEY no está configurada.', file=sys.stderr)
        return 1
    model = os.getenv('GEMINI_EMBEDDING_MODEL', 'gemini-embedding-001')
    try:
        client = genai.Client()
        result = client.models.embed_content(model=model, contents='Prueba de conexión de IncidentOps')
        if not result.embeddings:
            raise ValueError('El proveedor no devolvió embeddings')
        print(f'Conexión correcta. Modelo: {model}; vectores: {len(result.embeddings)}')
    except Exception as exc:
        cause = exc.__cause__ or exc.__context__
        detail = str(exc).replace(os.environ['GEMINI_API_KEY'], '[REDACTADO]')
        print('Detalle:', detail[:400], file=sys.stderr)
        print(f'No se pudo comprobar Gemini ({type(exc).__name__}; causa: {type(cause).__name__ if cause else "no informada"}). Revisa la clave, el modelo y la red.', file=sys.stderr)
        return 1
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
