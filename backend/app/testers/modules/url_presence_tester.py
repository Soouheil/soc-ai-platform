from app.testers.base import BaseTester
from app.testers.utils import safe_json_load


class URLPresenceTester(BaseTester):
    name = "url_presence"
    weight = 20

    def run(self, context) -> dict:
        parsed_email = context.parsed_email
        urls = safe_json_load(parsed_email.urls)

        if urls:
            return {
                "tester": self.name,
                "score": self.weight,
                "reason": f"Email contains {len(urls)} URL(s)"
            }

        return {
            "tester": self.name,
            "score": 0,
            "reason": None
        }
