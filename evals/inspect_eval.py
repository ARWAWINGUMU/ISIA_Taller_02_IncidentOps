"""Exporta las corridas y las filas originales desde MLflow a un informe local."""
import argparse
import json
import os
from pathlib import Path
from mlflow.tracking import MlflowClient


def inspect_experiment(experiment, output, run_name=None):
    client = MlflowClient(tracking_uri=os.getenv("MLFLOW_TRACKING_URI", "http://127.0.0.1:5000"))
    exp = client.get_experiment_by_name(experiment)
    if exp is None:
        raise ValueError("El experimento todavía no existe")
    runs = client.search_runs([exp.experiment_id], order_by=["attributes.start_time DESC"], max_results=30)
    lines = [f"# Reporte real de {experiment}", "", "No incluye veredictos humanos generados automáticamente.", ""]
    records = []
    for run in runs:
        name = run.data.tags.get("mlflow.runName")
        if run_name and name != run_name:
            continue
        record = dict(run_id=run.info.run_id, run_name=name, status=run.info.status, metrics=run.data.metrics, params=run.data.params)
        records.append(record)
        lines += [f"## {name} — {run.info.run_id}", "", "```json", json.dumps(record, ensure_ascii=False, indent=2), "```", ""]
        artifacts = client.list_artifacts(run.info.run_id)
        reconciled = [a for a in artifacts if a.path.endswith("_reconciled_results.json")]
        if reconciled:
            artifacts = reconciled
            lines += ["Cobertura y filas reconciliadas contra assessments aceptados por MLflow; el artefacto original se conserva.", ""]
        for artifact in artifacts:
            if artifact.path.endswith("_results.json"):
                path = client.download_artifacts(run.info.run_id, artifact.path)
                rows = json.loads(Path(path).read_text(encoding="utf-8"))
                for row in rows:
                    lines += [f"### {row['inputs']['case_id']}", "", "```json", json.dumps(row, ensure_ascii=False, indent=2), "```", ""]
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text("\n".join(lines), encoding="utf-8")
    output.with_suffix(".json").write_text(json.dumps(records, ensure_ascii=False, indent=2), encoding="utf-8")
    print(f"Exportadas {len(records)} corridas a {output}")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--experiment", required=True)
    parser.add_argument("--run-name")
    parser.add_argument("--output", type=Path, default=Path("evals/triage_report.md"))
    args = parser.parse_args()
    inspect_experiment(args.experiment, args.output, args.run_name)


if __name__ == "__main__":
    main()
