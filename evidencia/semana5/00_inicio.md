# Inicio de Semana 5 — Seguridad y quality gates

Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo.
Base publicada y congelada: semana-4, commit 892c4b7823e74b0980a3535e791612813f7aba9c.
La guía leída completa es 02_taller_autonomo_security_v2.pdf, cuatro páginas,
ubicada en la carpeta principal. Se trabaja en 007-security-hardening-gates.

La inspección inicial encontró ausentes los prerrequisitos guiados: observability,
agent_guardrails, V2/V3 endurecidos, evaluación dedup de seguridad, skills de
auditoría, pytest-cov y CI. Se construirán como preparación en esta sesión;
no se atribuye una práctica guiada anterior ni una ejecución manual inexistente.

Orden antes de modificar runtime: roadmap007 → ADR007 con adr-writer en OpenCode
→ constitución → specify → clarify → plan → tasks → analyze → implement.
Se preservan las salidas reales y los intentos fallidos. Codex automatiza OpenCode.
Se capturará RED antes de aplicar defensas, manteniendo el código vulnerable
congelado solo como evidencia de evaluación fuera de src/; no se inventará un
ataque exitoso si el modelo lo resiste. GREEN utiliza la implementación endurecida.

Los experimentos usan exclusivamente db-eval y MLflow local, sin juez LLM.
Se declaran cuotas/fallbacks y se conservan trazas. Los resultados offline con
dobles se distinguen de las llamadas reales al modelo. La revisión humana de
dos intervenciones sobre código/pruebas se solicitará después de disponer de
ejemplos concretos; ninguna reflexión personal se inventa.
