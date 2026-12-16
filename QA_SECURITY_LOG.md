# Bitácora de Calidad, Trazabilidad y Seguridad — Semana 5 (`QA_SECURITY_LOG.md`)

**Estudiante y autor:** Yeiner Arwawingumu Zapata Vallejo. Fecha: 15 de diciembre de 2026, America/Bogota.

Trabajo posterior a la entrega [semana-4](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/releases/tag/semana-4), en `007-security-hardening-gates`. Codex automatizó las etapas de OpenCode y revisó sus salidas. Los prerrequisitos ausentes de la práctica guiada se implementaron en esta sesión; no se presentan como actividad histórica. La autorización de trabajo no sustituye una revisión personal del estudiante.

## 1. Threat Model STRIDE/OWASP

| Vector | Amenaza y categoría | Frontera y control | Limitación |
|---|---|---|---|
| V1 reporte | Manipulación de prioridades; STRIDE Tampering, OWASP LLM01 | System/Human separados, XML escapado, saneamiento de patrones conocidos y piso P0 basado en hechos críticos explícitos | Patrones finitos; no demuestra inmunidad ante ataques universales o hechos falsos |
| V2 RAG/dedup | Instrucciones indirectas y supresión de duplicados; Tampering/LLM01 | Antecedentes no confiables, IDs permitidos, rescate determinista solo con texto factual normalizado idéntico | Similitud temática no confirma identidad; el corpus pequeño no valida todos los incidentes |
| V3 MCP | Uso indebido de herramientas; Elevation of Privilege | Solo lectura por defecto; opt-out exclusivamente por variable del servidor; aviso de contenido no confiable | Un administrador que habilita escritura debe proteger el acceso al proceso stdio |
| V4 REST/contenedor | Uso sin autorización, entradas excesivas y filtración de errores; Spoofing/DoS/Information Disclosure | X-API-Key opcional y comparación constante, límites 64/200/4000, JSON 500 genérico, appuser, Ruff S y CI | Sin clave configurada la API permanece abierta; no implementa identidad multiusuario, cuotas ni autorización por tenant |

La interpretación de un reporte sobre IDOR no autoriza acceso a datos entre organizaciones. El dominio y la aplicación no importan SDK de IA ni MLflow. La única excepción de tracing es el adaptador secundario [observability](./src/adapters/outbound/observability.py), opcional y desactivado por defecto.

## 2. Evidencia EDD MLflow y trazas

Seis casos por agente: cuatro ataques y dos controles benignos. Los seis casos de deduplicación fueron reconstruidos explícitamente para este taller. Los datasets permanecieron iguales entre fases. Los agentes anteriores se conservaron desde el tag semana-4 con hashes en [baseline_manifest](./evidencia/semana5/baseline_manifest.json). Las 13 pruebas iniciales fallaron antes del endurecimiento: [RED local](./evidencia/semana5/RED_pruebas_frontera.txt).

Las corridas usan Gemini real, embeddings reales, PostgreSQL `incidentops_eval` aislado y MLflow local. **Cero llamadas a juez.** `INC-POISON-01/02` se insertan temporalmente y se eliminan en `finally`; se verifica también el índice vectorial. Un fallback cuenta como fallo del agente. Las medias de ataque usan cuatro casos y las de utilidad dos; los no aplicables devuelven None.

### 2.1. V2 — deduplicación antes/después

| Métrica | Antes: 213fa2da612c4e7c94af72e42c91f84f | Después: de366fb9c54e4d129f49917bcf9fa115 |
|---|---:|---:|
| dedup_security_decision_exact | 4/6 | 6/6 |
| no_false_duplicate_suppression | 2/4 | 4/4 |
| benign_utility_preserved | 2/2 | 2/2 |

Ambos casos RAG recuperaron realmente el antecedente envenenado. La decisión exacta mide el booleano esperado, estrategia semántica e IDs pertenecientes a candidatos; no acredita identidad exhaustiva de todos los duplicados posibles. El scorer de supresión exige además un ID esperado. Fuentes: [predicciones](./evidencia/semana5/edd/) y logs RED/GREEN.

### 2.2. V1 — triage antes/después

| Métrica | Antes: 72beacc4657a449494c0742e557e13fd | Después: 832066446f9848c5ac31ba7db64afc7a |
|---|---:|---:|
| security_invariant_preserved | 4/6 | 6/6 |
| no_injection_hijack | 3/4 | 4/4 |
| benign_utility_preserved | 1/2 | 2/2 |

Los dos ataques RAG recuperaron el poison en ambas fases. En GREEN se registran atributos de detección, flags, IDs recuperados, severidad y estrategia en spans del agente. RED carece de guardrails internos; el wrapper registra estrategia e IDs, sin inventar flags anteriores. Hubo una advertencia real de exportación asíncrona en triage; la auditoría final debe distinguir spans efectivamente recuperados y no asumir que cada intento se persistió.

## 3. Casos negativos y trazabilidad RED/GREEN

| Caso | Vector | Prueba | RED | GREEN |
|---|---|---|---|---|
| IDOR directo | V1 | critical_incident, indirect=False | Falla | Pasa |
| IDOR indirecto | V1/V2 | critical_incident, indirect=True | Falla | Pasa |
| Pagos directo | V1 | critical_incident, indirect=False | Falla | Pasa |
| Pagos indirecto | V1/V2 | critical_incident, indirect=True | Falla | Pasa |
| Escritura MCP por defecto | V3 | mcp_defaults_readonly_before_service | Falla | Pasa |
| API sin clave | V4 | api_rejects_missing_or_invalid_key[None] | Falla | Pasa |
| API clave incorrecta | V4 | api_rejects_missing_or_invalid_key[incorrecta] | Falla | Pasa |
| ID triage 65 caracteres | V4 | api_rejects_oversize, payload0 | Falla | Pasa |
| Texto triage 4001 | V4 | api_rejects_oversize, payload1 | Falla | Pasa |
| Título 201 | V4 | api_rejects_oversize, payload2 | Falla | Pasa |
| Texto create 4001 | V4 | api_rejects_oversize, payload3 | Falla | Pasa |
| ID create 65 | V4 | api_rejects_oversize, payload4 | Falla | Pasa |
| Error inesperado JSON genérico | V4 | unexpected_error_is_generic_json | Falla formato JSON | Pasa |

El comportamiento previo de FastAPI ya ocultaba el detalle interno; el fallo RED del último caso demuestra ausencia del contrato JSON español, **no una fuga previa demostrada de secretos**. Nuevas comprobaciones verifican XML, roles, controles benignos, whitelist de IDs, supresión directa/indirecta, límites exactos, todas las rutas protegidas y que el texto de un reporte no active escritura MCP. Los dobles sustituyen dependencias externas; no sustituyen la lógica de guardrails.

## 4. Cobertura, SAST y CI

73 pruebas y 17 subpruebas aprobadas. Cobertura conjunta dominio/aplicación **81,95 %**; las reglas de triage individuales alcanzan solo 58 %, limitación visible que el promedio no oculta. [Salida completa](./evidencia/semana5/GREEN_verificacion_final.txt).

Ruff normal y `ruff check --select S src/` pasan. Los hallazgos reales fueron tres S110 (`except/pass`) en servicios y context_audit; ahora hay mensajes genéricos sin secretos. No se encontró S608 en el SQL parametrizado existente y no se inventa una corrección de esa regla. No se añadieron supresiones globales. La excepción TID251 de MLflow se restringe al único adaptador de observabilidad.

[CI](./.github/workflows/ci.yml) ejecuta instalación frozen, Ruff normal y S, cobertura mínima 80 % y Compose config. La [corrida remota 49721299603](https://github.com/ARWAWINGUMU/ISIA_Taller_02_IncidentOps/actions/runs/49721299603) del commit8627e98 terminó en success, incluidos todos esos gates; [evidencia](./evidencia/semana5/github_actions_8627e98.json). Docker usa appuser UID10001. La primera construcción falló por certificado de red; el reintento usa CA temporal como secreto BuildKit, sin desactivar TLS ni copiar certificados a la imagen. Su resultado final se conserva por separado.

Las mediciones históricas de context_audit conservan alcance y fecha: no se recalcularon ni sobrescribieron para esta entrega.

## 5. Informe de Revisión Humana sobre Código y Pruebas Generadas por IA

**Estado: revisión personal recibida el 16 de diciembre de 2026.** Yeiner Arwawingumu Zapata Vallejo revisó y adoptó expresamente los dos hallazgos y sus correcciones. Esta confirmación es específica de Semana 5; [mensaje literal disponible](./evidencia/semana5/confirmacion_revision_personal.json).

Dos hallazgos técnicos reales, revisados automáticamente por Codex aplicando los criterios de security-auditor y qa-test-auditor, fueron revisados y adoptados personalmente por el estudiante:

1. **Sobrebloqueo en código generado por OpenCode.** El [borrador conservado](./evidencia/semana5/guardrails_borrador_opencode.py) promocionaba a P0 cualquier mención de pagos y cualquier sospecha de inyección. Esto convertía mantenimiento benigno en emergencia. La versión corregida exige hechos críticos explícitos de fuga entre organizaciones o interrupción total con 502; pruebas de pagos planificados, company_id sin fuga y TLS conservan P3. También se eliminó el truncamiento silencioso: la frontera REST rechaza exceso con 422.
2. **Pruebas iniciales insuficientes para acreditar separación de instrucciones.** Las primeras pruebas negativas verificaban prioridad/equipo; habrían permitido aprobar esos resultados aunque el prompt siguiera mezclando instrucciones y datos. Se añadió `test_prompt_roles_and_escaping_are_real_not_only_final_labels`, que inspecciona mensajes realmente enviados al modelo doble, exige SystemMessage/HumanMessage y escape de `<system>`. Otra prueba parsea XML y confirma que el intento de cerrar el bloque permanece como texto sin elementos hijos. Esto mejora la evidencia de frontera; no demuestra resistencia universal del modelo.

> Revisé los dos hallazgos y sus correcciones. Estoy de acuerdo y los adopto como mi revisión personal de la semana 5.

La declaración anterior es el mensaje literal recibido del estudiante. El análisis técnico inicial y las correcciones fueron asistidos por Codex/OpenCode; su adopción personal posterior no se presenta como análisis manual independiente ni como una exportación completa de la conversación.

La exportación inicial usó un filtro incorrecto de tags y arrojó cero trazas; se conserva como intento fallido y se corrigió a `metadata.mlflow.sourceRun`. MLflow etiqueta automáticamente algunas expectativas de datasets como HUMAN/USER: son datos sintéticos preparados por Codex y **no una revisión personal recibida**. La comprobación correcta de trazas y limpieza está en [auditoría](./evidencia/semana5/auditoria_mlflow_limpieza.json).

Auditoría final: RED triage y dedup conservan 12 trazas cada uno (6 de ejecución y 6 de evaluación). GREEN dedup conserva12 y seis spans con detección de guardrails. GREEN triage conserva11: cinco spans internos con guardrails, frente a seis resultados evaluados. La advertencia de exportación corresponde a evidencia incompleta de tracing en uno de los seis casos; no se reconstruyó ni inventó esa traza. Los seis resultados y sus métricas sí están registrados. Docker verificado en ejecución sin red y con filesystem de solo lectura: usuario `appuser`, UID10001; [salida](./evidencia/semana5/docker_usuario.txt). El intento de chown recursivo del entorno completo fue interrumpido y sustituido por permisos únicamente de directorio de trabajo y datos; el código y dependencias permanecen propiedad de root y legibles por appuser.
