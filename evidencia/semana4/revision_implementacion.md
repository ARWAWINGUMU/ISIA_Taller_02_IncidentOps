# Revisión de la implementación de evaluaciones

Estudiante: Yeiner Arwawingumu Zapata Vallejo. Fecha: 2026-12-15.

Se inició `/speckit.implement` después de guardar gobernanza y especificación
en commits separados. El borrador de OpenCode se detuvo al detectar defectos:
usaba expectativas golden como respuestas ante excepciones, construía el agente
sin modelo ni almacén, tenía una ruta de juez siempre positiva simulada e
importaciones de una API de evaluación que no correspondía a MLflow 3.18.
Estas rutas no se usaron para reportar métricas de las corridas reales.

Codex sustituyó ese borrador por runners con dependencias reales, MLflow
genai.evaluate, scorers/Feedback y jueces make_judge; añadió pruebas contra
fabricación de resultados y validación del destino de base antes de I/O. Se
conservan los eventos originales del intento en opencode-sdd-20261215-143147.
No se atribuye a OpenCode una implementación exitosa que no produjo.

Los contenedores del perfil eval se levantaron aislados; el código runtime .py
de src/ permanece igual que en semana-3. Solo cambian sus reglas Ruff para
prohibir mlflow. La clave continúa en .env ignorado por Git.

MLflow 3.18 requirió resolver cryptography 50.0.2 en lugar de 51.0.1 por su rango
de compatibilidad; no se alteró la versión mínima Python 3.10 del proyecto.
Gemini 2.5 Flash fue rechazado por el proveedor para esta clave; una prueba real
comprobó Gemini 3.5 Flash como juez separado de Gemini 3.5 Flash Lite del agente.
Los intentos, incluido el timeout inicial, se conservan con sus resultados.
