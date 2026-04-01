from app.testers.base import BaseTester
from app.testers.utils import safe_json_load


class SuspiciousTLDTester(BaseTester):
    name = "suspicious_tld"
    weight = 20

    def run(self, context) -> dict:
        suspicious_tlds = safe_json_load(context.threat_enrichment.suspicious_tlds)

        if suspicious_tlds:
            return {
                "tester": self.name,
                "score": self.weight,
                "reason": f"Suspicious TLD detected in domain(s): {', '.join(suspicious_tlds)}"
            }

        return {
            "tester": self.name,
            "score": 0,
            "reason": None
        }
