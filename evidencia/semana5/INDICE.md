# Evidencias Semana 5

Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo.

- [Inicio y alcance](./00_inicio.md), [requisitos](./requisitos_guia.md).
- OpenCode Plan/Build ADR y constitución: carpetas opencode-sdd-20261215-215010 y215200; specify→analyze:215345; implement:220449. Contienen prompts, JSONL y respuestas reales, sin claves.
- [Manifiesto baseline](./baseline_manifest.json), [borrador de guardrails](./guardrails_borrador_opencode.py).
- [RED local13 fallos](./RED_pruebas_frontera.txt); [GREEN73 pruebas](./GREEN_verificacion_final.txt).
- [EDD predicciones/resúmenes/trazas](./edd/); [auditoría MLflow y limpieza](./auditoria_mlflow_limpieza.json).
- [RED triage](./RED_triage_live.txt), [RED dedup reintento](./RED_dedup_live_reintento.txt), [GREEN triage](./GREEN_triage_live.txt), [GREEN dedup reintento](./GREEN_dedup_live_reintento.txt). Intentos iniciales fallidos conservados.
- [Ruff normal](./ruff_final.txt), [Ruff S](./ruff_security_final.txt), [Compose](./compose_config.txt).
- [Construcción Docker final](./docker_build_final.txt); se conservan fallo de CA e intento de permisos sustituido.
- [Bitácora e informe de revisión](../../QA_SECURITY_LOG.md): [valoración personal confirmada](./confirmacion_revision_personal.json) el 2026-12-16.

Las expectativas HUMAN/USER creadas automáticamente por MLflow proceden del dataset sintético; no acreditan evaluación personal del estudiante. La primera auditoría con filtro incorrecto se conserva y no se usa para afirmar ausencia de trazas.
