from datetime import datetime
from typing import Literal
from pydantic import BaseModel, field_validator


class TriageRequest(BaseModel):
    incident_id: str
    raw_text: str

    @field_validator('incident_id', 'raw_text')
    @classmethod
    def nonempty(cls, value):
        if not value.strip():
            raise ValueError('El campo no puede estar vacío')
        return value.strip()


class CreateIncidentRequest(BaseModel):
    title: str
    raw_text: str
    incident_id: str | None = None
    created_at: datetime | None = None
    status: Literal['OPEN', 'IN_PROGRESS', 'ESCALATION_REQUIRED'] = 'OPEN'

    @field_validator('title', 'raw_text')
    @classmethod
    def nonempty(cls, value):
        if not value.strip():
            raise ValueError('El campo no puede estar vacío')
        return value.strip()
