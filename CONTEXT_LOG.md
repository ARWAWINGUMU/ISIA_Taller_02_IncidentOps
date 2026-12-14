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

