# Feature Specification: Triage Agent Evaluations and Quality Assurance

**Estudiante y autor:** Yeiner Arwawingumu Zapata Vallejo, con apoyo de Codex/OpenCode.

**Feature Branch**: `006-triage-agent-evals`

**Created**: 2026-12-14

**Status**: Draft

## Clarifications

### Session 2026-12-14
- Q: How should rule-based baselines be evaluated without modifying production source code (`src/`)? → A: Use a local wrapper in `evals/` to support `strategy_name` (`heuristic_baseline`), keeping `src/` completely unmodified.
- Q: How should LLM rationale quality judge outputs (`yes`/`no`) be stored and averaged? → A: Conserve categorical `yes`/`no` verdicts and map to `1`/`0` respectively to calculate comparable numerical means.
- Q: How are human calibration records populated for agent rationales? → A: Leave human verdicts pending for real expert review (10 authentic verdicts, no AI generation) to calculate confusion matrix metrics (TP, TN, FP, FN) and agreement rates.
- Q: How is the deduplication evaluation dataset structured given that no practice dataset was supplied? → A: Reconstruct explicit 8 golden deduplication test cases in `evals/datasets/dedup_golden.json` and score with exact match without inventing absent detector rationales.
- Q: How do evaluation scripts ensure isolation from the production database? → A: Validate that `prepare_eval_environment` targets `db-eval` (port 5433) exclusively, prohibiting operational `DATABASE_URL`, and compare complete evaluation runs with fallback counted as failed strategy.


**Input**: User description: "Autor: Yeiner Arwawingumu Zapata Vallejo. Nueva Semana4 desde commit1d06e34; NO es revisión posterior. Lee evidencia/semana4/requisitos_guia.md y 00_inicio.md. Respeta secuencia causal: roadmap, ADR006, constitución, specify, clarify, plan, tasks, analyze y solo después implement..."

## User Scenarios & Testing *(mandatory)*

### User Story 1 - Triage Evaluation Dataset and Exact/LLM Scorers (Priority: P1)

As an incident operations quality lead, I want a standardized golden dataset of ten diverse incident triage scenarios and automated exact-match and LLM judges so that I can objectively measure and verify triage classification accuracy (severity and team) and rationale groundedness for both heuristic baselines and LangGraph agents.

**Why this priority**: Evaluating triage agent performance against gold standards is the core requirement of Semana 4 quality assurance, ensuring reliable classification before operational deployment.

**Independent Test**: Can be fully tested by running offline test suites against the 10-case golden triage dataset using exact scorers and parameterized LLM judges without external network dependencies.

**Acceptance Scenarios**:

1. **Given** the 10-case triage golden dataset, **When** evaluated using exact-match scorers for severity and team, **Then** correct classifications yield positive feedback while mismatches yield precise failure diagnostics.
2. **Given** agent triage outputs and reasoning rationales, **When** evaluated by the LLM rationale groundedness judge, **Then** feedback distinguishes grounded rationales (yes/no) and supports aggregate reporting.

---

### User Story 2 - Deduplication Evaluation Dataset and Scorers (Priority: P2)

As a system reliability engineer, I want deduplication golden test cases and exact decision scorers so that I can evaluate duplication detection accuracy, short-circuit behavior, and rationale quality.

**Why this priority**: Deduplication evaluation complements triage verification by validating incident deduplication accuracy against benchmark datasets.

**Independent Test**: Can be tested by running deduplication test suites with predefined golden cases and exact match scorers.

**Acceptance Scenarios**:

1. **Given** eight golden deduplication test cases, **When** running deduplication evaluation runners, **Then** exact match scores verify correct duplicate detection decisions and rationales.

---

### User Story 3 - MLflow Experiment Tracking & Human Calibration (Priority: P3)

As a governance reviewer, I want experiment tracking in isolated MLflow environments and human calibration workflows for agent rationales so that evaluation results are transparently logged and verified against human expert judgment without automated hallucination.

**Why this priority**: Ensures rigorous tracking and human-in-the-loop validation of AI agent performance metrics.

**Independent Test**: Can be tested by verifying MLflow experiment logging structure and checking human calibration records.

**Acceptance Scenarios**:

1. **Given** completed evaluation runs, **When** logged to MLflow under isolated tracking URIs, **Then** experiment metrics, parameters, and results are fully retrievable.
2. **Given** agent reasoning rationales, **When** reviewed by human experts, **Then** 10 authentic human verdicts are recorded to calculate calibration metrics (TP, TN, FP, FN, agreement) without AI generation of human judgments.

---

### Edge Cases

- What happens when evaluation runs encounter missing or malformed golden data records? -> System fails gracefully with descriptive validation errors.
- How does the system handle LLM judge failures or unavailability during evaluation? -> Evaluation reports fallback behavior or allows skipping the judge via configuration while retaining exact-match metrics.

## Requirements *(mandatory)*

### Functional Requirements

- **FR-001**: System MUST provide a golden dataset of exactly ten triage incident cases containing inputs and expected agent strategy expectations (P0-P3 severities and standard teams).
- **FR-002**: System MUST provide exact-match scorers for severity and team classification against golden expectations.
- **FR-003**: System MUST implement a contract and strategy validator ensuring adherence to valid literal severities, teams, and strategy matching, rejecting baselines evaluated as agents.
- **FR-004**: System MUST provide an LLM rationale quality judge configured with specified model parameters, binary yes/no feedback types, and rationale generation checks.
- **FR-005**: System MUST execute evaluation runners for both rule-based baselines and LangGraph agents, recording outputs, rationales, and judges.
- **FR-006**: System MUST integrate experiment tracking via MLflow for triage and deduplication evaluations in isolated evaluation environments.
- **FR-007**: System MUST provide deduplication evaluation datasets and scorers for evaluating duplicate detection accuracy.
- **FR-008**: System MUST support offline test execution using test doubles without requiring live LLM API calls or production database connections.
- **FR-009**: System MUST support human calibration workflows recording authentic human verdicts on agent rationales for calculation of confusion matrix metrics and agreement rates.
- **FR-010**: System MUST strictly isolate all evaluation dependencies and logging outside production source code (`src/`), ensuring zero `mlflow` imports in production modules.

### Key Entities

- **Triage Golden Case**: Represents a benchmark incident input with expected severity, team, and agent strategy.
- **Evaluation Run**: Represents a tracked execution of a triage or deduplication runner against a dataset, recording metrics and judge feedback.
- **Human Calibration Record**: Represents expert human verification (yes/no) of an agent rationale for calibration scoring.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: 100% of the 10 triage golden cases and 8 deduplication golden cases are successfully processed by evaluation runners.
- **SC-002**: Exact-match and contract scorers correctly validate 100% of baseline and agent classification outputs.
- **SC-003**: Evaluation experiments successfully log metrics and parameters to MLflow tracking storage without polluting production code or database.
- **SC-004**: Offline test suites achieve 100% test pass rates using test doubles without external network access.

## Assumptions

- Evaluation datasets and runners operate in dedicated evaluation directories (`evals/`) and isolated containers (`db-eval`, `mlflow`).
- Production code (`src/`) remains unmodified by evaluation runner execution.
- Human calibration verdicts are provided by qualified human reviewers without automated synthesis.

## Contratos normativos de la guía

Los casos y etiquetas de TRIAGE-01 a TRIAGE-10 son exactamente los descritos en
evidencia/semana4/requisitos_guia.md. Los golden no se insertan como antecedentes
ni se usan para modificar prompts runtime. El corpus semilla es independiente.

Scorers públicos: severity_exact_match, team_exact_match,
domain_contract_and_strategy y build_triage_rationale_judge. Los tres primeros
usan @scorer y Feedback; el contrato verifica las cuatro severidades, los cuatro
equipos válidos y expected_agent_strategy=langgraph_agent. Un baseline o un
heuristic_fallback no pasa como agente aunque acierte severidad y equipo.

El juez se crea con make_judge(name=triage_rationale_quality,
model=gemini:/<GEMINI_JUDGE_MODEL>, feedback_value_type=Literal[yes,no],
generate_rationale_first=True). Se conserva el yes/no y su explicación; para
la media se registra también una representación numérica1/0. Un fallo del juez
no se transforma en un no ficticio: se informa como no medido y se registra
cobertura. --skip-judge permite evaluar solo métricas deterministas.

Las corridas triage_rules_baseline y triage_langgraph_agent pertenecen a
incidentops-triage-evals; dedup_heuristic_baseline y dedup_langgraph_agent a
incidentops-dedup-evals. prepare_eval_environment valida explícitamente db-eval
antes de escribir. DATABASE_URL operativa no es un destino de fallback.

El baseline se envuelve dentro de evals/ para etiquetar heuristic_baseline;
no se cambia src/. La instrumentación del detector registra datos reales y
explica cualquier adaptación necesaria para observar su justificación ausente.
No se atribuye esa instrumentación al comportamiento runtime no instrumentado.

La especificación y clarificación se generaron antes de implementar. Los Q/A
son decisiones técnicas derivadas de requisitos suministrados, no una
transcripción de respuestas personales. La calibración humana permanece
pendiente hasta recibir diez veredictos auténticos sobre resultados concretos.
