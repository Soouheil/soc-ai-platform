from app.testers.context import TesterContext
from app.testers.modules.url_presence_tester import URLPresenceTester
from app.testers.modules.urgency_tester import UrgencyTester
from app.testers.modules.suspicious_domain_tester import SuspiciousDomainTester
from app.testers.modules.sender_mismatch_tester import SenderMismatchTester
from app.testers.modules.auth_header_tester import AuthHeaderTester
from app.testers.modules.suspicious_tld_tester import SuspiciousTLDTester
from app.testers.modules.young_domain_tester import YoungDomainTester
from app.testers.modules.risky_url_tester import RiskyURLTester


def run_all_testers(parsed_email, threat_enrichment=None) -> dict:
    context = TesterContext(parsed_email=parsed_email, threat_enrichment=threat_enrichment)

    testers = [
        URLPresenceTester(),
        UrgencyTester(),
        SuspiciousDomainTester(),
        SenderMismatchTester(),
        AuthHeaderTester(),
        SuspiciousTLDTester(),
        YoungDomainTester(),
        RiskyURLTester(),
    ]

    total_score = 0
    reasons = []
    tester_results = []

    for tester in testers:
        result = tester.run(context)
        tester_results.append(result)
        total_score += result["score"]

        if result["reason"]:
            reasons.append(result["reason"])

    if total_score >= 70:
        severity = "high"
        verdict = "suspicious"
    elif total_score >= 35:
        severity = "medium"
        verdict = "suspicious"
    else:
        severity = "low"
        verdict = "benign"

    return {
        "risk_score": str(total_score),
        "severity": severity,
        "verdict": verdict,
        "reasons": reasons,
        "tester_results": tester_results,
    }
