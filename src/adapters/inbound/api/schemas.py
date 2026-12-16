from datetime import datetime
from typing import Literal
from pydantic import BaseModel, Field, field_validator


class TriageResponse(BaseModel):
    incident_id: str
    severity: Literal['P0', 'P1', 'P2', 'P3']
    component: str
    rationale: str
    consistency_ratio: float
    recommended_team: str
    duplicate_group_key: str
    strategy: str = 'heuristic'
    similar_incident_ids: list[str] = Field(default_factory=list, max_length=3)


class IncidentCreatedResponse(TriageResponse):
    title: str
    status: str
    created_at: datetime
    resolved_at: datetime | None = None
    is_duplicate: bool
    duplicate_of: list[str]
    triage_strategy: str


class TriageRequest(BaseModel):
    incident_id: str = Field(max_length=64)
    raw_text: str = Field(max_length=4000)

    @field_validator('incident_id', 'raw_text')
    @classmethod
    def nonempty(cls, value):
        if not value.strip():
            raise ValueError('El campo no puede estar vacío')
        return value.strip()


class CreateIncidentRequest(BaseModel):
    title: str = Field(max_length=200)
    raw_text: str = Field(max_length=4000)
    incident_id: str | None = Field(default=None, min_length=1, max_length=64)
    created_at: datetime | None = None
    status: Literal['OPEN', 'IN_PROGRESS', 'ESCALATION_REQUIRED'] = 'OPEN'

    @field_validator('title', 'raw_text')
    @classmethod
    def nonempty(cls, value):
        if not value.strip():
            raise ValueError('El campo no puede estar vacío')
        return value.strip()
