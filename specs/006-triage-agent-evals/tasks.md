---
description: "Task list for Triage Agent Evaluations and Quality Assurance (Hito 006)"
---

# Tasks: Triage Agent Evaluations and Quality Assurance (Hito 006)

**Input**: Design documents from `/specs/006-triage-agent-evals/` (`spec.md`, `plan.md`, `data-model.md`, `contracts/evaluation-contracts.md`, `research.md`, `quickstart.md`)

**Prerequisites**: plan.md (required), spec.md (required for user stories), research.md, data-model.md, contracts/

**Tests**: Offline test suites with test doubles and exact scorers are included.

**Organization**: Tasks are grouped by user story to enable independent implementation and testing of each story.

## Format: `[ID] [P?] [Story] Description`

- **[P]**: Can run in parallel (different files, no dependencies)
- **[Story]**: Which user story this task belongs to (e.g., US1, US2, US3)
- Include exact file paths in descriptions

---

## Phase 1: Setup (Shared Infrastructure)

**Purpose**: Project initialization and evaluation directory structure setup

- [x] T001 Create evaluation directory structure (`evals/datasets`, `evals/scorers`, `evals/reports`, `tests`) per implementation plan in `evals/`
- [x] T002 [P] Configure Ruff linting rules and TID251 restriction prohibiting `mlflow` imports in production source code (`src/`) in `src/domain/ruff.toml`, `src/application/ruff.toml`, `src/adapters/inbound/ruff.toml`
- [x] T003 [P] Initialize Docker Compose evaluation profile configuration (`db-eval` on port 5433 and MLflow server) in `docker-compose.yml`

---

## Phase 2: Foundational (Blocking Prerequisites)

**Purpose**: Core infrastructure that MUST be complete before ANY user story can be implemented

**⚠️ CRITICAL**: No user story work can begin until this phase is complete

- [x] T004 Setup isolated evaluation environment database connection validator (`prepare_eval_environment`) targeting `db-eval` in `evals/seed_corpus.py`
- [x] T005 [P] Implement test doubles and mock fixtures for offline test suites in `tests/conftest.py`
- [x] T006 [P] Configure environment management and fallback handling for evaluation execution in `evals/run_triage_eval.py y evals/run_dedup_eval.py`

**Checkpoint**: Foundation ready - user story implementation can now begin in parallel

---

## Phase 3: User Story 1 - Triage Evaluation Dataset and Exact/LLM Scorers (Priority: P1) 🎯 MVP

**Goal**: Implement golden triage dataset (10 cases), exact-match scorers, strategy contract validator, rule baseline wrapper, and LLM rationale quality judge.

**Independent Test**: Run offline test suites against the 10-case golden triage dataset using exact scorers and parameterized LLM judges without external network dependencies.

### Implementation for User Story 1

- [x] T007 [P] [US1] Create triage golden dataset with 10 cases conforming to `data-model.md` (`Triage Golden Case.id`, `Triage Golden Case.incident_id`, `Triage Golden Case.title`, `Triage Golden Case.raw_text`, `Triage Golden Case.expected_severity`, `Triage Golden Case.expected_team`, `Triage Golden Case.expected_agent_strategy`) in `evals/datasets/triage_golden.json`
- [x] T008 [P] [US1] Implement exact-match severity scorer (`severity_exact_match`) and team scorer (`team_exact_match`) in `evals/scorers/triage_scorers.py`
- [x] T009 [US1] Implement domain contract and strategy validator (`domain_contract_and_strategy`) ensuring literal severities (`P0`..`P3`), valid teams, and agent strategy matching in `evals/scorers/triage_scorers.py` (depends on T008)
- [x] T010 [P] [US1] Implement heuristic baseline wrapper (`triage_rules_baseline`) with `strategy_name="heuristic_baseline"` citing `Evaluation Run Record.strategy_name` in `evals/baselines.py`
- [x] T011 [US1] Implement LLM rationale quality judge (`build_triage_rationale_judge`) using `make_judge` with name `triage_rationale_quality`, model `gemini:/<GEMINI_JUDGE_MODEL>`, `feedback_value_type=Literal[yes, no]`, and `generate_rationale_first=True` in `evals/scorers/triage_scorers.py`
- [x] T012 [US1] Implement offline test suite for triage evaluations (`test_week4_triage_evals.py`) in `tests/test_week4_triage_evals.py`

**Checkpoint**: At this point, User Story 1 should be fully functional and testable independently

---

## Phase 4: User Story 2 - Deduplication Evaluation Dataset and Scorers (Priority: P2)

**Goal**: Implement deduplication golden dataset (8 cases), exact decision scorers, and evaluation runners.

**Independent Test**: Run deduplication test suites with predefined golden cases and exact match scorers.

### Implementation for User Story 2

- [x] T013 [P] [US2] Create deduplication golden dataset with 8 cases conforming to `data-model.md` (`Deduplication Golden Case.id`, `Deduplication Golden Case.title`, `Deduplication Golden Case.raw_text`, `Deduplication Golden Case.expected_is_duplicate`, `Deduplication Golden Case.expected_duplicate_of`) in `evals/datasets/dedup_golden.json`
- [x] T014 [P] [US2] Implement exact decision scorers for deduplication evaluation in `evals/scorers/dedup_scorers.py`
- [x] T015 [US2] Implement deduplication evaluation runners (`dedup_heuristic_baseline`, `dedup_langgraph_agent`) in `evals/run_triage_eval.py y evals/run_dedup_eval.py` (depends on T013, T014)
- [x] T016 [US2] Implement offline test suite for deduplication evaluations (`test_week4_dedup_evals.py`) in `tests/test_week4_dedup_evals.py`

**Checkpoint**: At this point, User Stories 1 AND 2 should both work independently

---

## Phase 5: User Story 3 - MLflow Experiment Tracking & Human Calibration (Priority: P3)

**Goal**: Implement isolated MLflow experiment tracking and human calibration records with confusion matrix metrics.

**Independent Test**: Verify MLflow experiment logging structure and check human calibration records.

### Implementation for User Story 3

- [x] T017 [P] [US3] Configure isolated MLflow tracking experiments (`incidentops-triage-evals`, `incidentops-dedup-evals`) and run recording conforming to `Evaluation Run Record.experiment_name` and `Evaluation Run Record.metrics` in `evals/run_triage_eval.py y evals/run_dedup_eval.py`
- [x] T018 [P] [US3] Prepare unlabelled human calibration records (10 authentic expert verdicts) conforming to `Human Calibration Record.incident_id`, `Human Calibration Record.agent_rationale`, `Human Calibration Record.human_verdict`, and `Human Calibration Record.confusion_category` in `evals/datasets/human_calibration.json`
- [x] T019 [US3] Implement confusion matrix calculation (TP, TN, FP, FN) and agreement rate scoring for human calibration in `evals/calibrate.py` (depends on T018)

**Checkpoint**: All user stories should now be independently functional

---

## Phase 6: Polish & Cross-Cutting Concerns

**Purpose**: Documentation updates, quickstart validation, and quality assurance checks

- [x] T020 [P] Update documentation and quickstart validation guide in `specs/006-triage-agent-evals/quickstart.md`
- [x] T021 [P] Run Ruff checks and verify zero `mlflow` imports in `src/` codebase
- [x] T022 Run complete offline test suites and validate all success criteria (SC-001 to SC-004)

---

## Dependencies & Execution Order

### Phase Dependencies

- **Setup (Phase 1)**: No dependencies - can start immediately
- **Foundational (Phase 2)**: Depends on Setup completion - BLOCKS all user stories
- **User Stories (Phase 3+)**: All depend on Foundational phase completion
  - User stories can then proceed in parallel (if staffed)
  - Or sequentially in priority order (P1 → P2 → P3)
- **Polish (Final Phase)**: Depends on all desired user stories being complete

### User Story Dependencies

- **User Story 1 (P1)**: Can start after Foundational (Phase 2) - No dependencies on other stories
- **User Story 2 (P2)**: Can start after Foundational (Phase 2) - May integrate with US1 but should be independently testable
- **User Story 3 (P3)**: Can start after Foundational (Phase 2) - May integrate with US1/US2 but should be independently testable

### Within Each User Story

- Models/datasets before scorers
- Scorers before validators/judges
- Core implementation before offline test suites
- Story complete before moving to next priority

### Parallel Opportunities

- All Setup tasks marked [P] can run in parallel
- All Foundational tasks marked [P] can run in parallel (within Phase 2)
- Once Foundational phase completes, all user stories can start in parallel (if team capacity allows)
- Datasets and scorers marked [P] within a story can run in parallel

---

## Parallel Example: User Story 1

```bash
# Launch dataset creation and exact scorer development together:
Task: "Create triage golden dataset with 10 cases conforming to data-model.md in evals/datasets/triage_golden.json"
Task: "Implement exact-match severity scorer and team scorer in evals/scorers/triage_scorers.py"
```

---

## Implementation Strategy

### MVP First (User Story 1 Only)

1. Complete Phase 1: Setup
2. Complete Phase 2: Foundational (CRITICAL - blocks all stories)
3. Complete Phase 3: User Story 1
4. **STOP and VALIDATE**: Test User Story 1 independently
5. Deploy/demo if ready

### Incremental Delivery

1. Complete Setup + Foundational → Foundation ready
2. Add User Story 1 → Test independently → Deploy/Demo (MVP!)
3. Add User Story 2 → Test independently → Deploy/Demo
4. Add User Story 3 → Test independently → Deploy/Demo
5. Each story adds value without breaking previous stories

---

## Notes

- [P] tasks = different files, no dependencies
- [Story] label maps task to specific user story for traceability
- Each user story should be independently completable and testable
- Zero `mlflow` imports in `src/` (enforced by Ruff TID251)
- Isolated `db-eval` database on port 5433

## Remediación de analyze antes de implementar
A1: T018 prepara diez registros con human_verdict=null; exclusivamente el estudiante suministra yes/no después de leer rationale reales. No crear veredictos. T019 calcula matriz únicamente si hay diez etiquetas humanas válidas. I1: triage_rules_baseline es nombre de corrida; heuristic_baseline es la estrategia del envoltorio. Son nombres distintos deliberadamente. Los golden tienen inputs y expectations (severity, recommended_team, expected_agent_strategy), según requisitos_guia.md. Los módulos públicos son run_triage_eval.py, run_dedup_eval.py, inspect_eval.py y scorers/dedup_scorers.py. Los helpers pueden ser internos. No se exige duración menor60s para llamadas externas; registrar tiempo observado.

## Estado verificable — 2026-12-15
Estudiante y autor: Yeiner Arwawingumu Zapata Vallejo.
T001–T021: infraestructura, código, plantillas de calibración y pruebas implementados. T018 prepara registros sin etiquetar; no acredita diez juicios humanos recibidos. T022 permanece abierto hasta completar las corridas reales y la calibración humana. Las pruebas offline ya registran 43 aprobadas y 17 subpruebas. Los módulos comunes y de instrumentación están en evals/common.py y evals/instrumentation.py; no se crearon subcarpetas runners/judges innecesarias. Los contratos JSON implementados usan inputs/expectations según la aclaración previa a implementar.

Actualización posterior: las comparaciones reales terminaron con cobertura parcial
del juez explícita y reconciliada contra MLflow. La suite ampliada registra 45
pruebas y 17 subpruebas aprobadas; las salidas 43/44 se conservan como históricas.
T022 sigue pendiente de la confirmación de adopción personal de las diez
valoraciones presentadas por el usuario como sugerencias de apoyo.

**Cierre posterior, 2026-12-15:** el estudiante confirmó su revisión y adopción
personal de los diez veredictos. Se calcularon TP=5, TN=4, FP=1, FN=0, acuerdo
90 % y kappa 0,8. T022 queda completo. Las referencias a pendiente en registros
anteriores describen el estado previo a esta confirmación; se conserva su historia.
