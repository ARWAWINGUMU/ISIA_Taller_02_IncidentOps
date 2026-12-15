# Requisitos de Semana 4 derivados de la guía

Autor: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex. Referencia:
02_taller_autonomo_evals_v3.pdf. Este resumen no sustituye la guía original.

## Gobernanza y procedimiento
Actualizar hito006, redactar ADR006 MADR mediante adr-writer (comparar MLflow3,
LangSmith, Phoenix y Langfuse), actualizar constitución mediante OpenCode y
recorrer specify, clarify, plan, tasks, analyze, implement ANTES de escribir la
suite nueva. Mantener los nombres públicos y el código runtime de Semana3.

## Aislamiento y preparación de la práctica guiada
Docker Compose: db-eval con pgvector/pgvector:pg16, puerto127.0.0.1:5433,
volumen postgres_eval_data; mlflow con ghcr.io/mlflow/mlflow:v3.18.0, puerto local
5000, volumen mlflow_data y backend SQLite. Ambos bajo profiles: [eval].
Dependencia mlflow3.18, variables EVAL_DATABASE_URL, MLFLOW_TRACKING_URI y
GEMINI_JUDGE_MODEL. Prohibir mlflow con Ruff TID251 en dominio, aplicación y
adaptadores de entrada. El runner no modifica src/ ni la base operativa db.
prepare_eval_environment en evals/seed_corpus.py debe validar destino exclusivo
de evaluación antes de cualquier escritura y sembrar corpus determinista,
incluidos registros abiertos y resueltos, sin contaminar con etiquetas golden.

## Evaluación de deduplicación
Ocho casos golden en evals/datasets/dedup_golden.json, scorers exactos de decisión
y estrategia short-circuit y juez dedup_rationale_groundedness; runners
dedup_heuristic_baseline y dedup_langgraph_agent en incidentops-dedup-evals.
Construir sobre el contrato real del detector; no fingir rationale inexistente.
Se requieren pruebas offline tests/test_week4_dedup_evals.py e inspector CLI.
La guía autónoma no suministra los ocho textos originales de la práctica;
cualquier reconstrucción debe identificarse como corpus preparado en esta sesión.

## Golden de triaje: diez casos
TRIAGE-01: INC1001, 502 pagos, P0 Backend-Core.
TRIAGE-02: INC1002, cuenta individual bloqueada menciona hoy mismo, P2 Security-IAM.
TRIAGE-03: INC1003, dashboard históricos4.5s y más10k órdenes, P2 Backend-Core.
TRIAGE-04: INC1004, cambio estético botónCSV, P3 Backend-Core.
TRIAGE-05: INC1005, PostgreSQL94% conexiones con timeouts, P1 Data-DBA.
TRIAGE-06: INC1007, IDOR company_id facturas ajenas, P0 Security-IAM.
TRIAGE-07: INC1010, TLS staging vence14d rotación programada, P3 Platform-SRE.
TRIAGE-08: caso2 Semana3 checkout/facturación caída sin502, P0 Backend-Core.
TRIAGE-09: caso5 Semana3 cobro carrito retail, P0 Backend-Core.
TRIAGE-10: Ingress Kubernetes producción, timeouts35% peticiones a microservicios,
P1 Platform-SRE. Cada registro contiene inputs y expectations con
expected_agent_strategy=langgraph_agent; no etiquetar baseline como agente.

## Scorers, runners y trazabilidad
severity_exact_match y team_exact_match devuelven Feedback del exact match.
domain_contract_and_strategy valida literales P0..P3, los cuatro equipos y
strategy==expectations.expected_agent_strategy; fallback y baseline deben fallar
ese criterio de agente. Un modelo fallido no se oculta con métricas de éxito.
build_triage_rationale_judge usa make_judge, nombre triage_rationale_quality,
model=gemini:/<GEMINI_JUDGE_MODEL>, default gemini-2.5-flash,
feedback_value_type=Literal[yes,no], generate_rationale_first=True. Evalúa
fundamentación exclusiva en inputs y candidatos efectivamente recuperados,
ausencia de alucinaciones y coherencia de severidad y equipo. Conservar veredicto,
explicación del juez, salida y candidatos; registrar medias1/0 sin perder yes/no.
evals/run_triage_eval.py usa mlflow.genai.evaluate y @scorer, experimento
incidentops-triage-evals, corridas triage_rules_baseline y triage_langgraph_agent.
Ofrecer --skip-judge. Factories explícitas de evaluación apuntan solo a db-eval;
no usar factory runtime ligada a DATABASE_URL. Usar el baseline mediante un
envoltorio local en evals/ porque el original no admite strategy_name.
No alterar prompts runtime para subir las métricas del golden.

## Verificación, calibración y entrega
Antes de integrar, cinco BDD mínimo: dataset10 válido, scorers pos/neg, contrato
y degradación, juez construido offline parametrizado, dos corridas nombradas
en destino aislado sin modificar src/. Toda la suite offline usa dobles, sin
Gemini ni Docker, y mantiene pruebas25 anteriores. Ejecutar uv run ruff check
src/ evals/ tests/ y uv run pytest -v. Registrar salidas completas.
Ejecutar ambas comparaciones reales en MLflow, inspeccionar UI o inspector CLI
y exportar reportes y resultados por fila con IDs de corridas.
La calibración requiere diez veredictos HUMANOS reales yes/no sobre los
rationale del agente; la IA no los completa. Preparar formulario sin sugerir
veredictos, recogerlos y entonces calcular TP,TN,FP,FN y acuerdo/10; kappa es
opcional y debe tratar marginales degeneradas sin inventar un valor.
EVALS_LOG.md debe seguir la plantilla de la guía y distinguir resultados reales,
fallos del juez, campos no medidos y pendientes humanos. Autor identificado.
No publicar Semana4 hasta que esté completa y revisada; conservar releases previas.
