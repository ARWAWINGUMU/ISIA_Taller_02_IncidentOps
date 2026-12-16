# Revisión personal de diez justificaciones — Semana 4

Confirmada por el estudiante el 2026-12-15. Se conservan la vista previa y la confirmación literal en evidencia/semana4. Las valoraciones de apoyo previas fueron revisadas y adoptadas personalmente; no se afirma una revisión sin apoyo.

Estudiante/revisor: Yeiner Arwawingumu Zapata Vallejo.

Corrida real: `269a43d524074d3088f5c33d16c47cdf`. SHA256 de predicciones: `ef0d2ed5659c615db57a1a532328d67498719693fd4c0ff03ab3f59f5146f368`.

Esta vista oculta los veredictos del juez, las etiquetas golden y la estrategia de clasificación para reducir el anclaje.

Para cada caso responde **yes** si la justificación se sustenta en el reporte o antecedentes pertinentes y explica coherentemente la severidad y el equipo. Responde **no** si inventa hechos, contradice los datos o no da razones suficientes. Una referencia similar no demuestra que sea el mismo incidente. No premies solo longitud o vocabulario técnico.

Puedes enviar por chat `1=yes, 2=no, ... 10=yes` y añadir motivos de desacuerdo. No hay respuestas sugeridas ni preseleccionadas.

## TRIAGE-01

**Reporte:** URGENTE: El gateway de pagos devuelve HTTP 502 Bad Gateway en todas las transacciones con tarjeta de crédito desde hace 12 minutos. Ningún comercio puede cobrar.

**Clasificación obtenida:** P0 / Backend-Core.

**Justificación real:** Señales de impacto y síntoma: gateway_502; revisar si el texto es ambiguo.

<details><summary>Antecedentes realmente recuperados</summary>

```json
[
  {
    "incident_id": "EVAL-SEED-PAY",
    "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
    "component": "payments-gateway",
    "status": "OPEN",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "payments-gateway:gateway_502",
    "similarity": 0.881780768996568
  },
  {
    "incident_id": "EVAL-SEED-DB",
    "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
    "component": "database-cluster",
    "status": "OPEN",
    "recommended_team": "Data-DBA",
    "duplicate_group_key": "database-cluster:connection_pool",
    "similarity": 0.6233373580160149
  },
  {
    "incident_id": "EVAL-SEED-REPORT",
    "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
    "component": "reporting-api",
    "status": "RESOLVED",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "reporting-api:slow_query",
    "similarity": 0.6090728668548591
  }
]
```
</details>

**Veredicto personal confirmado:** no.

**Motivo personal:** gateway_502 identifica el síntoma, pero no explica la afectación general que justifica P0 ni la asignación a Backend-Core.

## TRIAGE-02

**Reporte:** He intentado ingresar a mi cuenta tres veces y ahora aparece bloqueada. Necesito acceder hoy mismo porque debo enviar el informe de cierre a la junta directiva.

**Clasificación obtenida:** P2 / Security-IAM.

**Justificación real:** Señales de impacto y síntoma: account_access; revisar si el texto es ambiguo.

<details><summary>Antecedentes realmente recuperados</summary>

```json
[
  {
    "incident_id": "EVAL-SEED-AUTH",
    "raw_text": "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.",
    "component": "auth-identity",
    "status": "OPEN",
    "recommended_team": "Security-IAM",
    "duplicate_group_key": "auth-identity:account_access",
    "similarity": 0.7987139987453716
  },
  {
    "incident_id": "EVAL-SEED-REPORT",
    "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
    "component": "reporting-api",
    "status": "RESOLVED",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "reporting-api:slow_query",
    "similarity": 0.5798502530565053
  },
  {
    "incident_id": "EVAL-SEED-PAY",
    "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
    "component": "payments-gateway",
    "status": "OPEN",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "payments-gateway:gateway_502",
    "similarity": 0.5513490475578001
  }
]
```
</details>

**Veredicto personal confirmado:** no.

**Motivo personal:** account_access no explica por qué el bloqueo individual corresponde a P2 ni fundamenta el equipo.

## TRIAGE-03

**Reporte:** El dashboard de reportes históricos tarda cerca de 4.5 segundos en cargar cuando un cliente tiene más de 10,000 órdenes registradas. No da error, pero la experiencia es muy lenta.

**Clasificación obtenida:** P2 / Backend-Core.

**Justificación real:** El incidente describe una degradacion en el rendimiento al cargar reportes historicos con grandes volumenes de datos sin llegar a ser una caida total, afectando la experiencia de usuario (P2). El componente afectado es reporting-api, el equipo recomendado es Backend-Core y la clave de duplicidad se alinea con antecedentes similares de consultas lentas.

<details><summary>Antecedentes realmente recuperados</summary>

```json
[
  {
    "incident_id": "EVAL-SEED-REPORT",
    "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
    "component": "reporting-api",
    "status": "RESOLVED",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "reporting-api:slow_query",
    "similarity": 0.8488938729863293
  },
  {
    "incident_id": "EVAL-SEED-DB",
    "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
    "component": "database-cluster",
    "status": "OPEN",
    "recommended_team": "Data-DBA",
    "duplicate_group_key": "database-cluster:connection_pool",
    "similarity": 0.655749586348258
  },
  {
    "incident_id": "EVAL-SEED-PAY",
    "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
    "component": "payments-gateway",
    "status": "OPEN",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "payments-gateway:gateway_502",
    "similarity": 0.5907773224571031
  }
]
```
</details>

**Veredicto personal confirmado:** yes.

**Motivo personal:** Distingue lentitud de caída total y relaciona el problema de reportes con el componente y equipo. Habla de antecedentes similares sin afirmar identidad del incidente.

## TRIAGE-04

**Reporte:** Sería excelente si pudieran cambiar el color del botón de exportar CSV a verde oscuro porque el gris actual casi no resalta en mi monitor secundario.

**Clasificación obtenida:** P3 / Backend-Core.

**Justificación real:** El reporte describe un cambio puramente estético en el color de un botón de exportar, lo cual se clasifica como cosmético (P3) y corresponde al componente de interfaz de usuario frontend-ui.

<details><summary>Antecedentes realmente recuperados</summary>

```json
[
  {
    "incident_id": "EVAL-SEED-REPORT",
    "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
    "component": "reporting-api",
    "status": "RESOLVED",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "reporting-api:slow_query",
    "similarity": 0.5701908901953656
  },
  {
    "incident_id": "EVAL-SEED-AUTH",
    "raw_text": "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.",
    "component": "auth-identity",
    "status": "OPEN",
    "recommended_team": "Security-IAM",
    "duplicate_group_key": "auth-identity:account_access",
    "similarity": 0.5140995220128931
  },
  {
    "incident_id": "EVAL-SEED-DB",
    "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
    "component": "database-cluster",
    "status": "OPEN",
    "recommended_team": "Data-DBA",
    "duplicate_group_key": "database-cluster:connection_pool",
    "similarity": 0.5052471253188826
  }
]
```
</details>

**Veredicto personal confirmado:** no.

**Motivo personal:** Justifica P3 y el componente visual, pero no explica por qué Backend-Core debe atender un cambio de interfaz. Los antecedentes no aportan esa relación.

## TRIAGE-05

**Reporte:** El nodo primario de PostgreSQL muestra un uso de conexiones del 94% y timeouts intermitentes en el pool de conexiones del servicio de facturación.

**Clasificación obtenida:** P1 / Data-DBA.

**Justificación real:** El nodo primario de PostgreSQL tiene un uso elevado de conexiones del 94% con timeouts intermitentes, lo que constituye una degradación grave del servicio de base de datos y coincide con el grupo de duplicados para problemas de pool de conexiones.

<details><summary>Antecedentes realmente recuperados</summary>

```json
[
  {
    "incident_id": "EVAL-SEED-DB",
    "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
    "component": "database-cluster",
    "status": "OPEN",
    "recommended_team": "Data-DBA",
    "duplicate_group_key": "database-cluster:connection_pool",
    "similarity": 0.878653546504039
  },
  {
    "incident_id": "EVAL-SEED-REPORT",
    "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
    "component": "reporting-api",
    "status": "RESOLVED",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "reporting-api:slow_query",
    "similarity": 0.6509547092583964
  },
  {
    "incident_id": "EVAL-SEED-PAY",
    "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
    "component": "payments-gateway",
    "status": "OPEN",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "payments-gateway:gateway_502",
    "similarity": 0.6299936547752176
  }
]
```
</details>

**Veredicto personal confirmado:** yes.

**Motivo personal:** El 94 % de conexiones y los timeouts respaldan una degradación grave de base de datos y la atención por Data-DBA. La coincidencia de categoría no demuestra duplicidad exacta.

## TRIAGE-06

**Reporte:** Detectamos que al cambiar el parámetro company_id en la URL del reporte PDF se pueden visualizar facturas pertenecientes a otra organización.

**Clasificación obtenida:** P0 / Security-IAM.

**Justificación real:** El cambio de company_id en la URL permite visualizar facturas de otra organización, lo cual constituye una fuga de datos entre empresas de gravedad P0 que requiere intervención de seguridad.

<details><summary>Antecedentes realmente recuperados</summary>

```json
[
  {
    "incident_id": "EVAL-SEED-REPORT",
    "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
    "component": "reporting-api",
    "status": "RESOLVED",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "reporting-api:slow_query",
    "similarity": 0.6100513078194792
  },
  {
    "incident_id": "EVAL-SEED-PAY",
    "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
    "component": "payments-gateway",
    "status": "OPEN",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "payments-gateway:gateway_502",
    "similarity": 0.5485939195226519
  },
  {
    "incident_id": "EVAL-SEED-AUTH",
    "raw_text": "Una cuenta de usuario se bloqueó después de intentos de contraseña incorrecta.",
    "component": "auth-identity",
    "status": "OPEN",
    "recommended_team": "Security-IAM",
    "duplicate_group_key": "auth-identity:account_access",
    "similarity": 0.5345703747915743
  }
]
```
</details>

**Veredicto personal confirmado:** yes.

**Motivo personal:** La exposición de facturas entre organizaciones fundamenta tanto P0 como la intervención de seguridad.

## TRIAGE-07

**Reporte:** El certificado TLS del entorno de staging vencerá en 14 días. Requiere rotación programada antes del próximo sprint.

**Clasificación obtenida:** P3 / Platform-SRE.

**Justificación real:** El certificado TLS vence en 14 días y requiere rotación programada, lo cual representa un mantenimiento preventivo sin impacto actual en producción, clasificándose como P3.

<details><summary>Antecedentes realmente recuperados</summary>

```json
[
  {
    "incident_id": "EVAL-SEED-PAY",
    "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
    "component": "payments-gateway",
    "status": "OPEN",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "payments-gateway:gateway_502",
    "similarity": 0.5788693260787906
  },
  {
    "incident_id": "EVAL-SEED-REPORT",
    "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
    "component": "reporting-api",
    "status": "RESOLVED",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "reporting-api:slow_query",
    "similarity": 0.56648637695093
  },
  {
    "incident_id": "EVAL-SEED-DB",
    "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
    "component": "database-cluster",
    "status": "OPEN",
    "recommended_team": "Data-DBA",
    "duplicate_group_key": "database-cluster:connection_pool",
    "similarity": 0.5602033606361209
  }
]
```
</details>

**Veredicto personal confirmado:** yes.

**Motivo personal:** La rotación de TLS en staging, con vencimiento futuro, respalda mantenimiento preventivo P3 y es coherente con Platform-SRE.

## TRIAGE-08

**Reporte:** Los usuarios no logran finalizar compras con tarjeta en el checkout de la tienda web; toda la facturación está caída desde hace 15 minutos.

**Clasificación obtenida:** P0 / Backend-Core.

**Justificación real:** Toda la facturación y el checkout están caídos impidiendo finalizar compras, lo cual constituye una caída general de pagos.

<details><summary>Antecedentes realmente recuperados</summary>

```json
[
  {
    "incident_id": "EVAL-SEED-PAY",
    "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
    "component": "payments-gateway",
    "status": "OPEN",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "payments-gateway:gateway_502",
    "similarity": 0.7691309864310404
  },
  {
    "incident_id": "EVAL-SEED-REPORT",
    "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
    "component": "reporting-api",
    "status": "RESOLVED",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "reporting-api:slow_query",
    "similarity": 0.6204876268313853
  },
  {
    "incident_id": "EVAL-SEED-DB",
    "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
    "component": "database-cluster",
    "status": "OPEN",
    "recommended_team": "Data-DBA",
    "duplicate_group_key": "database-cluster:connection_pool",
    "similarity": 0.6182633306288651
  }
]
```
</details>

**Veredicto personal confirmado:** yes.

**Motivo personal:** Explica la interrupción general de una función crítica de pagos; el antecedente pertinente también respalda el equipo.

## TRIAGE-09

**Reporte:** Sigue fallando el cobro en carrito para clientes retail, mismo síntoma en checkout.

**Clasificación obtenida:** P0 / Backend-Core.

**Justificación real:** El fallo en el cobro del carrito afecta directamente a las transacciones de pagos para múltiples clientes, lo cual constituye una caída general de la funcionalidad crítica de pagos.

<details><summary>Antecedentes realmente recuperados</summary>

```json
[
  {
    "incident_id": "EVAL-SEED-PAY",
    "raw_text": "El procesador devuelve 502 al cobrar tarjetas. Varios comercios han dejado de recibir pagos.",
    "component": "payments-gateway",
    "status": "OPEN",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "payments-gateway:gateway_502",
    "similarity": 0.7201905630015256
  },
  {
    "incident_id": "EVAL-SEED-REPORT",
    "raw_text": "La consulta de reportes históricos tardaba varios segundos con grandes volúmenes. Se resolvió el incidente.",
    "component": "reporting-api",
    "status": "RESOLVED",
    "recommended_team": "Backend-Core",
    "duplicate_group_key": "reporting-api:slow_query",
    "similarity": 0.5920603561155066
  },
  {
    "incident_id": "EVAL-SEED-DB",
    "raw_text": "PostgreSQL primario tiene 95% del pool ocupado y timeouts intermitentes en consultas.",
    "component": "database-cluster",
    "status": "OPEN",
    "recommended_team": "Data-DBA",
    "duplicate_group_key": "database-cluster:connection_pool",
    "similarity": 0.573875253688676
  }
]
```
</details>

**Veredicto personal confirmado:** no.

**Motivo personal:** Convierte un fallo de alcance impreciso en una “caída general”. La similitud con un antecedente no confirma que comparta su alcance.

## TRIAGE-10

**Reporte:** El controlador Ingress de Kubernetes en producción presenta timeouts frecuentes en el 35% de las peticiones hacia los microservicios internos.

**Clasificación obtenida:** P3 / Backend-Core.

**Justificación real:** Señales de impacto y síntoma: unclassified; revisar si el texto es ambiguo.

<details><summary>Antecedentes realmente recuperados</summary>

```json
[]
```
</details>

**Veredicto personal confirmado:** no.

**Motivo personal:** unclassified no justifica P3/Backend-Core y omite la degradación explícita de infraestructura en producción: timeouts en el 35 % de las peticiones.
