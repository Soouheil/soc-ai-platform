from app.testers.base import BaseTester
from app.testers.utils import safe_json_load_dict


class YoungDomainTester(BaseTester):
    name = "young_domain"
    weight = 25

    def run(self, context) -> dict:
        whois_data = safe_json_load_dict(context.threat_enrichment.whois_data)
        flagged = []

        for domain, data in whois_data.items():
            age_days = data.get("age_days")
            if age_days is not None and age_days < 90:
                flagged.append(f"{domain} ({age_days} days old)")

        if flagged:
            return {
                "tester": self.name,
                "score": self.weight,
                "reason": f"Recently registered domain(s) detected: {', '.join(flagged)}"
            }

        return {
            "tester": self.name,
            "score": 0,
            "reason": None
        }
