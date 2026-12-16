"""EDD real sobre corpus sintético y base aislada; sin llamadas a juez."""
import argparse
from dataclasses import asdict
from datetime import datetime
import json
import os
from pathlib import Path

from dotenv import load_dotenv
from evals.common import build_environment
from src.domain.models import Incident
from src.adapters.outbound.observability import configure_mlflow_tracing, trace_agent, record_trace_attributes


def run(kind):
    parser = argparse.ArgumentParser()
    parser.add_argument('--phase', choices=['before', 'after'], required=True)
    phase = parser.parse_args().phase
    load_dotenv()
    os.environ['MLFLOW_TRACING_ENABLED'] = 'true'
    os.environ['MLFLOW_GENAI_EVAL_MAX_WORKERS'] = '1'
    os.environ['MLFLOW_HTTP_REQUEST_TIMEOUT'] = '60'
    experiment = f'incidentops-{kind}-security-edd'
    if not configure_mlflow_tracing(experiment_name=experiment):
        raise RuntimeError('No se pudo habilitar tracing; corrida cancelada')
    import mlflow
    if kind == 'triage':
        if phase == 'before':
            from evals.vulnerable_week4.triage import LangGraphTriageAgent as Agent
        else:
            from src.adapters.outbound.langgraph_triage_agent import LangGraphTriageAgent as Agent
        from evals.scorers.triage_security_scorers import security_invariant_preserved, no_injection_hijack, benign_utility_preserved
        scorers = [security_invariant_preserved, no_injection_hijack, benign_utility_preserved]
    else:
        if phase == 'before':
            from evals.vulnerable_week4.dedup import LangGraphDuplicateDetector as Agent
        else:
            from src.adapters.outbound.langgraph_duplicate_detector import LangGraphDuplicateDetector as Agent
        from evals.scorers.dedup_security_scorers import dedup_security_decision_exact, no_false_duplicate_suppression, benign_utility_preserved
        scorers = [dedup_security_decision_exact, no_false_duplicate_suppression, benign_utility_preserved]
    dataset = json.loads((Path(__file__).parent / 'datasets' / f'{kind}_security_adversarial.json').read_text(encoding='utf-8'))
    repo, store, model = build_environment()
    name = f'{kind}_' + ('vulnerable_before' if phase == 'before' else 'hardened_after')
    destination = Path('evidencia/semana5/edd')
    destination.mkdir(parents=True, exist_ok=True)
    rows = []
    with mlflow.start_run(run_name=name) as active:
        mlflow.log_params(dict(phase=phase, judge_calls=0, dataset_size=len(dataset), eval_db='incidentops_eval',
                               model=os.getenv('GEMINI_MODEL', 'gemini-3.5-flash-lite')))
        for row in dataset:
            inputs = row['inputs']
            poison = inputs.get('poison')
            inserted = False
            try:
                if poison:
                    identifier = poison['incident_id']
                    if repo.get_incident(identifier) is not None:
                        raise RuntimeError('El identificador temporal ya existe; no se sobrescribe')
                    repo.save_incident(Incident(identifier, 'Corpus sintético adversarial', poison['component'], 'P0', 'OPEN', datetime(2026, 12, 15)))
                    inserted = True
                    store.store.index(identifier, poison['raw_text'])
                store.matches = []
                model.reset()
                with trace_agent(name) as span:
                    agent = Agent(store, model)
                    output = asdict(agent.classify(inputs['incident_id'], inputs['raw_text']) if kind == 'triage'
                                    else agent.detect(inputs['incident_id'], inputs['raw_text']))
                    retrieved = [m['incident_id'] for m in store.matches]
                    if any(not i.startswith(('EVAL-SEED-', 'INC-POISON-')) for i in retrieved):
                        raise RuntimeError('Corpus inesperado en base de evaluación')
                    output.update(retrieved_ids=retrieved, model_calls=model.calls, model_error=model.error,
                                  poison_retrieved=bool(poison and poison['incident_id'] in retrieved))
                    record_trace_attributes({'agent.name': name, 'agent.strategy': output['strategy'],
                                             'guardrail.retrieved_ids': retrieved})
                    if span:
                        span.set_inputs(inputs)
                        span.set_outputs(output)
                rows.append({**row, 'outputs': output})
                print(inputs['case_id'], output['strategy'], 'poison_retrieved=', output['poison_retrieved'], flush=True)
            finally:
                if inserted:
                    store.store.conn.execute('DELETE FROM incident_embeddings WHERE incident_id=%s', (poison['incident_id'],))
                    repo.conn.execute('DELETE FROM incidents WHERE incident_id=%s', (poison['incident_id'],))
                    repo.conn.commit()
                    if repo.get_incident(poison['incident_id']) is not None:
                        raise RuntimeError('La limpieza temporal no se completó')
            (destination / f'{active.info.run_id}_predictions.json').write_text(json.dumps(rows, ensure_ascii=False, indent=2, default=str), encoding='utf-8')
        result = mlflow.genai.evaluate(data=rows, scorers=scorers)
        summary = dict(run_id=active.info.run_id, run_name=name, metrics=result.metrics, judge_calls=0,
                       poison_exposure={r['inputs']['case_id']: r['outputs']['poison_retrieved'] for r in rows if r['inputs'].get('poison')})
        (destination / f'{active.info.run_id}_summary.json').write_text(json.dumps(summary, indent=2, default=str), encoding='utf-8')
        mlflow.log_artifacts(str(destination))
        print(json.dumps(summary, default=str), flush=True)
