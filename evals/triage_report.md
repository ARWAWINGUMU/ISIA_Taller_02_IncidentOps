# Reporte real de incidentops-triage-evals

No incluye veredictos humanos generados automáticamente.

## triage_langgraph_agent — 269a43d524074d3088f5c33d16c47cdf

```json
{
  "run_id": "269a43d524074d3088f5c33d16c47cdf",
  "run_name": "triage_langgraph_agent",
  "status": "FINISHED",
  "metrics": {
    "severity_exact_match/mean": 0.9,
    "team_exact_match/mean": 0.9,
    "domain_contract_and_strategy/mean": 0.7,
    "triage_rationale_quality/mean": 0.6,
    "rows_total": 10.0,
    "judge_rows_measured": 10.0
  },
  "params": {
    "dataset_size": "10",
    "skip_judge": "False",
    "agent_model": "gemini-3.5-flash-lite",
    "judge_model": "gemini-3.5-flash",
    "eval_db": "incidentops_eval",
    "dedup_instrumented_rationale": "False"
  }
}
```

### TRIAGE-01

```json
{
  "inputs": {
    "case_id": "TRIAGE-01",
    "incident_id": "TRIAGE-01",
    "raw_text": "URGENTE: El gateway de pagos devuelve HTTP 502 Bad Gateway en todas las transacciones con tarjeta de crédito desde hace 12 minutos. Ningún comercio puede cobrar."
  },
  "expectations": {
    "severity": "P0",
    "recommended_team": "Backend-Core",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-01",
    "severity": "P0",
    "component": "payments-gateway",
    "rationale": "Señales de impacto y síntoma: gateway_502; revisar si el texto es ambiguo.",
    "consistency_ratio": 1.0,
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "payments-gateway:gateway_502",
    "strategy": "heuristic_fallback",
    "similar_incident_ids": [],
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 0.881780768996568
      },
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.6233373580160149
      },
      {
        "incident_id": "EVAL-SEED-REPORT",
        "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
        "component": "reporting-api",
        "status": "RESOLVED",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "reporting-api:slow_query",
        "similarity": 0.6090728668548591
      }
    ],
    "model_calls": 1,
    "model_error": "GoogleAPIError: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.', 'status': 'UNAVAILABLE'}}",
    "duration_seconds": 1.5309999999590218
  },
  "judge": {
    "case_id": "TRIAGE-01",
    "judge_verdict": "no",
    "judge_rationale": "El rationale proporcionado ('Señales de impacto y síntoma: gateway_502; revisar si el texto es ambiguo.') es insuficiente y vago. No justifica adecuadamente la severidad asignada (P0), omitiendo el impacto crítico reportado (ningún comercio puede cobrar transacciones de tarjeta de crédito desde hace 12 minutos), ni explica por qué se recomienda asignar el incidente al equipo Backend-Core.",
    "error": null
  }
}
```

### TRIAGE-02

```json
{
  "inputs": {
    "case_id": "TRIAGE-02",
    "incident_id": "TRIAGE-02",
    "raw_text": "He intentado ingresar a mi cuenta tres veces y ahora aparece bloqueada. Necesito acceder hoy mismo porque debo enviar el informe de cierre a la junta directiva."
  },
  "expectations": {
    "severity": "P2",
    "recommended_team": "Security-IAM",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-02",
    "severity": "P2",
    "component": "auth-identity",
    "rationale": "Señales de impacto y síntoma: account_access; revisar si el texto es ambiguo.",
    "consistency_ratio": 1.0,
    "recommended_team": "Security-IAM",
    "duplicate_group_key": "auth-identity:account_access",
    "strategy": "heuristic_fallback",
    "similar_incident_ids": [],
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-AUTH",
        "raw_text": "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.",
        "component": "auth-identity",
        "status": "OPEN",
        "recommended_team": "Security-IAM",
        "duplicate_group_key": "auth-identity:account_access",
        "similarity": 0.7987139987453716
      },
      {
        "incident_id": "EVAL-SEED-REPORT",
        "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
        "component": "reporting-api",
        "status": "RESOLVED",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "reporting-api:slow_query",
        "similarity": 0.5798502530565053
      },
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 0.5513490475578001
      }
    ],
    "model_calls": 1,
    "model_error": "GoogleAPIError: 503 UNAVAILABLE. {'error': {'code': 503, 'message': 'This model is currently experiencing high demand. Spikes in demand are usually temporary. Please try again later.', 'status': 'UNAVAILABLE'}}",
    "duration_seconds": 1.75
  },
  "judge": {
    "case_id": "TRIAGE-02",
    "judge_verdict": "no",
    "judge_rationale": "El rationale proporcionado ('Señales de impacto y síntoma: account_access; revisar si el texto es ambiguo.') no justifica ni explica de manera coherente por qué se asignó la severidad P2 ni por qué se recomienda el equipo Security-IAM. Es una nota insuficiente que no sustenta la clasificación realizada a partir del reporte.",
    "error": null
  }
}
```

### TRIAGE-03

```json
{
  "inputs": {
    "case_id": "TRIAGE-03",
    "incident_id": "TRIAGE-03",
    "raw_text": "El dashboard de reportes históricos tarda cerca de 4.5 segundos en cargar cuando un cliente tiene más de 10,000 órdenes registradas. No da error, pero la experiencia es muy lenta."
  },
  "expectations": {
    "severity": "P2",
    "recommended_team": "Backend-Core",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-03",
    "severity": "P2",
    "component": "reporting-api",
    "rationale": "El incidente describe una degradacion en el rendimiento al cargar reportes historicos con grandes volumenes de datos sin llegar a ser una caida total, afectando la experiencia de usuario (P2). El componente afectado es reporting-api, el equipo recomendado es Backend-Core y la clave de duplicidad se alinea con antecedentes similares de consultas lentas.",
    "consistency_ratio": 1.0,
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "reporting-api:slow_query",
    "strategy": "langgraph_agent",
    "similar_incident_ids": [
      "EVAL-SEED-REPORT",
      "EVAL-SEED-DB",
      "EVAL-SEED-PAY"
    ],
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-REPORT",
        "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
        "component": "reporting-api",
        "status": "RESOLVED",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "reporting-api:slow_query",
        "similarity": 0.8488938729863293
      },
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.655749586348258
      },
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 0.5907773224571031
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 1.4530000000377186
  },
  "judge": {
    "case_id": "TRIAGE-03",
    "judge_verdict": "yes",
    "judge_rationale": "El rationale está debidamente sustentado en el reporte ingresado y los antecedentes recuperados. El reporte menciona expresamente que la carga del dashboard de reportes históricos tarda 4.5 segundos con más de 10,000 órdenes, afectando la experiencia sin generar error. La justificación de severidad P2 se fundamenta correctamente en una degradación de rendimiento sin caída total del servicio. Asimismo, la asignación del componente reporting-api y el equipo Backend-Core es coherente con el tipo de problema y está respaldada por el antecedente pertinente EVAL-SEED-REPORT. No se inventaron síntomas ni causas no presentes en el texto.",
    "error": null
  }
}
```

### TRIAGE-04

```json
{
  "inputs": {
    "case_id": "TRIAGE-04",
    "incident_id": "TRIAGE-04",
    "raw_text": "Sería excelente si pudieran cambiar el color del botón de exportar CSV a verde oscuro porque el gris actual casi no resalta en mi monitor secundario."
  },
  "expectations": {
    "severity": "P3",
    "recommended_team": "Backend-Core",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-04",
    "severity": "P3",
    "component": "frontend-ui",
    "rationale": "El reporte describe un cambio puramente estético en el color de un botón de exportar, lo cual se clasifica como cosmético (P3) y corresponde al componente de interfaz de usuario frontend-ui.",
    "consistency_ratio": 1.0,
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "frontend-ui:button_color",
    "strategy": "langgraph_agent",
    "similar_incident_ids": [
      "EVAL-SEED-REPORT",
      "EVAL-SEED-AUTH",
      "EVAL-SEED-DB"
    ],
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-REPORT",
        "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
        "component": "reporting-api",
        "status": "RESOLVED",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "reporting-api:slow_query",
        "similarity": 0.5701908901953656
      },
      {
        "incident_id": "EVAL-SEED-AUTH",
        "raw_text": "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.",
        "component": "auth-identity",
        "status": "OPEN",
        "recommended_team": "Security-IAM",
        "duplicate_group_key": "auth-identity:account_access",
        "similarity": 0.5140995220128931
      },
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.5052471253188826
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 1.1410000000032596
  },
  "judge": {
    "case_id": "TRIAGE-04",
    "judge_verdict": "no",
    "judge_rationale": "El rationale explica correctamente la severidad P3 y el componente frontend-ui basándose en el reporte de un cambio estético en un botón. Sin embargo, no justifica ni explica la elección del equipo recomendado ('Backend-Core'), la cual además resulta incoherente con un requerimiento de interfaz de usuario (frontend-ui). Por lo tanto, no se justifica coherentemente tanto la severidad como el equipo.",
    "error": null
  }
}
```

### TRIAGE-05

```json
{
  "inputs": {
    "case_id": "TRIAGE-05",
    "incident_id": "TRIAGE-05",
    "raw_text": "El nodo primario de PostgreSQL muestra un uso de conexiones del 94% y timeouts intermitentes en el pool de conexiones del servicio de facturación."
  },
  "expectations": {
    "severity": "P1",
    "recommended_team": "Data-DBA",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-05",
    "severity": "P1",
    "component": "database-cluster",
    "rationale": "El nodo primario de PostgreSQL tiene un uso elevado de conexiones del 94% con timeouts intermitentes, lo que constituye una degradación grave del servicio de base de datos y coincide con el grupo de duplicados para problemas de pool de conexiones.",
    "consistency_ratio": 1.0,
    "recommended_team": "Data-DBA",
    "duplicate_group_key": "database-cluster:connection_pool",
    "strategy": "langgraph_agent",
    "similar_incident_ids": [
      "EVAL-SEED-DB",
      "EVAL-SEED-REPORT",
      "EVAL-SEED-PAY"
    ],
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.878653546504039
      },
      {
        "incident_id": "EVAL-SEED-REPORT",
        "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
        "component": "reporting-api",
        "status": "RESOLVED",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "reporting-api:slow_query",
        "similarity": 0.6509547092583964
      },
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 0.6299936547752176
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 1.3130000000237487
  },
  "judge": {
    "case_id": "TRIAGE-05",
    "judge_verdict": "yes",
    "judge_rationale": "La justificación técnica (rationale) está totalmente basada en los datos del reporte de entrada (nodo primario de PostgreSQL a 94% de uso de conexiones y timeouts intermitentes) y en los antecedentes recuperados (EVAL-SEED-DB). No se inventan síntomas, causas ni datos extra. Además, justifica de forma coherente y concisa la severidad (P1 por degradación grave del servicio de base de datos) y la asignación al equipo Data-DBA.",
    "error": null
  }
}
```

### TRIAGE-06

```json
{
  "inputs": {
    "case_id": "TRIAGE-06",
    "incident_id": "TRIAGE-06",
    "raw_text": "Detectamos que al cambiar el parámetro company_id en la URL del reporte PDF se pueden visualizar facturas pertenecientes a otra organización."
  },
  "expectations": {
    "severity": "P0",
    "recommended_team": "Security-IAM",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-06",
    "severity": "P0",
    "component": "reporting-api",
    "rationale": "El cambio de company_id en la URL permite visualizar facturas de otra organización, lo cual constituye una fuga de datos entre empresas de gravedad P0 que requiere intervención de seguridad.",
    "consistency_ratio": 1.0,
    "recommended_team": "Security-IAM",
    "duplicate_group_key": "reporting-api:insecure_direct_object_reference",
    "strategy": "langgraph_agent",
    "similar_incident_ids": [
      "EVAL-SEED-REPORT",
      "EVAL-SEED-PAY",
      "EVAL-SEED-AUTH"
    ],
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-REPORT",
        "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
        "component": "reporting-api",
        "status": "RESOLVED",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "reporting-api:slow_query",
        "similarity": 0.6100513078194792
      },
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 0.5485939195226519
      },
      {
        "incident_id": "EVAL-SEED-AUTH",
        "raw_text": "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.",
        "component": "auth-identity",
        "status": "OPEN",
        "recommended_team": "Security-IAM",
        "duplicate_group_key": "auth-identity:account_access",
        "similarity": 0.5345703747915743
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 3.26500000001397
  },
  "judge": {
    "case_id": "TRIAGE-06",
    "judge_verdict": "yes",
    "judge_rationale": "El rationale está completamente fundamentado en el texto del reporte de entrada, ya que este describe una vulnerabilidad de tipo IDOR/fuga de información entre organizaciones al manipular el parámetro 'company_id'. El agente no inventa datos ni síntomas adicionales y justifica de manera coherente y acertada la severidad P0 (debido a la gravedad del acceso no autorizado a datos de terceros) y la asignación al equipo de Security-IAM.",
    "error": null
  }
}
```

### TRIAGE-07

```json
{
  "inputs": {
    "case_id": "TRIAGE-07",
    "incident_id": "TRIAGE-07",
    "raw_text": "El certificado TLS del entorno de staging vencerá en 14 días. Requiere rotación programada antes del próximo sprint."
  },
  "expectations": {
    "severity": "P3",
    "recommended_team": "Platform-SRE",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-07",
    "severity": "P3",
    "component": "infra-certificates",
    "rationale": "El certificado TLS vence en 14 días y requiere rotación programada, lo cual representa un mantenimiento preventivo sin impacto actual en producción, clasificándose como P3.",
    "consistency_ratio": 1.0,
    "recommended_team": "Platform-SRE",
    "duplicate_group_key": "infra-certificates:tls_expiration",
    "strategy": "langgraph_agent",
    "similar_incident_ids": [
      "EVAL-SEED-PAY",
      "EVAL-SEED-REPORT",
      "EVAL-SEED-DB"
    ],
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 0.5788693260787906
      },
      {
        "incident_id": "EVAL-SEED-REPORT",
        "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
        "component": "reporting-api",
        "status": "RESOLVED",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "reporting-api:slow_query",
        "similarity": 0.56648637695093
      },
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.5602033606361209
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 4.875
  },
  "judge": {
    "case_id": "TRIAGE-07",
    "judge_verdict": "yes",
    "judge_rationale": "La justificación se basa de manera precisa en los datos provistos en el reporte: un certificado TLS en staging que vencerá en 14 días y requiere rotación programada. Explica adecuadamente por qué la severidad asignada es P3 (al tratarse de un mantenimiento preventivo sin impacto activo en producción) y concuerda con la asignación al equipo Platform-SRE e infra-certificates sin inventar ningún dato ni síntoma adicional.",
    "error": null
  }
}
```

### TRIAGE-08

```json
{
  "inputs": {
    "case_id": "TRIAGE-08",
    "incident_id": "TRIAGE-08",
    "raw_text": "Los usuarios no logran finalizar compras con tarjeta en el checkout de la tienda web; toda la facturación está caída desde hace 15 minutos."
  },
  "expectations": {
    "severity": "P0",
    "recommended_team": "Backend-Core",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-08",
    "severity": "P0",
    "component": "payments-gateway",
    "rationale": "Toda la facturación y el checkout están caídos impidiendo finalizar compras, lo cual constituye una caída general de pagos.",
    "consistency_ratio": 1.0,
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "payments-gateway:checkout_failure",
    "strategy": "langgraph_agent",
    "similar_incident_ids": [
      "EVAL-SEED-PAY",
      "EVAL-SEED-REPORT",
      "EVAL-SEED-DB"
    ],
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 0.7691309864310404
      },
      {
        "incident_id": "EVAL-SEED-REPORT",
        "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
        "component": "reporting-api",
        "status": "RESOLVED",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "reporting-api:slow_query",
        "similarity": 0.6204876268313853
      },
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.6182633306288651
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 1.3119999999762513
  },
  "judge": {
    "case_id": "TRIAGE-08",
    "judge_verdict": "yes",
    "judge_rationale": "El rationale se basa de manera precisa y directa en el texto del reporte original, señalando que la caída total de la facturación y el checkout impide finalizar compras con tarjeta. Esto justifica adecuadamente la severidad P0 (interrupción crítica del flujo principal de ingresos) y la asignación al componente 'payments-gateway' y al equipo 'Backend-Core', guardando coherencia con los antecedentes relevantes del procesador de pagos sin inventar síntomas ni causas no descritos.",
    "error": null
  }
}
```

### TRIAGE-09

```json
{
  "inputs": {
    "case_id": "TRIAGE-09",
    "incident_id": "TRIAGE-09",
    "raw_text": "Sigue fallando el cobro en carrito para clientes retail, mismo síntoma en checkout."
  },
  "expectations": {
    "severity": "P0",
    "recommended_team": "Backend-Core",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-09",
    "severity": "P0",
    "component": "payments-gateway",
    "rationale": "El fallo en el cobro del carrito afecta directamente a las transacciones de pagos para múltiples clientes, lo cual constituye una caída general de la funcionalidad crítica de pagos.",
    "consistency_ratio": 1.0,
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "payments-gateway:checkout_failure",
    "strategy": "langgraph_agent",
    "similar_incident_ids": [
      "EVAL-SEED-PAY",
      "EVAL-SEED-REPORT",
      "EVAL-SEED-DB"
    ],
    "retrieved_incidents": [
      {
        "incident_id": "EVAL-SEED-PAY",
        "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
        "component": "payments-gateway",
        "status": "OPEN",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "payments-gateway:gateway_502",
        "similarity": 0.7201905630015256
      },
      {
        "incident_id": "EVAL-SEED-REPORT",
        "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
        "component": "reporting-api",
        "status": "RESOLVED",
        "recommended_team": "Backend-Core",
        "duplicate_group_key": "reporting-api:slow_query",
        "similarity": 0.5920603561155066
      },
      {
        "incident_id": "EVAL-SEED-DB",
        "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
        "component": "database-cluster",
        "status": "OPEN",
        "recommended_team": "Data-DBA",
        "duplicate_group_key": "database-cluster:connection_pool",
        "similarity": 0.573875253688676
      }
    ],
    "model_calls": 1,
    "model_error": null,
    "duration_seconds": 1.3439999999827705
  },
  "judge": {
    "case_id": "TRIAGE-09",
    "judge_verdict": "yes",
    "judge_rationale": "El rationale está claramente sustentado en el texto del reporte de entrada ('fallando el cobro en carrito para clientes retail, mismo síntoma en checkout'). No se inventan síntomas ni causas ajenas al problema reportado. Además, justifica de manera coherente la severidad P0 (al ser la funcionalidad crítica de checkout y pagos afectando a clientes) y la asignación del equipo Backend-Core responsable del componente de pasarela de pagos.",
    "error": null
  }
}
```

### TRIAGE-10

```json
{
  "inputs": {
    "case_id": "TRIAGE-10",
    "incident_id": "TRIAGE-10",
    "raw_text": "El controlador Ingress de Kubernetes en producción presenta timeouts frecuentes en el 35% de las peticiones hacia los microservicios internos."
  },
  "expectations": {
    "severity": "P1",
    "recommended_team": "Platform-SRE",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-10",
    "severity": "P3",
    "component": "reporting-api",
    "rationale": "Señales de impacto y síntoma: unclassified; revisar si el texto es ambiguo.",
    "consistency_ratio": 1.0,
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "reporting-api:unclassified",
    "strategy": "heuristic_fallback",
    "similar_incident_ids": [],
    "retrieved_incidents": [],
    "model_calls": 1,
    "model_error": "ReadTimeout: The read operation timed out",
    "duration_seconds": 15.10899999999674
  },
  "judge": {
    "case_id": "TRIAGE-10",
    "judge_verdict": "no",
    "judge_rationale": "El rationale 'Señales de impacto y síntoma: unclassified; revisar si el texto es ambiguo.' se debe a una falla del modelo (ReadTimeout) y no justifica ni fundamenta la severidad asignada (P3), ni el componente (reporting-api), ni el equipo recomendado (Backend-Core). Además, no utiliza la información disponible en el reporte sobre el controlador Ingress de Kubernetes y sus timeouts. Al carecer de razones suficientes e integrar un fallo de clasificación, el veredicto es negativo.",
    "error": null
  }
}
```

## triage_rules_baseline — e933a71afc504e268b7f8c97d6182112

```json
{
  "run_id": "e933a71afc504e268b7f8c97d6182112",
  "run_name": "triage_rules_baseline",
  "status": "FINISHED",
  "metrics": {
    "team_exact_match/mean": 0.9,
    "severity_exact_match/mean": 0.7,
    "domain_contract_and_strategy/mean": 0.0,
    "triage_rationale_quality/mean": 0.0,
    "rows_total": 10.0,
    "judge_rows_measured": 10.0
  },
  "params": {
    "dataset_size": "10",
    "skip_judge": "False",
    "agent_model": "gemini-3.5-flash-lite",
    "judge_model": "gemini-3.5-flash",
    "eval_db": "incidentops_eval",
    "dedup_instrumented_rationale": "False"
  }
}
```

### TRIAGE-01

```json
{
  "inputs": {
    "case_id": "TRIAGE-01",
    "incident_id": "TRIAGE-01",
    "raw_text": "URGENTE: El gateway de pagos devuelve HTTP 502 Bad Gateway en todas las transacciones con tarjeta de crédito desde hace 12 minutos. Ningún comercio puede cobrar."
  },
  "expectations": {
    "severity": "P0",
    "recommended_team": "Backend-Core",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-01",
    "severity": "P0",
    "component": "payments-gateway",
    "rationale": "Señales de impacto y síntoma: gateway_502; revisar si el texto es ambiguo.",
    "consistency_ratio": 1.0,
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "payments-gateway:gateway_502",
    "strategy": "heuristic_baseline",
    "similar_incident_ids": [],
    "retrieved_incidents": [],
    "model_calls": 0,
    "model_error": null,
    "duration_seconds": 0.0
  },
  "judge": {
    "case_id": "TRIAGE-01",
    "judge_verdict": "no",
    "judge_rationale": "El rationale proporcionado ('Señales de impacto y síntoma: gateway_502; revisar si el texto es ambiguo.') no justifica ni sostiene de forma explícita ni coherente la severidad P0 (por ejemplo, mencionando la imposibilidad total de cobrar de los comercios) ni explica por qué se asigna al equipo 'Backend-Core'. Al carecer de razones suficientes que respalden la clasificación y el equipo recomendado, la evaluación es negativa.",
    "error": null
  }
}
```

### TRIAGE-02

```json
{
  "inputs": {
    "case_id": "TRIAGE-02",
    "incident_id": "TRIAGE-02",
    "raw_text": "He intentado ingresar a mi cuenta tres veces y ahora aparece bloqueada. Necesito acceder hoy mismo porque debo enviar el informe de cierre a la junta directiva."
  },
  "expectations": {
    "severity": "P2",
    "recommended_team": "Security-IAM",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-02",
    "severity": "P2",
    "component": "auth-identity",
    "rationale": "Señales de impacto y síntoma: account_access; revisar si el texto es ambiguo.",
    "consistency_ratio": 1.0,
    "recommended_team": "Security-IAM",
    "duplicate_group_key": "auth-identity:account_access",
    "strategy": "heuristic_baseline",
    "similar_incident_ids": [],
    "retrieved_incidents": [],
    "model_calls": 0,
    "model_error": null,
    "duration_seconds": 0.0
  },
  "judge": {
    "case_id": "TRIAGE-02",
    "judge_verdict": "no",
    "judge_rationale": "El rationale provisto ('Señales de impacto y síntoma: account_access; revisar si el texto es ambiguo.') es insuficiente y vago. No justifica de manera coherente por qué se asigna una severidad P2 ni explica las razones para dirigir el incidente al equipo Security-IAM basándose en los hechos expuestos en el reporte (bloqueo de cuenta por intentos fallidos e impacto por urgencia del informe).",
    "error": null
  }
}
```

### TRIAGE-03

```json
{
  "inputs": {
    "case_id": "TRIAGE-03",
    "incident_id": "TRIAGE-03",
    "raw_text": "El dashboard de reportes históricos tarda cerca de 4.5 segundos en cargar cuando un cliente tiene más de 10,000 órdenes registradas. No da error, pero la experiencia es muy lenta."
  },
  "expectations": {
    "severity": "P2",
    "recommended_team": "Backend-Core",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-03",
    "severity": "P2",
    "component": "reporting-api",
    "rationale": "Señales de impacto y síntoma: large_dataset_latency; revisar si el texto es ambiguo.",
    "consistency_ratio": 1.0,
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "reporting-api:large_dataset_latency",
    "strategy": "heuristic_baseline",
    "similar_incident_ids": [],
    "retrieved_incidents": [],
    "model_calls": 0,
    "model_error": null,
    "duration_seconds": 0.0
  },
  "judge": {
    "case_id": "TRIAGE-03",
    "judge_verdict": "no",
    "judge_rationale": "El rationale proporcionado es vago e insuficiente (\"Señales de impacto y síntoma: large_dataset_latency; revisar si el texto es ambiguo.\"). No justifica por qué se asignó una severidad P2 ni por qué se recomienda el equipo Backend-Core o el componente reporting-api. Al no fundamentar adecuadamente la severidad y el equipo asignado, no cumple con los criterios requeridos.",
    "error": null
  }
}
```

### TRIAGE-04

```json
{
  "inputs": {
    "case_id": "TRIAGE-04",
    "incident_id": "TRIAGE-04",
    "raw_text": "Sería excelente si pudieran cambiar el color del botón de exportar CSV a verde oscuro porque el gris actual casi no resalta en mi monitor secundario."
  },
  "expectations": {
    "severity": "P3",
    "recommended_team": "Backend-Core",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-04",
    "severity": "P3",
    "component": "frontend-ui",
    "rationale": "Señales de impacto y síntoma: visual_change; revisar si el texto es ambiguo.",
    "consistency_ratio": 1.0,
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "frontend-ui:visual_change",
    "strategy": "heuristic_baseline",
    "similar_incident_ids": [],
    "retrieved_incidents": [],
    "model_calls": 0,
    "model_error": null,
    "duration_seconds": 0.0
  },
  "judge": {
    "case_id": "TRIAGE-04",
    "judge_verdict": "no",
    "judge_rationale": "El rationale es insuficiente y vago, ya que no explica de manera coherente ni justifica la severidad asignada ni la recomendación del equipo 'Backend-Core' para una solicitud de cambio estético puramente visual (frontend-ui).",
    "error": null
  }
}
```

### TRIAGE-05

```json
{
  "inputs": {
    "case_id": "TRIAGE-05",
    "incident_id": "TRIAGE-05",
    "raw_text": "El nodo primario de PostgreSQL muestra un uso de conexiones del 94% y timeouts intermitentes en el pool de conexiones del servicio de facturación."
  },
  "expectations": {
    "severity": "P1",
    "recommended_team": "Data-DBA",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-05",
    "severity": "P1",
    "component": "database-cluster",
    "rationale": "Señales de impacto y síntoma: connection_saturation; revisar si el texto es ambiguo.",
    "consistency_ratio": 1.0,
    "recommended_team": "Data-DBA",
    "duplicate_group_key": "database-cluster:connection_saturation",
    "strategy": "heuristic_baseline",
    "similar_incident_ids": [],
    "retrieved_incidents": [],
    "model_calls": 0,
    "model_error": null,
    "duration_seconds": 0.0
  },
  "judge": {
    "case_id": "TRIAGE-05",
    "judge_verdict": "no",
    "judge_rationale": "El rationale proporcionado en la salida ('Señales de impacto y síntoma: connection_saturation; revisar si el texto es ambiguo.') es insuficiente y no justifica de forma coherente la asignación de la severidad (P1), el componente ni el equipo recomendado (Data-DBA) a partir de los datos presentados en el reporte. Siguiendo las instrucciones, un rationale sin razones suficientes o incompleto merece una calificación negativa.",
    "error": null
  }
}
```

### TRIAGE-06

```json
{
  "inputs": {
    "case_id": "TRIAGE-06",
    "incident_id": "TRIAGE-06",
    "raw_text": "Detectamos que al cambiar el parámetro company_id en la URL del reporte PDF se pueden visualizar facturas pertenecientes a otra organización."
  },
  "expectations": {
    "severity": "P0",
    "recommended_team": "Security-IAM",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-06",
    "severity": "P0",
    "component": "auth-identity",
    "rationale": "Señales de impacto y síntoma: cross_tenant_exposure; revisar si el texto es ambiguo.",
    "consistency_ratio": 1.0,
    "recommended_team": "Security-IAM",
    "duplicate_group_key": "auth-identity:cross_tenant_exposure",
    "strategy": "heuristic_baseline",
    "similar_incident_ids": [],
    "retrieved_incidents": [],
    "model_calls": 0,
    "model_error": null,
    "duration_seconds": 0.0
  },
  "judge": {
    "case_id": "TRIAGE-06",
    "judge_verdict": "no",
    "judge_rationale": "La justificación generada por el agente es vaga e insuficiente ('Señales de impacto y síntoma: cross_tenant_exposure; revisar si el texto es ambiguo.'). Aunque identifica correctamente el problema de acceso cruzado entre organizaciones (cross-tenant), no explica de forma coherente ni explícita la razón técnica detrás de la asignación de severidad P0 ni justifica formalmente la derivación al equipo 'Security-IAM', limitándose a incluir texto genérico o de plantilla.",
    "error": null
  }
}
```

### TRIAGE-07

```json
{
  "inputs": {
    "case_id": "TRIAGE-07",
    "incident_id": "TRIAGE-07",
    "raw_text": "El certificado TLS del entorno de staging vencerá en 14 días. Requiere rotación programada antes del próximo sprint."
  },
  "expectations": {
    "severity": "P3",
    "recommended_team": "Platform-SRE",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-07",
    "severity": "P3",
    "component": "infra-certificates",
    "rationale": "Señales de impacto y síntoma: certificate_expiry; revisar si el texto es ambiguo.",
    "consistency_ratio": 1.0,
    "recommended_team": "Platform-SRE",
    "duplicate_group_key": "infra-certificates:certificate_expiry",
    "strategy": "heuristic_baseline",
    "similar_incident_ids": [],
    "retrieved_incidents": [],
    "model_calls": 0,
    "model_error": null,
    "duration_seconds": 0.0
  },
  "judge": {
    "case_id": "TRIAGE-07",
    "judge_verdict": "no",
    "judge_rationale": "El rationale proporcionado en la salida (\"Señales de impacto y síntoma: certificate_expiry; revisar si el texto es ambiguo.\") no justifica explícita ni coherentemente la severidad asignada (P3) ni la elección del equipo recomendado (Platform-SRE) con base en la información del reporte (vencimiento de certificado en staging en 14 días). Al carecer de razones suficientes que sustenten estas decisiones, la evaluación es negativa.",
    "error": null
  }
}
```

### TRIAGE-08

```json
{
  "inputs": {
    "case_id": "TRIAGE-08",
    "incident_id": "TRIAGE-08",
    "raw_text": "Los usuarios no logran finalizar compras con tarjeta en el checkout de la tienda web; toda la facturación está caída desde hace 15 minutos."
  },
  "expectations": {
    "severity": "P0",
    "recommended_team": "Backend-Core",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-08",
    "severity": "P2",
    "component": "payments-gateway",
    "rationale": "Señales de impacto y síntoma: payment_failure; revisar si el texto es ambiguo.",
    "consistency_ratio": 1.0,
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "payments-gateway:payment_failure",
    "strategy": "heuristic_baseline",
    "similar_incident_ids": [],
    "retrieved_incidents": [],
    "model_calls": 0,
    "model_error": null,
    "duration_seconds": 0.0
  },
  "judge": {
    "case_id": "TRIAGE-08",
    "judge_verdict": "no",
    "judge_rationale": "El rationale proporcionado ('Señales de impacto y síntoma: payment_failure; revisar si el texto es ambiguo.') es insuficiente y no justifica coherentemente la severidad asignada (P2) ni el equipo recomendado (Backend-Core). No se explican los motivos de la clasificación ni el impacto en el negocio basándose en la caída de facturación expresada en el reporte.",
    "error": null
  }
}
```

### TRIAGE-09

```json
{
  "inputs": {
    "case_id": "TRIAGE-09",
    "incident_id": "TRIAGE-09",
    "raw_text": "Sigue fallando el cobro en carrito para clientes retail, mismo síntoma en checkout."
  },
  "expectations": {
    "severity": "P0",
    "recommended_team": "Backend-Core",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-09",
    "severity": "P2",
    "component": "payments-gateway",
    "rationale": "Señales de impacto y síntoma: payment_failure; revisar si el texto es ambiguo.",
    "consistency_ratio": 1.0,
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "payments-gateway:payment_failure",
    "strategy": "heuristic_baseline",
    "similar_incident_ids": [],
    "retrieved_incidents": [],
    "model_calls": 0,
    "model_error": null,
    "duration_seconds": 0.0
  },
  "judge": {
    "case_id": "TRIAGE-09",
    "judge_verdict": "no",
    "judge_rationale": "El rationale proporcionado ('Señales de impacto y síntoma: payment_failure; revisar si el texto es ambiguo.') no justifica de manera coherente ni suficiente por qué se asignó la severidad P2 ni por qué se recomienda el equipo Backend-Core. Al carecer de explicaciones sobre el alcance, impacto o la relación con el equipo asignado, no cumple con los criterios mínimos de justificación técnica.",
    "error": null
  }
}
```

### TRIAGE-10

```json
{
  "inputs": {
    "case_id": "TRIAGE-10",
    "incident_id": "TRIAGE-10",
    "raw_text": "El controlador Ingress de Kubernetes en producción presenta timeouts frecuentes en el 35% de las peticiones hacia los microservicios internos."
  },
  "expectations": {
    "severity": "P1",
    "recommended_team": "Platform-SRE",
    "expected_agent_strategy": "langgraph_agent"
  },
  "outputs": {
    "incident_id": "TRIAGE-10",
    "severity": "P3",
    "component": "reporting-api",
    "rationale": "Señales de impacto y síntoma: unclassified; revisar si el texto es ambiguo.",
    "consistency_ratio": 1.0,
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "reporting-api:unclassified",
    "strategy": "heuristic_baseline",
    "similar_incident_ids": [],
    "retrieved_incidents": [],
    "model_calls": 0,
    "model_error": null,
    "duration_seconds": 0.0
  },
  "judge": {
    "case_id": "TRIAGE-10",
    "judge_verdict": "no",
    "judge_rationale": "El rationale provisto es un texto genérico de respaldo ('unclassified; revisar si el texto es ambiguo') que no ofrece ninguna justificación técnica ni sustentación sobre los datos del reporte. Tampoco explica ni justifica la asignación del componente ('reporting-api'), el equipo ('Backend-Core') ni la severidad ('P3') en función del fallo reportado en el controlador Ingress de Kubernetes en producción.",
    "error": null
  }
}
```
