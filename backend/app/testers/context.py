class TesterContext:
    def __init__(self, parsed_email, threat_enrichment=None):
        self.parsed_email = parsed_email
        self.threat_enrichment = threat_enrichment
