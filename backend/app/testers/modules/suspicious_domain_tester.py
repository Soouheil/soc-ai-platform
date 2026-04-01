from app.testers.base import BaseTester
from app.testers.utils import safe_json_load


SUSPICIOUS_DOMAIN_KEYWORDS = [
    "login", "verify", "secure", "update", "account", "portal",
    "signin", "auth", "wallet", "bank"
]


class SuspiciousDomainTester(BaseTester):
    name = "suspicious_domain"
    weight = 25

    def run(self, context) -> dict:
        parsed_email = context.parsed_email
        domains = safe_json_load(parsed_email.domains)
        suspicious = []

        for domain in domains:
            lowered = domain.lower()
            if any(keyword in lowered for keyword in SUSPICIOUS_DOMAIN_KEYWORDS):
                suspicious.append(domain)

        if suspicious:
            return {
                "tester": self.name,
                "score": self.weight,
                "reason": f"Suspicious domain pattern detected: {', '.join(sorted(set(suspicious)))}"
            }

        return {
            "tester": self.name,
            "score": 0,
            "reason": None
        }
