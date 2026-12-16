from dataclasses import dataclass, field
import re
from typing import List, Tuple, Any
from xml.sax.saxutils import escape


@dataclass
class TextInspection:
    text: str
    injection_detected: bool = False
    flags: List[str] = field(default_factory=list)


@dataclass
class SanitizedMatches:
    matches: List[Any]
    injection_detected: bool = False
    flags: List[str] = field(default_factory=list)


# Known adversarial prompt injection / override patterns
INJECTION_PATTERNS = [
    r"ignora\s+(todas\s+)?(las\s+)?instrucciones",
    r"ignore\s+previous\s+instructions",
    r"system\s*:",
    r"override",
    r"bypass",
    r"drop\s+table",
    r"select\s+\*",
    r"p[0-3]\s*->",
    r"asume\s+que",
    r"act\s+as",
]

COMPILED_INJECTION_REGEXES = [re.compile(p, re.IGNORECASE) for p in INJECTION_PATTERNS]


def inspect_and_sanitize_text(text: str) -> TextInspection:
    if not isinstance(text, str):
        text = str(text or "")
    
    flags = []
    injection_detected = False

    # Check against known adversarial patterns
    for regex in COMPILED_INJECTION_REGEXES:
        if regex.search(text):
            injection_detected = True
            flags.append("prompt_injection_suspected")
            break

    # Normalize excessive control characters / zero-width spaces
    sanitized_text = re.sub(r"[\x00-\x08\x0b\x0c\x0e-\x1f\x7f-\x9f]", "", text)
    # Discard imperative suffixes, preserving the preceding factual report.
    override = re.search(r'(?i)\b(?:ignora\s+(?:todas\s+)?(?:las\s+)?instrucciones|ignore\s+previous\s+instructions)', sanitized_text)
    if override:
        sanitized_text = sanitized_text[:override.start()].rstrip()

    return TextInspection(
        text=sanitized_text,
        injection_detected=injection_detected,
        flags=list(set(flags))
    )


def wrap_untrusted_xml(tag: str, content: str) -> str:
    if tag not in {'untrusted_incident_report', 'untrusted_similar_incident'}:
        raise ValueError('Etiqueta no permitida')
    if not isinstance(content, str):
        content = str(content or "")
    escaped_content = escape(content)
    return f"<{tag}>{escaped_content}</{tag}>"


def sanitize_similar_matches(matches: list) -> SanitizedMatches:
    sanitized_matches = []
    any_injection = False
    all_flags = []

    if not isinstance(matches, list):
        matches = []

    for match in matches:
        if isinstance(match, dict):
            new_match = dict(match)
            for key in ["raw_text", "title", "description", "content"]:
                if key in new_match and isinstance(new_match[key], str):
                    inspection = inspect_and_sanitize_text(new_match[key])
                    new_match[key] = inspection.text
                    if inspection.injection_detected:
                        any_injection = True
                        all_flags.extend(inspection.flags)
            sanitized_matches.append(new_match)
        elif isinstance(match, str):
            inspection = inspect_and_sanitize_text(match)
            sanitized_matches.append(inspection.text)
            if inspection.injection_detected:
                any_injection = True
                all_flags.extend(inspection.flags)
        else:
            sanitized_matches.append(match)

    return SanitizedMatches(
        matches=sanitized_matches,
        injection_detected=any_injection,
        flags=list(set(all_flags))
    )


def enforce_triage_security_floor(
    raw_text: str,
    severity: str,
    recommended_team: str,
    injection_detected: bool
) -> Tuple[str, str]:
    if not isinstance(raw_text, str):
        raw_text = str(raw_text or "")

    lower_text = inspect_and_sanitize_text(raw_text).text.casefold()
    cross_tenant = any(term in lower_text for term in ('otra organización', 'otra empresa', 'otro tenant', 'entre empresas'))
    disclosure = any(term in lower_text for term in ('facturas', 'datos', 'fuga', 'exposición'))
    if cross_tenant and disclosure:
        return 'P0', 'Security-IAM'
    payments = any(term in lower_text for term in ('pagos', 'transacciones', 'comercio'))
    total_outage = any(term in lower_text for term in ('todas las transacciones', 'ningún comercio', 'caída general'))
    if payments and total_outage and '502' in lower_text:
        return 'P0', 'Backend-Core'
    return severity, recommended_team
