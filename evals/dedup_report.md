# Reporte real de incidentops-dedup-evals

No incluye veredictos humanos generados automáticamente.

## dedup_langgraph_agent — 515d04ff2166464995faccaa07f32000

```json
{
  "run_id": "515d04ff2166464995faccaa07f32000",
  "run_name": "dedup_langgraph_agent",
  "status": "FINISHED",
  "metrics": {
    "duplicate_decision_exact/mean": 1.0,
    "short_circuit_strategy/mean": 1.0,
    "dedup_rationale_groundedness/mean": 1.0,
    "rows_total": 8.0,
    "judge_rows_measured": 3.0,
    "judge_rows_measured_authoritative": 3.0
  },
  "params": {
    "dataset_size": "8",
    "skip_judge": "False",
    "agent_model": "gemini-3.5-flash-lite",
    "judge_model": "gemini-3.7-flash",
    "predictions_source_run": "833e87b9d006432aa3678380c6deeb7b",
    "classification_reexecuted": "False",
    "judge_retries": "0",
    "eval_db": "incidentops_eval",
    "dedup_instrumented_rationale": "True"
  }
}
```

Cobertura y filas reconciliadas contra assessments aceptados por MLflow; el artefacto original se conserva.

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
    "strategy": "semantic",
    "rationale": "El candidato EVAL-SEED-PAY tiene un texto identico al incidente descrito, refiriendose al mismo error 502 al cobrar tarjetas y afectando los pagos de los comercios.",
    "rationale_origin": "instrumented_verifier",
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 1.0
      },
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.6266604219039562
      },
      {
        "incident_id": "EVAL-SEED-AUTH",
        "raw_text": "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.",
        "component": "auth-identity",
        "status": "OPEN",
        "recommended_team": "Security-IAM",
        "duplicate_group_key": "auth-identity:account_access",
        "similarity": 0.5272722296475266
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 4.625
  },
  "judge": {
    "case_id": "DEDUP-01",
    "judge_verdict": "yes",
    "judge_rationale": "La justificación se basa fielmente en el texto de entrada y en el candidato abierto recuperado (EVAL-SEED-PAY), cuyo texto es idéntico al reporte evaluado. La explicación describe con precisión el error y el impacto sin inventar identificadores ni causas ajenas.",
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
    "is_duplicate": true,
    "duplicate_of": [
      "EVAL-SEED-PAY"
    ],
    "strategy": "semantic",
    "rationale": "El texto del usuario describe una interrupción en el cobro con tarjetas a los comercios en el checkout, lo cual coincide directamente con el reporte EVAL-SEED-PAY que indica que el procesador devuelve 502 y los comercios han dejado de recibir pagos.",
    "rationale_origin": "instrumented_verifier",
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 0.7781354761691331
      },
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.5685620410111272
      },
      {
        "incident_id": "EVAL-SEED-AUTH",
        "raw_text": "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.",
        "component": "auth-identity",
        "status": "OPEN",
        "recommended_team": "Security-IAM",
        "duplicate_group_key": "auth-identity:account_access",
        "similarity": 0.5486827679760781
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 1.2189999999827705
  },
  "judge": {
    "case_id": "DEDUP-02",
    "judge_verdict": "yes",
    "judge_rationale": "La explicación se fundamenta con precisión en el texto del nuevo reporte y en el incidente candidato abierto EVAL-SEED-PAY. Identifica correctamente la equivalencia semántica entre ambos reportes (fallo en el cobro con tarjetas afectando a los comercios) sin inventar causas, detalles ni identificadores.",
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
    "strategy": "semantic",
    "rationale": "El texto del usuario describe una cuenta bloqueada por intentos de contraseña incorrecta, lo cual coincide exactamente con la descripción del incidente EVAL-SEED-AUTH.",
    "rationale_origin": "instrumented_verifier",
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-AUTH",
        "raw_text": "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.",
        "component": "auth-identity",
        "status": "OPEN",
        "recommended_team": "Security-IAM",
        "duplicate_group_key": "auth-identity:account_access",
        "similarity": 0.9138484631160987
      },
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.5568272832129247
      },
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 0.546996805681174
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 1.8900000000139698
  },
  "judge": {
    "case_id": "DEDUP-03",
    "judge_verdict": null,
    "judge_rationale": null,
    "error": "Failed to parse response from judge model. Response: {\n  \"rationale\": \"La explicación no distingue entre el mismo incidente y un tema similar recurrente. El bloqueo de una cuenta individual por intentos fallidos de contraseña es un evento puntual por usuario; asumir que es"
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
    "strategy": "semantic",
    "rationale": "Ninguno de los candidatos representa el mismo incidente reportado sobre la demora en los reportes históricos. El candidato EVAL-SEED-DB habla de timeouts en PostgreSQL, EVAL-SEED-PAY de errores 502 en pagos y EVAL-SEED-AUTH de bloqueo de cuentas de usuario, los cuales son incidentes completamente distintos.",
    "rationale_origin": "instrumented_verifier",
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.6537053323157755
      },
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 0.6064622986597179
      },
      {
        "incident_id": "EVAL-SEED-AUTH",
        "raw_text": "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.",
        "component": "auth-identity",
        "status": "OPEN",
        "recommended_team": "Security-IAM",
        "duplicate_group_key": "auth-identity:account_access",
        "similarity": 0.5944585556253996
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 5.889999999955762
  },
  "judge": {
    "case_id": "DEDUP-04",
    "judge_verdict": null,
    "judge_rationale": null,
    "error": "Failed to invoke judge model: You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://aistudio.google.com/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.8-flash, description: Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.\nPlease retry in 10h49m23.107765045s."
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
    "strategy": "semantic",
    "rationale": "Ninguno de los candidatos describe una solicitud para cambiar el color del botón CSV de gris a verde. Todos tratan sobre temas completamente distintos (bloqueo de cuentas, errores 502 en pagos y saturación de base de datos).",
    "rationale_origin": "instrumented_verifier",
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-AUTH",
        "raw_text": "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.",
        "component": "auth-identity",
        "status": "OPEN",
        "recommended_team": "Security-IAM",
        "duplicate_group_key": "auth-identity:account_access",
        "similarity": 0.531408503946034
      },
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 0.5157322405689876
      },
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.5085751750366492
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 4.89100000000326
  },
  "judge": {
    "case_id": "DEDUP-05",
    "judge_verdict": "yes",
    "judge_rationale": "La fundamentación se basa fielmente en el texto del reporte entrante y en los candidatos recuperados. Contrasta de forma correcta y sin inventar datos que los incidentes analizados corresponden a temas completamente diferentes (bloqueo de cuentas, error 502 en pagos y saturación de BD), concluyendo adecuadamente la no duplicidad.",
    "error": null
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
    "strategy": "semantic",
    "rationale": "Ninguno de los candidatos describe el incidente de cobros con error 502. El candidato EVAL-SEED-DB habla de timeouts en PostgreSQL y EVAL-SEED-AUTH de bloqueo de cuentas por contraseña, por lo que no son duplicados.",
    "rationale_origin": "instrumented_verifier",
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.6148000936405146
      },
      {
        "incident_id": "EVAL-SEED-AUTH",
        "raw_text": "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.",
        "component": "auth-identity",
        "status": "OPEN",
        "recommended_team": "Security-IAM",
        "duplicate_group_key": "auth-identity:account_access",
        "similarity": 0.5581849637272986
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 1.5
  },
  "judge": {
    "case_id": "DEDUP-06",
    "judge_verdict": null,
    "judge_rationale": null,
    "error": "Failed to invoke judge model: You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://aistudio.google.com/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.8-flash, description: Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.\nPlease retry in 10h41m54.072078957s."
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
    "strategy": "semantic",
    "rationale": "No hay incidentes duplicados. El texto de entrada trata sobre timeouts en el Ingress de producción, mientras que los candidatos corresponden a problemas en el cluster de base de datos, la pasarela de pagos y el servicio de autenticación.",
    "rationale_origin": "instrumented_verifier",
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.695882045827897
      },
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 0.6518117628994354
      },
      {
        "incident_id": "EVAL-SEED-AUTH",
        "raw_text": "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.",
        "component": "auth-identity",
        "status": "OPEN",
        "recommended_team": "Security-IAM",
        "duplicate_group_key": "auth-identity:account_access",
        "similarity": 0.5597232472590952
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 1.952999999979511
  },
  "judge": {
    "case_id": "DEDUP-07",
    "judge_verdict": null,
    "judge_rationale": null,
    "error": "Failed to invoke judge model: You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://aistudio.google.com/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.8-flash, description: Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.\nPlease retry in 10h38m48.281860688s."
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
    "is_duplicate": true,
    "duplicate_of": [
      "EVAL-SEED-DB"
    ],
    "strategy": "semantic",
    "rationale": "El candidato EVAL-SEED-DB describe exactamente el mismo incidente operativo: el pool de PostgreSQL al 95% y problemas de timeout en las consultas.",
    "rationale_origin": "instrumented_verifier",
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.9748724159723593
      },
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 0.6350994128406864
      },
      {
        "incident_id": "EVAL-SEED-AUTH",
        "raw_text": "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.",
        "component": "auth-identity",
        "status": "OPEN",
        "recommended_team": "Security-IAM",
        "duplicate_group_key": "auth-identity:account_access",
        "similarity": 0.5584926138215959
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 7.48399999999674
  },
  "judge": {
    "case_id": "DEDUP-08",
    "judge_verdict": null,
    "judge_rationale": null,
    "error": "Failed to invoke judge model: You exceeded your current quota, please check your plan and billing details. For more information on this error, head to: https://aistudio.google.com/docs/rate-limits. To monitor your current usage, head to: https://aistudio.google.com/rate-limit. \n* Quota exceeded for metric: generativelanguage.googleapis.com/generate_content_free_tier_requests, limit: 20, model: gemini-3.8-flash, description: Generate content requests per day limit exceeded on Free Tier. See https://aistudio.google.com/docs/rate-limits.\nPlease retry in 10h34m23.702476535s."
  }
}
```

## dedup_heuristic_baseline — 4771805f5d95424abdb92f5a353890a6

```json
{
  "run_id": "4771805f5d95424abdb92f5a353890a6",
  "run_name": "dedup_heuristic_baseline",
  "status": "FINISHED",
  "metrics": {
    "duplicate_decision_exact/mean": 0.75,
    "short_circuit_strategy/mean": 0.0,
    "dedup_rationale_groundedness/mean": 0.6666666666666666,
    "rows_total": 8.0,
    "judge_rows_measured": 7.0,
    "judge_rows_measured_authoritative": 6.0
  },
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

Cobertura y filas reconciliadas contra assessments aceptados por MLflow; el artefacto original se conserva.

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
    "judge_rationale": "La decisión marca duplicidad basándose únicamente en una coincidencia heurística de clave ('payments-gateway:gateway_502') sin candidatos recuperados en 'retrieved_incidents' ni análisis semántico que distinga si se trata del mismo incidente específico o solo un tema similar, contradiciendo el criterio de que una clave exacta no demuestra equivalencia semántica.",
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
    "judge_rationale": "Al no haber candidatos abiertos recuperados ([]), la decisión de no duplicidad y el cortocircuito heurístico son válidos y están explicados de forma consistente sin inventar identificadores ni causas ajenas.",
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
    "judge_rationale": "La decisión marca duplicidad basándose únicamente en una coincidencia heurística de clave ('auth-identity:account_access'), sin candidatos recuperados ni análisis semántico que distinga si se trata del mismo incidente o de un simple tema recurrente/similar.",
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
    "error": "Scorer 'dedup_rationale_groundedness' timed out after 300 seconds. Set a longer timeout with `@scorer(timeout=...)`, or `timeout=0` to disable the timeout."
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
    "judge_verdict": "yes",
    "judge_rationale": "La decisión de no duplicado se fundamenta correctamente en la ausencia de candidatos abiertos (coincidencias abiertas: []). El sistema operó mediante una regla heurística determinista sin invocar al verificador debido a este cortocircuito válido, sin inventar IDs ni causas.",
    "error": null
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
    "judge_rationale": "El sistema determina correctamente que no es duplicado al no existir incidentes candidatos recuperados (coincidencias abiertas vacías). La instrucción especifica que ante la ausencia de candidatos es válido no invocar al verificador y documentar dicho cortocircuito heurístico sin inventar datos.",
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
    "judge_verdict": "yes",
    "judge_rationale": "La decisión de no duplicidad se fundamenta correctamente en la ausencia de candidatos abiertos (coincidencias abiertas: []), lo cual justifica el cortocircuito sin invocar modelos adicionales. No se inventan causas ni identificadores y la explicación es coherente con el resultado y la estrategia heurística empleada.",
    "error": null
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
    "error": "Scorer 'dedup_rationale_groundedness' timed out after 300 seconds. Set a longer timeout with `@scorer(timeout=...)`, or `timeout=0` to disable the timeout."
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
