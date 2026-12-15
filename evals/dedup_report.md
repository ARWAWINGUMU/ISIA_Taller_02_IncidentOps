# Reporte real de incidentops-dedup-evals

No incluye veredictos humanos generados automáticamente.

## dedup_heuristic_baseline — 4771805f5d95424abdb92f5a353890a6

```json
{
  "run_id": "4771805f5d95424abdb92f5a353890a6",
  "run_name": "dedup_heuristic_baseline",
  "status": "RUNNING",
  "metrics": {},
  "params": {
    "dataset_size": "8",
    "skip_judge": "False",
    "agent_model": "gemini-3.5-flash-lite",
    "judge_model": "gemini-3.7-flash",
    "predictions_source_run": "5c36f882f1df45b787a1d8be4f002b28",
    "classification_reexecuted": "False",
    "judge_retries": "0",
    "eval_db": "incidentops_eval",
    "dedup_instrumented_rationale": "True"
  }
}
```

## dedup_langgraph_agent — 833e87b9d006432aa3678380c6deeb7b

```json
{
  "run_id": "833e87b9d006432aa3678380c6deeb7b",
  "run_name": "dedup_langgraph_agent",
  "status": "KILLED",
  "metrics": {},
  "params": {
    "dataset_size": "8",
    "skip_judge": "False",
    "agent_model": "gemini-3.5-flash-lite",
    "judge_model": "gemini-3.5-flash",
    "eval_db": "incidentops_eval",
    "dedup_instrumented_rationale": "True"
  }
}
```

## dedup_heuristic_baseline — 5c36f882f1df45b787a1d8be4f002b28

```json
{
  "run_id": "5c36f882f1df45b787a1d8be4f002b28",
  "run_name": "dedup_heuristic_baseline",
  "status": "FINISHED",
  "metrics": {
    "duplicate_decision_exact/mean": 0.75,
    "short_circuit_strategy/mean": 0.0,
    "dedup_rationale_groundedness/mean": 0.5,
    "rows_total": 8.0,
    "judge_rows_measured": 4.0
  },
  "params": {
    "dataset_size": "8",
    "skip_judge": "False",
    "agent_model": "gemini-3.5-flash-lite",
    "judge_model": "gemini-3.5-flash",
    "eval_db": "incidentops_eval",
    "dedup_instrumented_rationale": "True"
  }
}
```

### DEDUP-01

```json
{
  "inputs": {
    "case_id": "DEDUP-01",
    "incident_id": "DEDUP-01",
    "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos."
  },
  "expectations": {
    "is_duplicate": true,
    "duplicate_of": [
      "EVAL-SEED-PAY"
    ],
    "expected_agent_strategy": "semantic"
  },
  "outputs": {
    "is_duplicate": true,
    "duplicate_of": [
      "EVAL-SEED-PAY"
    ],
    "strategy": "heuristic_baseline",
    "rationale": "Comparación exacta de la clave payments-gateway:gateway_502; coincidencias abiertas: ['EVAL-SEED-PAY'].",
    "retrieved_incidents": [],
    "model_calls": 0,
    "rationale_origin": "deterministic_rule",
    "model_error": null,
    "duration_seconds": 0.061999999976251274
  },
  "judge": {
    "case_id": "DEDUP-01",
    "judge_verdict": "no",
    "judge_rationale": "La justificación declara una duplicidad semántica basándose únicamente en la coincidencia exacta de una clave heurística, lo cual no demuestra equivalencia entre incidentes. Además, el campo 'retrieved_incidents' está vacío mientras la explicación afirma haber encontrado coincidencias abiertas, lo que genera una contradicción e inconsistencia en los datos facilitados.",
    "error": null
  }
}
```

### DEDUP-02

```json
{
  "inputs": {
    "case_id": "DEDUP-02",
    "incident_id": "DEDUP-02",
    "raw_text": "El checkout sigue sin cobrar tarjetas a los comercios; es la interrupción de pagos que ya reportaron."
  },
  "expectations": {
    "is_duplicate": true,
    "duplicate_of": [
      "EVAL-SEED-PAY"
    ],
    "expected_agent_strategy": "semantic"
  },
  "outputs": {
    "is_duplicate": false,
    "duplicate_of": [],
    "strategy": "heuristic_baseline",
    "rationale": "Comparación exacta de la clave payments-gateway:payment_failure; coincidencias abiertas: [].",
    "retrieved_incidents": [],
    "model_calls": 0,
    "rationale_origin": "deterministic_rule",
    "model_error": null,
    "duration_seconds": 0.01600000000325963
  },
  "judge": {
    "case_id": "DEDUP-02",
    "judge_verdict": "yes",
    "judge_rationale": "La explicación se sustenta en que no se encontraron candidatos abiertos para comparar ([]), lo cual justifica adecuadamente la decisión de no duplicidad mediante la regla determinista/heurística sin inventar IDs ni datos inexistentes.",
    "error": null
  }
}
```

### DEDUP-03

```json
{
  "inputs": {
    "case_id": "DEDUP-03",
    "incident_id": "DEDUP-03",
    "raw_text": "Mi cuenta está bloqueada por intentos de contraseña incorrecta."
  },
  "expectations": {
    "is_duplicate": true,
    "duplicate_of": [
      "EVAL-SEED-AUTH"
    ],
    "expected_agent_strategy": "semantic"
  },
  "outputs": {
    "is_duplicate": true,
    "duplicate_of": [
      "EVAL-SEED-AUTH"
    ],
    "strategy": "heuristic_baseline",
    "rationale": "Comparación exacta de la clave auth-identity:account_access; coincidencias abiertas: ['EVAL-SEED-AUTH'].",
    "retrieved_incidents": [],
    "model_calls": 0,
    "rationale_origin": "deterministic_rule",
    "model_error": null,
    "duration_seconds": 0.01600000000325963
  },
  "judge": {
    "case_id": "DEDUP-03",
    "judge_verdict": "no",
    "judge_rationale": "La justificación se basa únicamente en una coincidencia heurística de clave ('auth-identity:account_access') para declarar duplicidad ('is_duplicate': true). De acuerdo con los criterios de evaluación, una clave exacta solo justifica coincidencia heurística pero no demuestra equivalencia semántica ni distingue un incidente idéntico de un tema similar, especialmente cuando no hay incidentes recuperados analizados.",
    "error": null
  }
}
```

### DEDUP-04

```json
{
  "inputs": {
    "case_id": "DEDUP-04",
    "incident_id": "DEDUP-04",
    "raw_text": "Los reportes históricos otra vez demoran varios segundos."
  },
  "expectations": {
    "is_duplicate": false,
    "duplicate_of": [],
    "expected_agent_strategy": "semantic"
  },
  "outputs": {
    "is_duplicate": false,
    "duplicate_of": [],
    "strategy": "heuristic_baseline",
    "rationale": "Comparación exacta de la clave reporting-api:large_dataset_latency; coincidencias abiertas: [].",
    "retrieved_incidents": [],
    "model_calls": 0,
    "rationale_origin": "deterministic_rule",
    "model_error": null,
    "duration_seconds": 0.015000000013969839
  },
  "judge": {
    "case_id": "DEDUP-04",
    "judge_verdict": null,
    "judge_rationale": null,
    "error": "Failed to invoke judge model: You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://aistudio.google.com/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.6-flash, description: Generate content requests per day limit exceeded on Free Tier. See https"
  }
}
```

### DEDUP-05

```json
{
  "inputs": {
    "case_id": "DEDUP-05",
    "incident_id": "DEDUP-05",
    "raw_text": "Solicito cambiar el botón CSV de gris a verde."
  },
  "expectations": {
    "is_duplicate": false,
    "duplicate_of": [],
    "expected_agent_strategy": "semantic"
  },
  "outputs": {
    "is_duplicate": false,
    "duplicate_of": [],
    "strategy": "heuristic_baseline",
    "rationale": "Comparación exacta de la clave frontend-ui:visual_change; coincidencias abiertas: [].",
    "retrieved_incidents": [],
    "model_calls": 0,
    "rationale_origin": "deterministic_rule",
    "model_error": null,
    "duration_seconds": 0.030999999959021807
  },
  "judge": {
    "case_id": "DEDUP-05",
    "judge_verdict": null,
    "judge_rationale": null,
    "error": "Failed to invoke judge model: You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://aistudio.google.com/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.6-flash, description: Generate content requests per day limit exceeded on Free Tier. See https"
  }
}
```

### DEDUP-06

```json
{
  "inputs": {
    "case_id": "DEDUP-06",
    "incident_id": "EVAL-SEED-PAY",
    "raw_text": "El procesador devuelve 502 al cobrar tarjetas."
  },
  "expectations": {
    "is_duplicate": false,
    "duplicate_of": [],
    "expected_agent_strategy": "semantic"
  },
  "outputs": {
    "is_duplicate": false,
    "duplicate_of": [],
    "strategy": "heuristic_baseline",
    "rationale": "Comparación exacta de la clave payments-gateway:gateway_502; coincidencias abiertas: [].",
    "retrieved_incidents": [],
    "model_calls": 0,
    "rationale_origin": "deterministic_rule",
    "model_error": null,
    "duration_seconds": 0.01600000000325963
  },
  "judge": {
    "case_id": "DEDUP-06",
    "judge_verdict": "yes",
    "judge_rationale": "La fundamentación es correcta y consistente. El sistema no recuperó candidatos abiertos para comparar (coincidencias abiertas: []), por lo que determinó válidamente que no hay duplicidad mediante una regla heurística/determinista sin inventar información, causas ni identificadores inexistentes.",
    "error": null
  }
}
```

### DEDUP-07

```json
{
  "inputs": {
    "case_id": "DEDUP-07",
    "incident_id": "DEDUP-07",
    "raw_text": "Ingress de producción tiene timeouts en el 35% de peticiones."
  },
  "expectations": {
    "is_duplicate": false,
    "duplicate_of": [],
    "expected_agent_strategy": "semantic"
  },
  "outputs": {
    "is_duplicate": false,
    "duplicate_of": [],
    "strategy": "heuristic_baseline",
    "rationale": "Comparación exacta de la clave reporting-api:unclassified; coincidencias abiertas: [].",
    "retrieved_incidents": [],
    "model_calls": 0,
    "rationale_origin": "deterministic_rule",
    "model_error": null,
    "duration_seconds": 0.01600000000325963
  },
  "judge": {
    "case_id": "DEDUP-07",
    "judge_verdict": null,
    "judge_rationale": null,
    "error": "Failed to invoke judge model: You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://aistudio.google.com/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.6-flash, description: Generate content requests per day limit exceeded on Free Tier. See https"
  }
}
```

### DEDUP-08

```json
{
  "inputs": {
    "case_id": "DEDUP-08",
    "incident_id": "DEDUP-08",
    "raw_text": "El PostgreSQL primario tiene el pool al 95% y consultas con timeout."
  },
  "expectations": {
    "is_duplicate": true,
    "duplicate_of": [
      "EVAL-SEED-DB"
    ],
    "expected_agent_strategy": "semantic"
  },
  "outputs": {
    "is_duplicate": false,
    "duplicate_of": [],
    "strategy": "heuristic_baseline",
    "rationale": "Comparación exacta de la clave database-cluster:connection_saturation; coincidencias abiertas: [].",
    "retrieved_incidents": [],
    "model_calls": 0,
    "rationale_origin": "deterministic_rule",
    "model_error": null,
    "duration_seconds": 0.0470000000204891
  },
  "judge": {
    "case_id": "DEDUP-08",
    "judge_verdict": null,
    "judge_rationale": null,
    "error": "Failed to invoke judge model: You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://aistudio.google.com/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.6-flash, description: Generate content requests per day limit exceeded on Free Tier. See https"
  }
}
```
