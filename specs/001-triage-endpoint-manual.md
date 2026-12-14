# Especificación 001: triaje multicanal

El equipo de soporte necesita clasificar reportes desde web y terminal sin persistirlos.

- Dado un reporte válido, cuando se envía a POST /api/v1/incidents/triage, entonces se devuelve la clasificación completa con 200.
- Dado un identificador o texto vacío o solo espacios, cuando se envía, entonces se rechaza con 422.
- Dado un reporte válido, cuando se ejecuta `triage` en CLI, entonces se devuelve la misma clasificación en JSON.
- Dado un campo inválido en CLI, cuando se ejecuta `triage`, entonces el comando termina con error.
