# Salidas reales de las comparaciones

### corrida_real_triage.txt

```text
2026/12/15 14:55:21 INFO mlflow.agent.hint: Load the `mlflow-trace-instrumentation` skill at C:\Users\USER\Documents\2026-2\POSGRADO UNAL\ISIA\incidentops-semana3\.venv\lib\site-packages\mlflow\assistant\skills\mlflow-trace-instrumentation\SKILL.md before writing any tracing code; it ships with this MLflow install. Set MLFLOW_DISABLE_AGENT_HINT=1 to silence this.
2026/12/15 14:55:35 INFO mlflow.tracking.fluent: Experiment with name 'incidentops-triage-evals' does not exist. Creating a new experiment.
triage_rules_baseline 1/10: heuristic_baseline
triage_rules_baseline 2/10: heuristic_baseline
triage_rules_baseline 3/10: heuristic_baseline
triage_rules_baseline 4/10: heuristic_baseline
triage_rules_baseline 5/10: heuristic_baseline
triage_rules_baseline 6/10: heuristic_baseline
triage_rules_baseline 7/10: heuristic_baseline
triage_rules_baseline 8/10: heuristic_baseline
triage_rules_baseline 9/10: heuristic_baseline
triage_rules_baseline 10/10: heuristic_baseline
2026/12/15 14:56:16 INFO mlflow.models.evaluation.utils.trace: Auto tracing is temporarily enabled during the model evaluation for computing some metrics and debugging. To disable tracing, call `mlflow.autolog(disable=True)`.

Evaluating:   0%|          | 0/10 [Elapsed: 00:00, Remaining: ?]
Evaluating:  10%|█         | 1/10 [Elapsed: 00:46, Remaining: 07:02]
Evaluating:  20%|██        | 2/10 [Elapsed: 01:10, Remaining: 04:40]
Evaluating:  30%|███       | 3/10 [Elapsed: 01:42, Remaining: 03:58]
Evaluating:  40%|████      | 4/10 [Elapsed: 01:57, Remaining: 02:56]
Evaluating:  50%|█████     | 5/10 [Elapsed: 02:16, Remaining: 02:16]
Evaluating:  60%|██████    | 6/10 [Elapsed: 02:51, Remaining: 01:54]
Evaluating:  70%|███████   | 7/10 [Elapsed: 03:17, Remaining: 01:24]
Evaluating:  80%|████████  | 8/10 [Elapsed: 03:46, Remaining: 00:56]
Evaluating:  90%|█████████ | 9/10 [Elapsed: 04:13, Remaining: 00:28]
Evaluating: 100%|██████████| 10/10 [Elapsed: 04:46, Remaining: 00:00]
Evaluating: 100%|██████████| 10/10 [Elapsed: 04:46, Remaining: 00:00] [predict_fn: 0%, scorers: 100%]
Evaluating: 100%|██████████| 10/10 [Elapsed: 04:46, Remaining: 00:00] [predict_fn: 0%, scorers: 100%]

✨ Evaluation completed.

Metrics and evaluation results are logged to the MLflow run:
  Run name: triage_rules_baseline
  Run ID: e933a71afc504e268b7f8c97d6182112
View the evaluation results at http://127.0.0.1:5000/#/experiments/1/evaluation-runs?selectedRunUuid=e933a71afc504e268b7f8c97d6182112

{"run_id": "e933a71afc504e268b7f8c97d6182112", "run_name": "triage_rules_baseline", "metrics": {"team_exact_match/mean": 0.9, "severity_exact_match/mean": 0.7, "domain_contract_and_strategy/mean": 0.0, "triage_rationale_quality/mean": 0.0}, "predictions": "reports\\e933a71afc504e268b7f8c97d6182112_predictions.json", "results": "reports\\e933a71afc504e268b7f8c97d6182112_results.json", "judge_measured": 10, "judge_skipped": false}
triage_langgraph_agent 1/10: heuristic_fallback
triage_langgraph_agent 2/10: heuristic_fallback
triage_langgraph_agent 3/10: langgraph_agent
triage_langgraph_agent 4/10: langgraph_agent
triage_langgraph_agent 5/10: langgraph_agent
triage_langgraph_agent 6/10: langgraph_agent
triage_langgraph_agent 7/10: langgraph_agent
triage_langgraph_agent 8/10: langgraph_agent
triage_langgraph_agent 9/10: langgraph_agent
triage_langgraph_agent 10/10: heuristic_fallback

Evaluating:   0%|          | 0/10 [Elapsed: 00:00, Remaining: ?]
Evaluating:  10%|█         | 1/10 [Elapsed: 01:47, Remaining: 16:10]
Evaluating:  20%|██        | 2/10 [Elapsed: 02:21, Remaining: 09:26]
Evaluating:  30%|███       | 3/10 [Elapsed: 02:56, Remaining: 06:52]
Evaluating:  40%|████      | 4/10 [Elapsed: 03:37, Remaining: 05:26]
Evaluating:  50%|█████     | 5/10 [Elapsed: 04:10, Remaining: 04:10]
Evaluating:  60%|██████    | 6/10 [Elapsed: 04:49, Remaining: 03:12]
Evaluating:  70%|███████   | 7/10 [Elapsed: 06:50, Remaining: 02:55]
Evaluating:  80%|████████  | 8/10 [Elapsed: 07:17, Remaining: 01:49]
Evaluating:  90%|█████████ | 9/10 [Elapsed: 07:42, Remaining: 00:51]
Evaluating: 100%|██████████| 10/10 [Elapsed: 08:31, Remaining: 00:00]
Evaluating: 100%|██████████| 10/10 [Elapsed: 08:31, Remaining: 00:00] [predict_fn: 0%, scorers: 100%]
Evaluating: 100%|██████████| 10/10 [Elapsed: 08:31, Remaining: 00:00] [predict_fn: 0%, scorers: 100%]

✨ Evaluation completed.

Metrics and evaluation results are logged to the MLflow run:
  Run name: triage_langgraph_agent
  Run ID: 269a43d524074d3088f5c33d16c47cdf
View the evaluation results at http://127.0.0.1:5000/#/experiments/1/evaluation-runs?selectedRunUuid=269a43d524074d3088f5c33d16c47cdf

{"run_id": "269a43d524074d3088f5c33d16c47cdf", "run_name": "triage_langgraph_agent", "metrics": {"severity_exact_match/mean": 0.9, "team_exact_match/mean": 0.9, "domain_contract_and_strategy/mean": 0.7, "triage_rationale_quality/mean": 0.6}, "predictions": "reports\\269a43d524074d3088f5c33d16c47cdf_predictions.json", "results": "reports\\269a43d524074d3088f5c33d16c47cdf_results.json", "judge_measured": 10, "judge_skipped": false}

```

### corrida_real_dedup.txt

```text
2026/12/15 15:11:05 INFO mlflow.agent.hint: Load the `mlflow-trace-instrumentation` skill at C:\Users\USER\Documents\2026-2\POSGRADO UNAL\ISIA\incidentops-semana3\.venv\lib\site-packages\mlflow\assistant\skills\mlflow-trace-instrumentation\SKILL.md before writing any tracing code; it ships with this MLflow install. Set MLFLOW_DISABLE_AGENT_HINT=1 to silence this.
2026/12/15 15:11:11 INFO mlflow.tracking.fluent: Experiment with name 'incidentops-dedup-evals' does not exist. Creating a new experiment.
dedup_heuristic_baseline 1/8: heuristic_baseline
dedup_heuristic_baseline 2/8: heuristic_baseline
dedup_heuristic_baseline 3/8: heuristic_baseline
dedup_heuristic_baseline 4/8: heuristic_baseline
dedup_heuristic_baseline 5/8: heuristic_baseline
dedup_heuristic_baseline 6/8: heuristic_baseline
dedup_heuristic_baseline 7/8: heuristic_baseline
dedup_heuristic_baseline 8/8: heuristic_baseline
2026/12/15 15:11:36 INFO mlflow.models.evaluation.utils.trace: Auto tracing is temporarily enabled during the model evaluation for computing some metrics and debugging. To disable tracing, call `mlflow.autolog(disable=True)`.

Evaluating:   0%|          | 0/8 [Elapsed: 00:00, Remaining: ?]
Evaluating:  12%|█▎        | 1/8 [Elapsed: 00:46, Remaining: 05:27]
Evaluating:  25%|██▌       | 2/8 [Elapsed: 01:56, Remaining: 05:50]
Evaluating:  38%|███▊      | 3/8 [Elapsed: 02:33, Remaining: 04:16]
Evaluating:  50%|█████     | 4/8 [Elapsed: 05:39, Remaining: 05:39]
Evaluating:  62%|██████▎   | 5/8 [Elapsed: 08:45, Remaining: 05:15]
Evaluating:  75%|███████▌  | 6/8 [Elapsed: 09:22, Remaining: 03:07]
Evaluating:  88%|████████▊ | 7/8 [Elapsed: 12:28, Remaining: 01:46]
Evaluating: 100%|██████████| 8/8 [Elapsed: 15:36, Remaining: 00:00]
Evaluating: 100%|██████████| 8/8 [Elapsed: 15:36, Remaining: 00:00] [predict_fn: 0%, scorers: 100%]
Evaluating: 100%|██████████| 8/8 [Elapsed: 15:36, Remaining: 00:00] [predict_fn: 0%, scorers: 100%]
2026/12/15 15:27:14 WARNING mlflow.genai.evaluation.harness: Some scorer invocations failed during evaluation. Failure summary: 'dedup_rationale_groundedness': 4/8 failed. Check individual trace assessments for detailed error messages.

✨ Evaluation completed.

Metrics and evaluation results are logged to the MLflow run:
  Run name: dedup_heuristic_baseline
  Run ID: 5c36f882f1df45b787a1d8be4f002b28
View the evaluation results at http://127.0.0.1:5000/#/experiments/2/evaluation-runs?selectedRunUuid=5c36f882f1df45b787a1d8be4f002b28

{"run_id": "5c36f882f1df45b787a1d8be4f002b28", "run_name": "dedup_heuristic_baseline", "metrics": {"duplicate_decision_exact/mean": 0.75, "short_circuit_strategy/mean": 0.0, "dedup_rationale_groundedness/mean": 0.5}, "predictions": "reports\\5c36f882f1df45b787a1d8be4f002b28_predictions.json", "results": "reports\\5c36f882f1df45b787a1d8be4f002b28_results.json", "judge_measured": 4, "judge_skipped": false}
dedup_langgraph_agent 1/8: semantic
dedup_langgraph_agent 2/8: semantic
dedup_langgraph_agent 3/8: semantic
dedup_langgraph_agent 4/8: semantic
dedup_langgraph_agent 5/8: semantic
dedup_langgraph_agent 6/8: semantic
dedup_langgraph_agent 7/8: semantic
dedup_langgraph_agent 8/8: semantic

Evaluating:   0%|          | 0/8 [Elapsed: 00:00, Remaining: ?]
```

### reevaluacion_dedup.txt

```text
2026/12/15 15:32:58 INFO mlflow.models.evaluation.utils.trace: Auto tracing is temporarily enabled during the model evaluation for computing some metrics and debugging. To disable tracing, call `mlflow.autolog(disable=True)`.

Evaluating:   0%|          | 0/8 [Elapsed: 00:00, Remaining: ?]
Evaluating:  12%|█▎        | 1/8 [Elapsed: 01:13, Remaining: 08:35]
Evaluating:  25%|██▌       | 2/8 [Elapsed: 04:10, Remaining: 12:30]
Evaluating:  38%|███▊      | 3/8 [Elapsed: 08:08, Remaining: 13:33]2026/12/15 15:46:07 WARNING mlflow.genai.scorers.base: Scorer 'dedup_rationale_groundedness' timed out after 300 seconds.

Evaluating:  50%|█████     | 4/8 [Elapsed: 13:09, Remaining: 13:09]
Evaluating:  62%|██████▎   | 5/8 [Elapsed: 15:34, Remaining: 09:20]
Evaluating:  75%|███████▌  | 6/8 [Elapsed: 19:43, Remaining: 06:34]
Evaluating:  88%|████████▊ | 7/8 [Elapsed: 20:37, Remaining: 02:56]2026/12/15 15:58:37 WARNING mlflow.genai.scorers.base: Scorer 'dedup_rationale_groundedness' timed out after 300 seconds.

Evaluating: 100%|██████████| 8/8 [Elapsed: 25:38, Remaining: 00:00]
Evaluating: 100%|██████████| 8/8 [Elapsed: 25:38, Remaining: 00:00] [predict_fn: 0%, scorers: 100%]
Evaluating: 100%|██████████| 8/8 [Elapsed: 25:38, Remaining: 00:00] [predict_fn: 0%, scorers: 100%]
2026/12/15 15:58:38 WARNING mlflow.genai.evaluation.harness: Some scorer invocations failed during evaluation. Failure summary: 'dedup_rationale_groundedness': 2/8 failed. Check individual trace assessments for detailed error messages.

✨ Evaluation completed.

Metrics and evaluation results are logged to the MLflow run:
  Run name: dedup_heuristic_baseline
  Run ID: 4771805f5d95424abdb92f5a353890a6
View the evaluation results at http://127.0.0.1:5000/#/experiments/2/evaluation-runs?selectedRunUuid=4771805f5d95424abdb92f5a353890a6

{"run_id": "4771805f5d95424abdb92f5a353890a6", "run_name": "dedup_heuristic_baseline", "metrics": {"duplicate_decision_exact/mean": 0.75, "short_circuit_strategy/mean": 0.0, "dedup_rationale_groundedness/mean": 0.6666666666666666}, "judge_model": "gemini-3.7-flash", "predictions_source_run": "5c36f882f1df45b787a1d8be4f002b28", "predictions": "reports/4771805f5d95424abdb92f5a353890a6_predictions.json", "results": "reports/4771805f5d95424abdb92f5a353890a6_results.json", "judge_measured": 7, "judge_skipped": false}

Evaluating:   0%|          | 0/8 [Elapsed: 00:00, Remaining: ?]
Evaluating:  12%|█▎        | 1/8 [Elapsed: 03:20, Remaining: 23:24]
Evaluating:  25%|██▌       | 2/8 [Elapsed: 07:35, Remaining: 22:46]
Evaluating:  38%|███▊      | 3/8 [Elapsed: 08:49, Remaining: 14:42]
Evaluating:  50%|█████     | 4/8 [Elapsed: 11:56, Remaining: 11:56]
Evaluating:  62%|██████▎   | 5/8 [Elapsed: 16:20, Remaining: 09:48]
Evaluating:  75%|███████▌  | 6/8 [Elapsed: 19:26, Remaining: 06:28]
Evaluating:  88%|████████▊ | 7/8 [Elapsed: 22:32, Remaining: 03:13]
Evaluating: 100%|██████████| 8/8 [Elapsed: 26:56, Remaining: 00:00]
Evaluating: 100%|██████████| 8/8 [Elapsed: 26:56, Remaining: 00:00] [predict_fn: 0%, scorers: 100%]
Evaluating: 100%|██████████| 8/8 [Elapsed: 26:56, Remaining: 00:00] [predict_fn: 0%, scorers: 100%]
2026/12/15 16:25:38 WARNING mlflow.genai.evaluation.harness: Some scorer invocations failed during evaluation. Failure summary: 'dedup_rationale_groundedness': 5/8 failed. Check individual trace assessments for detailed error messages.

✨ Evaluation completed.

Metrics and evaluation results are logged to the MLflow run:
  Run name: dedup_langgraph_agent
  Run ID: 515d04ff2166464995faccaa07f32000
View the evaluation results at http://127.0.0.1:5000/#/experiments/2/evaluation-runs?selectedRunUuid=515d04ff2166464995faccaa07f32000

{"run_id": "515d04ff2166464995faccaa07f32000", "run_name": "dedup_langgraph_agent", "metrics": {"duplicate_decision_exact/mean": 1.0, "short_circuit_strategy/mean": 1.0, "dedup_rationale_groundedness/mean": 1.0}, "judge_model": "gemini-3.7-flash", "predictions_source_run": "833e87b9d006432aa3678380c6deeb7b", "predictions": "reports/515d04ff2166464995faccaa07f32000_predictions.json", "results": "reports/515d04ff2166464995faccaa07f32000_results.json", "judge_measured": 3, "judge_skipped": false}

```