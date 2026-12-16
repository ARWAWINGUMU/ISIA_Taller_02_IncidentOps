# Bitácora de ingeniería de prompts y contexto — Semana 1

**Estudiante(s):** Yeiner Arwawingumu Zapata Vallejo **Fecha:** 2026-11-17. **Asistente:** ChatGPT

## 1. De prompts pobres a técnicas clásicas: triaje

### 1.1 Diagnóstico
El prompt «El archivo triage_rules.py funciona mal con algunos tickets del JSON. Agrégale el equipo recomendado y una clave para duplicados, y no pongas P0 cuando no sea urgente» omite (1) los valores válidos y el contrato, (2) criterios de impacto y riesgo que expliquen P0, (3) ejemplos de cuenta individual, exposición entre empresas y duplicados, y (4) un formato de clave y criterios de comprobación. «Urgente» es una restricción subjetiva que puede reproducir el error léxico.

### 1.2 Exploración y trazabilidad
En la preparación registrada con Codex se aplicó la instrucción original con rol de ingeniería, restricciones explícitas y ejemplos canónicos; se extrajo el contexto y se contrastaron los resultados reales iniciales con los 10 casos. El resultado inicial elevaba 1002/1009 por «hoy» y dejaba 1007 en P3; se eligió priorizar exposición entre organizaciones y alcance, ignorar urgencia como señal independiente y separar síntomas de exportación y datos masivos. Las pruebas usan IDs nuevos para comprobar que no se codifican excepciones por identificador. La evidencia de ejecución está en `evidencia/`. El razonamiento documentado son criterios y resultados verificables, no una transcripción de razonamiento privado.

**No se realizaron consultas independientes ni Self-Consistency, ni se compararon modelos o modos.**

```xml
<role>Actúa como ingeniero de confiabilidad de IncidentOps.</role>
<context>Adjunta íntegros el bloque lsp_context inicial de evidencia/03_contexto_triaje_inicial.txt y data/sample_incidents.json.</context>
<domain_rules>P0: caída general o exposición entre organizaciones; P1: degradación grave de infraestructura; P2: impacto individual o lentitud operativa; P3: cambios cosméticos o mantenimiento programado. Equipos válidos: Backend-Core, Platform-SRE, Data-DBA, Security-IAM. La urgencia verbal no determina impacto.</domain_rules>
<examples>Una cuenta individual bloqueada hoy es P2 y Security-IAM. Dos reportes de error 502 de pasarela de pagos comparten payments-gateway:gateway_502. Un cambio de company_id que revela datos de otra empresa es P0.</examples>
<task>Evalúa los 10 casos en tabla con alcance, riesgo, severidad, componente, equipo y categoría normalizada. Justifica brevemente con evidencia observable; identifica incertidumbres. Propón reglas deterministas generalizables sin usar IDs. No escribas código todavía.</task>
```

Para Self-Consistency repetir exactamente este prompt en al menos tres chats independientes con el mismo contexto; conservar respuestas y comparar acuerdos. Para la refactorización, en otra conversación añadir: `<task>Implementa los campos y reglas acordados, conserva la API y aporta pruebas con valores esperados explícitos.</task>`. No se afirma que esos chats existan.

## 2. Explorar → Destilar → Ejecutar

### 2.1 Exploración previa y resumen destilado
La exploración previa a la edición se conserva en `evidencia/06_exploracion_previa.md`. Se compararon resta continua, iteración por minuto e intersección diaria; se seleccionó la última para horario hábil por corrección y O(D). Resumen de decisión (8 líneas):

> P0/P1 cuentan tiempo continuo; P2/P3 solo lunes a viernes 08:00–18:00.
> Intersectar por día; no iterar cada minuto ni cobrar todo el calendario.
> Viernes 18:30 a lunes 08:30 suma 30 minutos.
> Sábado a lunes 08:30 suma 30; fines de semana completos no suman.
> Acumular segundos y truncar una sola vez a minutos completos.
> Alcanzar el límite no lo supera; después sí hay incumplimiento.
> Escalar desde 75% inclusive y después de incumplir si sigue abierto.
> Sin festivos; fechas ingenuas locales o conscientes de desplazamiento fijo común.

### 2.2 Prompt para una futura sesión limpia

```xml
<context>Adjunta el bloque lsp_context inicial de evidencia/04_contexto_sla_inicial.txt y la plantilla docs/adr/000-template.md.</context>
<decision_summary>P0/P1 24/7; P2/P3 lunes a viernes 08:00–18:00; intersección diaria O(D), acumular segundos y truncar al final; escalar desde 75% inclusive y tras incumplir mientras esté abierto; límite exacto no excedido; sin festivos; zona local fija.</decision_summary>
<constraints>Biblioteca estándar; conservar firma pública; validar fechas y cierre; documentar límites y supuestos; no optimizar N+1 ni redactar ADR-001.</constraints>
<task>Redacta ADR-002 conforme a la plantilla con Mermaid válido, implementa el cálculo y propone pruebas con valores esperados explícitos para creación fuera de horario, varios fines de semana, umbral, vencimiento, incumplimiento y resolución.</task>
```

## 3. Modelos y matriz de decisión

### 3.1 Comparación conceptual
Un modelo rápido puede ser adecuado para extraer formatos o resumir reglas explícitas; uno de razonamiento puede dedicar más cómputo a explorar interacciones de fechas y seguridad. Coste, latencia y calidad dependen de modelo y configuración. El estudiante declara que el trabajo manual con el asistente conversacional se realizó en ChatGPT; los registros de preparación y automatización disponibles corresponden a Codex. No se dispone de transcripciones de esas actividades manuales y no se midió ninguna comparación y no puede afirmarse que uno fuera indispensable.

### 3.2 Matriz
| Escenario | Elección | Motivo |
|---|---|---|
| Minutos hábiles y 75% | Código determinista | Auditable, reproducible, baja latencia y sin alucinación. |
| Explorar casos borde y ADR de consultas | Asistente GenAI en chat | Explora alternativas; requiere revisión humana y pruebas. |
| Anomalías de millones de métricas | ML clásico | Métodos estadísticos escalables; requiere datos, calibración y monitoreo. |
| Reportes abiertos fuera de reglas | LLM en ejecución con supervisión | Flexibilidad semántica, a costa de latencia, gasto y errores; no sustituye controles de seguridad. |

## 4. Economía de tokens

Medición real de la versión final antes de añadir el ADR: Python 3.10, tiktoken 0.14.0, `o200k_base`, 10 registros. El nivel bruto incluye únicamente los patrones `src/*.py`, `data/*.json`, `docs/adr/*.md`, no todo el repositorio; búsqueda incluye modelos y archivos con el símbolo. El supuesto LSP está emulado por AST, no se consultó servidor LSP. Los payloads y cantidades completas están en `evidencia/10_contexto_triaje_final.txt` y `evidencia/11_contexto_sla_final.txt`. El ADR añadido después cambia el alcance bruto si se repite; estos números son una instantánea.

| Símbolo | Estrategia | Archivos/nodos | Caracteres | Tokens | Ahorro vs bruto |
|---|---|---:|---:|---:|---:|
| Triaje | Bruto | 8 archivos | 31411 | 7942 | 0 |
| Triaje | Búsqueda | 2 archivos | 4565 | 1181 | 6761 (85,1%) |
| Triaje | AST tipo LSP | definición y referencias | 4618 | 1277 | 6665 (83,9%) |
| SLA | Bruto | 8 archivos | 31411 | 7942 | 0 |
| SLA | Búsqueda | 4 archivos | 23742 | 5794 | 2148 (27,0%) |
| SLA | AST tipo LSP | definición y referencias | 5270 | 1352 | 6590 (83,0%) |

Frente a búsqueda, AST ahorró 4442 tokens (76,7%) para SLA, pero costó 96 tokens adicionales (−8,1% de ahorro) para triaje: el extractor incluye todos los tipos relacionados y no garantiza mínimo semántico.

| Formato | Caracteres | Tokens | Ahorro frente a JSON indentado |
|---|---:|---:|---:|
| JSON indentado | 2942 | 878 | 0 |
| JSON compacto | 2641 | 728 | 150 (17,1%) |
| YAML | 2579 | 755 | 123 (14,0%) |
| Separado por `|` | 2171 | 617 | 261 (29,7%) |

El formato de barras es más pequeño en esta muestra, pero el generador no escapa separadores ni saltos de línea; para datos arbitrarios se prefiere JSON compacto seguro. Las salidas iniciales se midieron con estimador, no tiktoken, y no son comparables como conteos exactos. El archivo de codificación se descargó con el certificado local defectuoso y tiktoken verificó su hash integrado antes de usarlo.

## 5. Limitaciones y pendientes
El triaje es heurístico: las categorías amplias son candidatos de duplicidad y pueden producir falsos positivos; requiere evaluación con corpus independiente. No hay festivos ni DST. No se simuló aprobación humana del ADR; figura propuesto. Quedan pendientes las consultas independientes, la comparación de respuestas y la revisión docente conforme a la guía. No se ejecutó optimización N+1 ni ADR-001.

### Medición retrospectiva del original
Tras instalar tiktoken se volvió a extraer el archivo original intacto y se repitió la auditoría sobre esa copia, sin alterar el orden de la implementación. Para triaje: bruto 8219, búsqueda 1412, AST 1069; AST ahorra 7150 (87,0%) frente a bruto y 343 (24,3%) frente a búsqueda. Para SLA: bruto 8219, búsqueda 5821, AST 1133; AST ahorra 7086 (86,2%) y 4688 (80,5%), respectivamente. Las salidas `03b`, `04b` y `05b` en evidencia son tiktoken real; las primeras ejecuciones `03`–`05` conservan el estimador usado inicialmente.

## 6. Revisión posterior en contexto limpio
El estudiante declara haber iniciado una conversación nueva; no se verificó independencia técnica adicional. Codex recuperó el bloque LSP inicial y la plantilla mediante acceso limitado y utilizó el resumen proporcionado. La propuesta, el contexto y la metodología están en evidencia/sesion_limpia. Es una revisión posterior a la implementación, no una reproducción del flujo manual de la guía ni tres consultas independientes. La comparación detectó que superar el límite por segundos no activaba incumplimiento; se corrigió y se añadió una prueba. Las mediciones anteriores permanecen como instantáneas históricas de su alcance y fecha; el código cambió después y no se ha realizado una medición adicional.

# Actualización de Semana 4 — 2026-12-15

Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo.
Se inició el hito 006 desde la etiqueta semana-3 en una rama nueva. Roadmap,
ADR-006 y constitución 1.2.0 quedaron en 5b2c4ce; la tubería de especificación y
auditoría, en 5a14502, antes de implementar los evaluadores. Se conservan prompts
y respuestas reales de OpenCode. El primer implement se detuvo por defectos
verificables y Codex sustituyó el borrador; no se atribuye éxito inexistente a
ese intento ni se utilizan resultados simulados como evidencia.

Se añadió el perfil eval con pgvector/5433 y MLflow/5000, dos conjuntos golden,
scorers, jueces y registro por corrida. Las pruebas completas registraron 43
aprobadas y 17 subpruebas, con Ruff sin errores. Los archivos Python de src/
no cambian respecto de semana-3; solo se refuerzan sus restricciones Ruff.
Los resultados reales, limitaciones y pendientes están en
[EVALS_LOG](./EVALS_LOG.md). Los ocho casos dedup se prepararon en esta sesión,
porque el corpus original guiado no estaba disponible. La instrumentación
solicita un campo rationale adicional al verificador y declara esa influencia.

La ampliación posterior para reevaluar salidas congeladas registró 44 pruebas
y 17 subpruebas aprobadas. El juez inicial agotó su cuota diaria durante dedup;
se conserva la cobertura parcial y se comprobó Gemini 3.7 Flash para una
comparación adicional sin reclasificar. El triaje y su calibración mantienen
el modelo original. Se detectó que los reintentos nativos de MLflow no quedan
desactivados por la variable del harness y se corrigió esa descripción.

La auditoría posterior contrastó los assessments aceptados por MLflow y detectó
un retorno tardío contado después de timeout. Se preservaron los archivos y
métricas originales; una instantánea reconciliada documenta cobertura baseline
6/8 y agente 3/8. El código de exportación usa ahora result_df como fuente
autoritativa. La suite ampliada pasó 45 pruebas y 17 subpruebas. Las diez
valoraciones de apoyo enviadas por el usuario se conservaron con esa condición,
pendientes de confirmar su adopción personal antes de calcular la matriz humana.

### Cierre de calibración personal — 2026-12-15

El estudiante confirmó: «Sí, las revisé y las adopto como mi evaluación
personal». Se incorporaron sus diez veredictos y motivos como valoración
personal de Yeiner Arwawingumu Zapata Vallejo. Se conservaron la vista sin
diligenciar, las sugerencias iniciales y la confirmación literal; no se afirma
una revisión sin apoyo. Resultado: TP=5, TN=4, FP=1, FN=0, acuerdo 90 % y
kappa 0,8. El falso positivo corresponde a TRIAGE-09: el juez aceptó una
generalización de alcance que el estudiante rechazó. Se cierra el pendiente
humano de Semana 4 y se prepara su release independiente con ZIP auditado.

Se solicitó al estudiante valorar diez justificaciones reales del agente,
ocultando el juicio del modelo en el documento de revisión. No se inventan
etiquetas humanas ni acuerdo. Las ejecuciones automatizadas de Codex/OpenCode
se distinguen del trabajo manual de ChatGPT declarado por el estudiante.
No se ejecutó context_audit: sus instantáneas históricas no se sobrescriben ni
se presentan como mediciones del repositorio ampliado.

# Actualización de Semana 3 — 2026-12-14

## Cierre posterior para entrega

Se ejecutó en OpenCode la tubería constitution → specify → clarify → plan → tasks
→ analyze → implement como revisión posterior del código existente. Las respuestas
se conservan en evidencia/semana3/speckit-*; los contratos documentales incorrectos
generados en un primer intento se corrigieron contra el código y se repitieron
analyze e implement. La auditoría final tuvo cero hallazgos críticos o altos; se
corrigieron sus dos observaciones menores. No se acredita un orden anterior a la
implementación ni una ratificación académica no recibida.

La verificación final registró 25 pruebas y 17 subpruebas aprobadas, Ruff sobre
src y sobre el proyecto sin errores, MCP conectado y API Docker con PostgreSQL
conectado. Se añadieron contratos Pydantic de respuesta, prueba de paridad de los
tres canales, aislamiento offline de pytest y propagación de Gemini a Compose.
El análisis de TRIAGE_AGENT_LOG.md es apoyo técnico redactado con Codex, no una
transcripción ni una reflexión personal inventada del estudiante.

Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo.

Codex ejecutó seis casos reales mediante OpenCode en sesiones nuevas: cinco
clasificaciones con Gemini y una sesión con MCP sin clave. Las respuestas están
en [la batería final](./evidencia/semana3/opencode-20261214-202610/), y el alcance
metodológico está en [TRIAGE_AGENT_LOG.md](./TRIAGE_AGENT_LOG.md). No se atribuye
esta automatización al trabajo manual en ChatGPT declarado por el estudiante.
No se ejecutó nuevamente context_audit: las mediciones históricas siguientes
conservan sus fechas y alcances originales y no representan el proyecto ampliado.



# Semana 5 — 2026-12-15: seguridad, trazabilidad y calidad

Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo.
La Semana 4 se publicó como release/tag semana-4 en 892c4b7; su revisión personal de diez casos fue adoptada expresamente por el estudiante. Después se creó 007-security-hardening-gates.
Antes del código se registraron roadmap007 (bf4b374), ADR007/constitución1.3.0 (8192ea3), specify→clarify→plan→tasks→analyze de OpenCode (8cb47cc). Se conservaron borradores y correcciones automáticas, distinguiéndolos de revisión personal. RED local registró13 fallos antes de endurecer; las fuentes de semana-4 quedaron congeladas con hashes. RED live: triage4/6 y dedup4/6. GREEN live:6/6 para cada agente, sin juez. Ambos poison RAG fueron realmente recuperados y se verificó su limpieza.
Se implementaron V1/V2 en adaptadores secundarios, V3/V4 en entradas; el dominio no cambió. Se corrigieron tres S110 reales mediante mensajes genéricos, manteniendo SQL parametrizado. Ruff normal/S pasan.73 pruebas y17 subpruebas; cobertura conjunta81,95%, con limitación por módulo documentada. Se conserva cada fallo de infraestructura y reintento, sin presentar advertencias como éxito automático.
OpenCode generó un borrador de guardrails con sobrebloqueo; Codex lo corrigió y añadió controles benignos. Las primeras pruebas de prioridades no verificaban la separación de roles/XML: se reforzaron con inspección real de mensajes. La valoración personal de estos dos ejemplos se solicitó al estudiante y permanece pendiente hasta su respuesta. No se extiende la adopción personal de Semana4 a Semana5.
Se reconstruyeron ahora prerrequisitos ausentes de la práctica guiada. No se afirma que fueran realizados anteriormente. La declaración histórica del estudiante de trabajo manual en ChatGPT se mantiene diferenciada de estas automatizaciones de Codex/OpenCode. No se recalculó context_audit; instantáneas históricas intactas.


# Cierre de Semana 5 — 2026-12-16

Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo.
El estudiante confirmó personalmente la revisión y adopción de los dos hallazgos y sus correcciones de QA_SECURITY_LOG sección5. Se conserva [su mensaje literal disponible](./evidencia/semana5/confirmacion_revision_personal.json), sin inventar una transcripción completa. Esta confirmación resuelve el pendiente histórico anterior y no cambia la procedencia automatizada del análisis ni las limitaciones de tracing. Se actualizan los documentos y el ZIP, manteniendo las versiones previas.
