
import json
from datetime import datetime, timezone

import whois


SUSPICIOUS_TLDS = {
    ".xyz", ".top", ".click", ".shop", ".gq", ".ml", ".cf", ".tk", ".ru"
}

RISKY_URL_KEYWORDS = [
    "login", "verify", "secure", "update", "signin", "account",
    "password", "wallet", "bank", "credential", "auth"
]


def normalize_creation_date(creation_date):
    if isinstance(creation_date, list) and creation_date:
        creation_date = creation_date[0]
    return creation_date


def get_domain_age_days(creation_date):
    if not creation_date:
        return None

    if creation_date.tzinfo is None:
        creation_date = creation_date.replace(tzinfo=timezone.utc)

    now = datetime.now(timezone.utc)
    return (now - creation_date).days


def enrich_domains(domains: list[str]) -> dict:
    whois_results = {}

    for domain in domains:
        try:
            info = whois.whois(domain)
            creation_date = normalize_creation_date(info.creation_date)
            age_days = get_domain_age_days(creation_date)

            whois_results[domain] = {
                "registrar": str(info.registrar) if info.registrar else None,
                "creation_date": creation_date.isoformat() if creation_date else None,
                "expiration_date": str(info.expiration_date) if info.expiration_date else None,
                "age_days": age_days,
            }
        except Exception as e:
            whois_results[domain] = {
                "error": str(e)
            }

    return whois_results


def detect_suspicious_tlds(domains: list[str]) -> list[str]:
    flagged = []
    for domain in domains:
        for tld in SUSPICIOUS_TLDS:
            if domain.lower().endswith(tld):
                flagged.append(domain)
                break
    return sorted(set(flagged))


def detect_risky_urls(urls: list[str]) -> list[str]:
    flagged = []

    for url in urls:
        lowered = url.lower()
        if any(keyword in lowered for keyword in RISKY_URL_KEYWORDS):
            flagged.append(url)

    return sorted(set(flagged))


def build_threat_enrichment(parsed_email) -> dict:
    domains = json.loads(parsed_email.domains or "[]")
    urls = json.loads(parsed_email.urls or "[]")

    whois_data = enrich_domains(domains)
    suspicious_tlds = detect_suspicious_tlds(domains)
    risky_urls = detect_risky_urls(urls)

    return {
        "domains": domains,
        "whois_data": whois_data,
        "suspicious_tlds": suspicious_tlds,
        "risky_urls": risky_urls,
    }
