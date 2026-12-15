# ADR-006: Selección de plataforma de evaluación y trazabilidad para agentes ML (MLflow 3.18)

- **Estado**: Aceptado
- **Fecha**: 2026-12-14
- **Autor(es)**: Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex
- **Reemplaza a**: Ninguno (extiende las capacidades analíticas sin alterar el dominio ni la base operativa).

## 1. Contexto y Problema
El sistema IncidentOps requiere evaluar rigurosamente el comportamiento de agentes de triaje y deduplicación basados en modelos de lenguaje (LLMs), comparando líneas base heurísticas contra adaptadores agénticos (LangGraph). Se requiere una plataforma de evaluación y observabilidad que soporte anotación, ejecución de evaluadores (scorers), jueces con LLM y registro de métricas de precisión, cobertura y cumplimiento de contratos, manteniendo estricto aislamiento respecto al dominio de producción (`src/`) y la base de datos operativa de incidentes (`db`).

## 2. Opciones Consideradas
1. **MLflow 3.18 (Autohospedado con SQLite y perfil eval)**: 
   - *Ventajas*: Licenciamiento Apache 2.0 abierto y permisivo; integración nativa con Python y `mlflow.genai.evaluate`; tracking SQLite y artefactos en el volumen `mlflow_data`; corpus de incidentes separado en PostgreSQL/pgvector (`db-eval`); separación de infraestructura mediante perfil Docker `eval` sin cuenta comercial de tracking.
   - *Desventajas*: Requiere configuración y gestión local del servidor de tracking y almacenamiento.
2. **LangSmith**: 
   - *Ventajas*: Plataforma comercial optimizada para ecosistema LangChain con excelentes herramientas de UI de debugging y traces.
   - *Desventajas*: El despliegue self-hosted requiere licenciamiento Enterprise y orquestación Kubernetes, inviable para el alcance y costos del proyecto académico.
3. **Arize Phoenix**: 
   - *Ventajas*: Excelente soporte de OpenTelemetry y evaluación offline/online para trazas de LLMs.
   - *Desventajas*: Elastic License 2.0 (ELv2) no equivale a Apache 2.0; permite autohospedaje gratuito con condiciones de licencia distintas. Su integración requiere coordinar varios paquetes de evaluación y OpenTelemetry.
4. **Langfuse**: 
   - *Ventajas*: Núcleo bajo licencia MIT y capacidades avanzadas de observabilidad y evaluación.
   - *Desventajas*: El despliegue autohospedado completo requiere una arquitectura compleja de 7 servicios concurrentes (web, worker, gateway, ClickHouse, MinIO, Redis y Postgres), lo que representa una carga de infraestructura excesiva para corridas de evaluación acotadas.

## 3. Decisión Arquitectónica
Se adopta **MLflow 3.18.0** bajo licencia Apache 2.0, con tracking SQLite y artefactos en el volumen `mlflow_data`. El corpus se aloja en otro contenedor, **`db-eval` con PostgreSQL/pgvector**, puerto local 5433 y volumen `postgres_eval_data`; nunca en `db` operativa. Ambos servicios pertenecen al perfil `eval`. El código de evaluación reside en `evals/`; el núcleo no depende de MLflow. Gemini sigue siendo un proveedor externo con cuotas y posibles costos, aunque el tracking se autohospede.

```mermaid
flowchart LR
    subgraph APP[Aplicación operativa]
        ADAPTERS["src/adapters"] --> CORE["src/domain y src/application"]
        ADAPTERS --> OPDB[(db PostgreSQL operativa)]
    end
    subgraph EVALUATION[Evaluación aislada y perfil eval]
        EVALS["evals/: runners, scorers y datasets"] --> MLFLOW[MLflow 3.18.0]
        MLFLOW --> TRACKING[(mlflow_data: SQLite y artefactos)]
        EVALS --> DBEVAL[(db-eval PostgreSQL con pgvector)]
    end
    EVALS -. dependencia de contratos de código .-> CORE
```

## 4. Consecuencias y Trade-offs
- **Positivas**: 
  - Cumplimiento de licenciamiento abierto (Apache 2.0).
  - Aislamiento robusto de datos y código de producción (`src/` y base de datos operativa intactos).
  - Capacidades nativas de evaluación de LLM (`mlflow.genai.evaluate`) con registro estructurado de métricas y metadatos de jueces con LLM (con modelo configurable).
- **Negativas**: 
  - Mantenimiento local de la infraestructura de contenedores de evaluación (`db-eval` y `mlflow`).
  - Dependencia de disponibilidad de API de modelos externos para la ejecución de jueces con LLM, cuyos costos de inferencia deben gestionarse operativamente.
- **Fuentes oficiales consultadas**:
  - [MLflow License (v3.18.0)](https://github.com/mlflow/mlflow/blob/v3.18.0/LICENSE.txt)
  - [LangSmith Self-Hosting Requirements](https://support.langchain.com/articles/7011309930-how-do-i-obtain-a-self-hosted-langsmith-license-key)
  - [Arize Phoenix Self-Hosting License](https://github.com/Arize-ai/phoenix/blob/main/docs/phoenix/self-hosting/license.mdx)
  - [Langfuse Self-Hosting Docker Compose Deployment](https://langfuse.com/self-hosting/deployment/docker-compose)
  - [Langfuse License](https://github.com/langfuse/langfuse/blob/main/LICENSE)
