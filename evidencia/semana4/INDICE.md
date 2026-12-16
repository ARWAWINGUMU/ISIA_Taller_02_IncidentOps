# Evidencias de Semana 4

Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo. Fecha: 2026-12-15.

- [Inicio y alcance](./00_inicio.md) y [requisitos leídos de la guía](./requisitos_guia.md).
- [Tubería anterior a la implementación](./opencode-sdd-20261214-213850/):
  ADR, constitución, specify, clarify, plan, tasks y analyze, con salidas originales.
- [Primer implement detenido](./opencode-sdd-20261215-143147/) y
  [revisión de sus defectos](./revision_implementacion.md).
- [Modelos anunciados](./modelos_disponibles.json), [prueba inicial de juez](./judge_model_probe.json)
  y [reintento real](./judge_model_probe_reintento.json).
- [Ruff completo](./ruff_final.txt), [pytest completo](./pytest_final.txt),
  [prueba de prohibición TID251](./ruff_guard_probe.txt) y
  [aislamiento de código runtime](./aislamiento_runtime.json).
- [Consola de triaje](./corrida_real_triage.txt), [consola dedup](./corrida_real_dedup.txt)
  y [salidas consolidadas](./comparaciones_consola.md).
- [UI real MLflow triaje](./mlflow_ui_triage.json); los reportes del inspector y
  artefactos por corrida se encuentran en [evals](../../evals/).
- [Revisión humana pendiente](../../evals/REVISION_HUMANA.md) y
  [registros sin etiquetas humanas inventadas](../../evals/datasets/human_calibration.json).
- [Bitácora principal y pendientes](../../EVALS_LOG.md).
- [Interrupción por cuota diaria](./interrupcion_cuota.md),
  [prueba del juez alternativo](./juez_alterno_probe.json),
  [procedencia sintética del payload](./procedencia_payload_reevaluacion.json)
  y [consola de reevaluación dedup](./reevaluacion_dedup.txt).
- [Alcance real de los reintentos de MLflow](./limites_reintentos.md).
- [Corrección de cobertura y conservación de originales](./reconciliacion_cobertura.md),
  [conteos contrastados](./reconciliacion_cobertura.json),
  [pytest ampliado: 45 pruebas](./pytest_cobertura.txt) y [Ruff](./ruff_cobertura.txt).
- [Valoraciones de apoyo recibidas, pendientes de adopción personal](./valoraciones_apoyo_recibidas.json).
- [Confirmación posterior de revisión y adopción personal](./confirmacion_revision_personal.json)
  y [matriz calculada](./calibracion_personal_resultado.json).
  La descripción «pendientes» del registro previo corresponde al estado de recepción.
- [Cierre final posterior a la confirmación personal](./cierre_final.json).
- [Ruff tras añadir la reevaluación](./ruff_rejudge.txt) y
  [suite ampliada completa: 44 pruebas y 17 subpruebas](./pytest_rejudge.txt).

Las respuestas son contenido original disponible; no se reconstruyen
transcripciones ausentes. Los intentos fallidos permanecen separados de las
métricas obtenidas con las implementaciones reales. No se acredita una práctica
guiada anterior cuyo corpus no fue localizado. La matriz humana solo se añade
cuando el estudiante aporte sus diez juicios.
