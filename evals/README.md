# Evaluaciones de IncidentOps — Semana 4

Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex/OpenCode.

## Preparación y ejecución

1. Instalar dependencias con `uv sync`.
2. Configurar localmente `EVAL_DATABASE_URL`, `MLFLOW_TRACKING_URI`,
   `GEMINI_MODEL`, `GEMINI_JUDGE_MODEL`, `GEMINI_EMBEDDING_MODEL` y la clave
   Gemini. La plantilla pública está en `../.env.example`; no publicar la clave.
3. Iniciar `docker compose --profile eval up -d db-eval mlflow`.
4. Ejecutar `uv run --env-file .env python -m evals.run_triage_eval` y
   `uv run --env-file .env python -m evals.run_dedup_eval`.
5. Abrir http://localhost:5000 o exportar con
   `uv run --env-file .env python -m evals.inspect_eval --experiment incidentops-triage-evals --output evals/triage_report.md`.

Cada runner crea dos corridas con nombres exactos baseline/agente y registra
predicciones originales, candidatos, parámetros, veredictos y explicaciones del
juez. `--skip-judge` omite únicamente el juez y debe declararse en el informe.
No se fabrican juicios positivos si la API falla; la cobertura del juez debe
leerse junto con su media. Los errores de clasificación quedan como errores o
respaldo real del agente, nunca se reemplazan con las etiquetas esperadas.

El perfil usa `db-eval` PostgreSQL/pgvector en 5433 y MLflow 3.18 con tracking
SQLite en su propio volumen. `prepare_eval_environment` rechaza destinos ajenos
antes de conectarse, incluidos parámetros URL que intenten sobreescribir host
o base. Los runners no utilizan la factoría operativa ni modifican archivos src/.

## Qué se mide

Triaje: exactitud de severidad, equipo, contrato/estrategia y calidad de rationale.
El contrato exige langgraph_agent; por diseño el baseline y los fallbacks no lo
satisfacen aunque acierten otros campos. No confundir ese cero con exactitud cero.

Deduplicación: exactitud de la decisión booleana, ruta semántica/cortocircuito y
fundamentación. short_circuit_strategy comprueba que el agente no invoque al
verificador sin candidatos, que lo invoque una vez con candidatos y que no sea
verification_unavailable. El baseline por clave exacta no implementa ese contrato
agéntico. Los IDs devueltos y esperados se conservan por fila, pero la métrica
duplicate_decision_exact mide solo la decisión booleana.

El detector runtime de Semana 3 no expone rationale. Para observarlo se usa un
envoltorio de modelo que añade rationale al esquema de la verificación. La
decisión y el filtrado de IDs siguen a cargo del detector existente; el texto
proviene de la respuesta real del modelo y se identifica como
instrumented_verifier. Esta ampliación puede influir en la generación; no es una
medición idéntica del runtime sin instrumentar. Sin candidatos se registra una
explicación determinista del cortocircuito, no un razonamiento inventado del LLM.

El juez devuelve yes/no y explicación. El adaptador registra 1/0 para permitir
la media numérica de MLflow y conserva el veredicto categórico original. Un fallo
no es un no: queda sin medir. El modelo juez se parametriza aparte del agente;
la separación no elimina por sí sola todos los sesgos.

## Procedencia de datos y calibración humana

Los diez textos de triaje siguen los casos prescritos de las semanas anteriores
y el borde Ingress. Los ocho casos de deduplicación se prepararon en esta sesión:
la guía autónoma no incluye el corpus original de la práctica guiada. No se
presentan como reproducción de esa práctica. El corpus semilla usa IDs EVAL-SEED
y reportes independientes; los golden nunca se insertan como antecedentes.

La calibración exige diez veredictos reales del estudiante sobre rationale
concretos. El archivo human_calibration.json empieza con null; no se llena con
IA ni se asume aprobación. `python -m evals.calibrate <archivo>` rechaza registros
incompletos o sin juicio válido. La matriz usa TP=yes/yes, TN=no/no, FP=no/yes,
FN=yes/no (humano/juez). Con marginales degeneradas, kappa se informa indefinido.

## Verificación offline

`uv run ruff check src/ evals/ tests/` y `uv run pytest -v`.
Los tests usan dobles y no requieren Docker, Gemini ni un servidor MLflow.
Ruff TID251 prohíbe MLflow en dominio, aplicación y adaptadores de entrada.

## Repetir solo el juicio ante agotamiento de cuota

La primera comparación dedup agotó la cuota diaria de Gemini 3.5 Flash: el
baseline tuvo cobertura 4/8; la corrida agente se detuvo después de guardar
sus ocho predicciones. Ambas evidencias se conservan. Se verificó disponibilidad
de Gemini 3.7 Flash y se inició una comparación adicional con ese mismo juez
para ambas salidas congeladas, sin reclasificar:

```bash
uv run --env-file .env python -m evals.rejudge_dedup --baseline-run 5c36f882f1df45b787a1d8be4f002b28 --agent-run 833e87b9d006432aa3678380c6deeb7b --judge-model gemini-3.7-flash
```

Cada nueva corrida registra `predictions_source_run`, `classification_reexecuted=false`
y `judge_model`. Se limitan a cero los reintentos del harness. El adaptador
nativo Gemini de MLflow conserva diez reintentos internos y un timeout HTTP
de 300 segundos: los parámetros LiteLLM no controlan esa ruta. El registro
inicial `judge_retries=0` solo se refería al harness; se corrigió el nombre del
parámetro para evitar una interpretación falsa. Los snapshots quedan intactos. El triaje y
su calibración conservan el juez Gemini 3.5 Flash y su corrida original;
no mezclar veredictos de modelos distintos en una misma matriz.

## Auditoría posterior de cobertura

Un timeout de MLflow puede ocurrir antes de que finalice el hilo del proveedor.
El observador inicial llegó a registrar una respuesta tardía como válida: indicó
7/8 para el baseline dedup, aunque la media de MLflow se sustentaba en 6/8.
Se conservaron los originales y se añadieron artefactos `_reconciled_results.json`,
`_reconciled_summary.json` y `judge_rows_measured_authoritative`. La cobertura
aceptada es baseline 6/8 y agente 3/8. Los runners utilizan ahora `result_df`
para exportar juicios y cobertura; los callbacks del proveedor no son su fuente
de verdad. El inspector prefiere el artefacto reconciliado cuando existe.
