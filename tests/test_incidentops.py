import json
import unittest
from datetime import datetime, timedelta, timezone
from pathlib import Path
from src.models import Incident
from src.sla_calculator import evaluate_sla_status
from src.triage_rules import classify_incident_report


class TriageTests(unittest.TestCase):
    def test_samples(self):
        records = json.loads(
            Path("data/sample_incidents.json").read_text(encoding="utf-8")
        )
        expected = [
            ("P0", "payments-gateway", "Backend-Core", "gateway_502"),
            ("P2", "auth-identity", "Security-IAM", "account_access"),
            ("P2", "reporting-api", "Backend-Core", "large_dataset_latency"),
            ("P3", "frontend-ui", "Backend-Core", "visual_change"),
            ("P1", "database-cluster", "Data-DBA", "connection_saturation"),
            ("P0", "payments-gateway", "Backend-Core", "gateway_502"),
            ("P0", "auth-identity", "Security-IAM", "cross_tenant_exposure"),
            ("P2", "reporting-api", "Backend-Core", "large_dataset_latency"),
            ("P2", "reporting-api", "Backend-Core", "export_latency"),
            ("P3", "infra-certificates", "Platform-SRE", "certificate_expiry"),
        ]
        for record, (sev, component, team, symptom) in zip(records, expected):
            with self.subTest(record=record["id"]):
                r = classify_incident_report(record["id"], record["raw_text"])
                self.assertEqual(
                    (
                        r.severity,
                        r.component,
                        r.recommended_team,
                        r.duplicate_group_key,
                    ),
                    (sev, component, team, component + ":" + symptom),
                )

    def test_new_ids_and_urgency(self):
        self.assertEqual(
            classify_incident_report(
                "new", "Mi cuenta está bloqueada y es urgente hoy"
            ).severity,
            "P2",
        )
        self.assertEqual(
            classify_incident_report(
                "x", "La pasarela de pagos retorna 502"
            ).duplicate_group_key,
            "payments-gateway:gateway_502",
        )
        self.assertEqual(
            classify_incident_report(
                "y", "Al cambiar company_id veo datos de otra empresa"
            ).severity,
            "P0",
        )


class SLATests(unittest.TestCase):
    def evaluate(self, severity, start, end, status="OPEN", resolved=None):
        return evaluate_sla_status(
            Incident("x", "", "", severity, status, start, resolved), end
        )

    def test_calendar_cases(self):
        cases = [
            ("P2", datetime(2026, 11, 6, 17), datetime(2026, 11, 9, 9), 120),
            ("P2", datetime(2026, 11, 6, 18, 30), datetime(2026, 11, 9, 8, 30), 30),
            ("P3", datetime(2026, 11, 7, 9), datetime(2026, 11, 9, 8, 30), 30),
            ("P2", datetime(2026, 11, 6, 17), datetime(2026, 11, 16, 9), 3120),
            ("P0", datetime(2026, 11, 6, 17), datetime(2026, 11, 9, 9), 3840),
            ("P1", datetime(2026, 11, 7, 9), datetime(2026, 11, 7, 10), 60),
            ("P2", datetime(2026, 11, 9, 7), datetime(2026, 11, 9, 7, 59), 0),
        ]
        for sev, start, end, expected in cases:
            with self.subTest(start=start, sev=sev):
                self.assertEqual(
                    self.evaluate(sev, start, end).elapsed_minutes, expected
                )

    def test_threshold_and_breach(self):
        start = datetime(2026, 11, 9, 8)
        for minute, breach, escalation in [
            (359, False, False),
            (360, False, True),
            (480, False, True),
            (481, True, True),
        ]:
            r = self.evaluate("P2", start, start + timedelta(minutes=minute))
            self.assertEqual(
                (r.is_breached, r.requires_escalation), (breach, escalation)
            )
        r = self.evaluate("P0", start, start + timedelta(minutes=60, seconds=1))
        self.assertEqual(
            (r.elapsed_minutes, r.is_breached, r.requires_escalation), (60, True, True)
        )
        r = self.evaluate(
            "P2",
            start,
            start + timedelta(minutes=500),
            "RESOLVED",
            start + timedelta(minutes=481),
        )
        self.assertEqual(
            (r.elapsed_minutes, r.is_breached, r.requires_escalation),
            (481, True, False),
        )

    def test_invalid_and_rounding(self):
        start = datetime(2026, 11, 9, 8)
        self.assertEqual(
            self.evaluate("P2", start, start + timedelta(seconds=119)).elapsed_minutes,
            1,
        )
        for end, status, resolved in [
            (start - timedelta(seconds=1), "OPEN", None),
            (start, "RESOLVED", None),
            (start, "OPEN", start),
            (start, "RESOLVED", start + timedelta(minutes=1)),
        ]:
            with self.assertRaises(ValueError):
                self.evaluate("P2", start, end, status, resolved)
        with self.assertRaises(ValueError):
            self.evaluate("P0", start, start.replace(tzinfo=timezone.utc))


if __name__ == "__main__":
    unittest.main()
