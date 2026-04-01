from app.testers.base import BaseTester
from app.testers.utils import safe_json_load


class RiskyURLTester(BaseTester):
    name = "risky_url"
    weight = 20

    def run(self, context) -> dict:
        risky_urls = safe_json_load(context.threat_enrichment.risky_urls)

        if risky_urls:
            return {
                "tester": self.name,
                "score": self.weight,
                "reason": f"Risky phishing-style URL(s) detected: {', '.join(risky_urls)}"
            }

        return {
            "tester": self.name,
            "score": 0,
            "reason": None
        }
