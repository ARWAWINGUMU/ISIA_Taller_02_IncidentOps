import json
from dataclasses import asdict
from datetime import datetime
import typer
from src.adapters.outbound.factory import create_repository
from src.application.services import IncidentNotFoundError, IncidentService

app = typer.Typer(no_args_is_help=True)


@app.callback()
def main():
    pass


def emit(value):
    typer.echo(json.dumps(value, ensure_ascii=False, default=str))


def service():
    return IncidentService(create_repository())


@app.command()
def triage(incident_id: str = typer.Option(...), raw_text: str = typer.Option(...)):
    try:
        emit(asdict(service().triage_incident(incident_id, raw_text)))
    except ValueError as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(1) from exc


@app.command()
def create(title: str = typer.Option(...), raw_text: str = typer.Option(...), incident_id: str = typer.Option(None), created_at: str = typer.Option(None), status: str = typer.Option('OPEN')):
    try:
        emit(service().create_incident(title, raw_text, incident_id, datetime.fromisoformat(created_at) if created_at else None, status))
    except ValueError as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(1) from exc


@app.command()
def sla(incident_id: str = typer.Option(...), reference_time: str = typer.Option(None)):
    try:
        emit(service().evaluate_incident_sla(incident_id, datetime.fromisoformat(reference_time) if reference_time else None))
    except (ValueError, TypeError, IncidentNotFoundError) as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(1) from exc


@app.command()
def summary(component: str = typer.Option(None), reference_time: str = typer.Option(None)):
    try:
        emit(service().get_active_incidents_summary(component, datetime.fromisoformat(reference_time) if reference_time else None))
    except (ValueError, TypeError) as exc:
        typer.echo(str(exc), err=True)
        raise typer.Exit(1) from exc


@app.command()
def health():
    try:
        ok = service().check_health()
    except Exception:
        ok = False
    emit({'status': 'ok' if ok else 'error', 'database': 'connected' if ok else 'unavailable'})
    if not ok:
        raise typer.Exit(1)


if __name__ == '__main__':
    app()
