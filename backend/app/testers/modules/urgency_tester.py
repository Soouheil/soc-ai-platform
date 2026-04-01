from app.testers.base import BaseTester


URGENT_WORDS = [
    "urgent", "immediately", "verify now", "action required", "suspend",
    "limited time", "account verification", "password reset",
    "urgente", "imediatamente", "verifique", "ação necessária",
    "conta", "senha", "acesso"
]


class UrgencyTester(BaseTester):
    name = "urgency"
    weight = 20

    def run(self, context) -> dict:
        parsed_email = context.parsed_email
        content = f"{parsed_email.subject or ''} {parsed_email.body_text or ''}".lower()
        matches = [word for word in URGENT_WORDS if word in content]

        if matches:
            return {
                "tester": self.name,
                "score": self.weight,
                "reason": f"Urgency-related wording detected: {', '.join(sorted(set(matches)))}"
            }

        return {
            "tester": self.name,
            "score": 0,
            "reason": None
        }
