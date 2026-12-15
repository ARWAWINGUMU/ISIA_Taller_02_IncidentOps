from dataclasses import asdict
from datetime import datetime
from fastapi import FastAPI, HTTPException
from fastapi.responses import JSONResponse
from src.adapters.inbound.api.schemas import CreateIncidentRequest, TriageRequest, TriageResponse, IncidentCreatedResponse
from src.adapters.outbound.factory import create_incident_service
from src.application.services import IncidentNotFoundError, IncidentService


def create_app(repository=None):
    app = FastAPI(title='IncidentOps')
    service = IncidentService(repository) if repository is not None else create_incident_service()

    @app.post('/api/v1/incidents/triage', response_model=TriageResponse)
    def triage(request: TriageRequest):
        return asdict(service.triage_incident(request.incident_id, request.raw_text))

    @app.get('/api/v1/incidents/summary')
    def summary(component: str | None = None, reference_time: datetime | None = None):
        try:
            return service.get_active_incidents_summary(component, datetime.fromisoformat(reference_time.isoformat()) if reference_time else None)
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc

    @app.post('/api/v1/incidents', status_code=201, response_model=IncidentCreatedResponse)
    def create(request: CreateIncidentRequest):
        try:
            return service.create_incident(**request.model_dump())
        except ValueError as exc:
            raise HTTPException(422, str(exc)) from exc

    @app.get('/api/v1/incidents/{incident_id}/sla')
    def sla(incident_id: str, reference_time: datetime | None = None):
        try:
            return service.evaluate_incident_sla(incident_id, datetime.fromisoformat(reference_time.isoformat()) if reference_time else None)
        except IncidentNotFoundError as exc:
            raise HTTPException(404, 'Incidente no encontrado') from exc
        except (ValueError, TypeError) as exc:
            raise HTTPException(422, str(exc)) from exc

    @app.get('/health')
    def health():
        ok = service.check_health()
        return JSONResponse(status_code=200 if ok else 503, content={'status': 'ok' if ok else 'error', 'database': 'connected' if ok else 'unavailable'})

    return app


app = create_app()
