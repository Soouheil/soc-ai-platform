from app.testers.base import BaseTester
from app.testers.utils import safe_json_load_dict


class AuthHeaderTester(BaseTester):
    name = "auth_header_check"
    weight = 10

    def run(self, context) -> dict:
        parsed_email = context.parsed_email
        headers = safe_json_load_dict(parsed_email.headers)

        received_spf = (headers.get("received-spf") or "").strip()
        auth_results = (headers.get("authentication-results") or "").strip()

        if not received_spf and not auth_results:
            return {
                "tester": self.name,
                "score": self.weight,
                "reason": "No SPF or Authentication-Results evidence found in headers"
            }

        return {
            "tester": self.name,
            "score": 0,
            "reason": None
        }
