from urllib.parse import urlparse

from app.testers.base import BaseTester
from app.testers.utils import safe_json_load


def extract_email_domain(address: str) -> str:
    if not address or "@" not in address:
        return ""
    return address.split("@")[-1].strip().lower()


class SenderMismatchTester(BaseTester):
    name = "sender_domain_mismatch"
    weight = 15

    def run(self, context) -> dict:
        parsed_email = context.parsed_email
        sender_domain = extract_email_domain(parsed_email.sender or "")
        domains = safe_json_load(parsed_email.domains)

        if sender_domain and domains:
            parsed_domains = {urlparse(f"http://{d}").netloc.lower() for d in domains}
            if sender_domain not in parsed_domains:
                return {
                    "tester": self.name,
                    "score": self.weight,
                    "reason": f"Sender domain '{sender_domain}' differs from linked domain(s)"
                }

        return {
            "tester": self.name,
            "score": 0,
            "reason": None
        }
