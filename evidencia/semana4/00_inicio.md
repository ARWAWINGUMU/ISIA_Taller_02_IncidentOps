# Inicio de Semana 4

Estudiante: Yeiner Arwawingumu Zapata Vallejo.

La base de trabajo es la etiqueta publicada semana-3, commit
1d06e3479a33839bd195a011bf6989b3de46a270. Se comprobó que la copia local estaba
limpia y coincidía con esa etiqueta. Se leyó la release, README, LEEME_ENTREGA,
TRIAGE_AGENT_LOG, roadmap, constitución y los adaptadores de triaje, duplicados y
búsqueda semántica. La guía utilizada es 02_taller_autonomo_evals_v3.pdf,
disponible en la carpeta principal del estudiante.

Se creó la rama 006-triage-agent-evals. Las etiquetas semana-2 y semana-3
permanecen intactas. Antes de crear código de evaluación se inicia el orden:
Roadmap 006 → ADR-006 con adr-writer en OpenCode → constitución → especificación,
clarificación, plan, tareas, auditoría e implementación.

No estaban presentes los prerrequisitos de la práctica guiada de Semana 4:
perfil eval, MLflow, corpus aislado y evaluación de deduplicación. Se incluirán
como trabajo técnico de preparación, sin atribuir una práctica histórica no
realizada. Codex automatiza los comandos de OpenCode; esto no es una transcripción
de trabajo manual del estudiante.

La calibración humana de diez rationale exige veredictos reales del estudiante.
No se llenará con juicios generados por IA ni se calculará una matriz ficticia.

Observaciones de compatibilidad detectadas antes de especificar:
- El RuleBasedTriageClassifier existente no admite strategy_name. La etiqueta
  heuristic_baseline debe añadirse con un envoltorio en evals/, sin alterar src/.
- El detector de duplicados devuelve decisión, IDs y estrategia, pero no rationale.
  La instrumentación de evaluación deberá registrar entradas, candidatos y
  justificación del verificador sin inventar un rationale ausente.
- Los juicios yes/no de make_judge son categóricos; se debe conservar el veredicto
  original y registrar también una representación 1/0 para una media comparable.
- El modelo Gemini 2.5 predeterminado de la guía no estuvo disponible para esta
  clave durante Semana 3. Se verificará el juez configurado antes de las corridas.
