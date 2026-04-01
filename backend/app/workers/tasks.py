import json

from app.core.database import SessionLocal
from app.models.analysis_job import AnalysisJob
from app.models.submitted_email import SubmittedEmail
from app.models.parsed_email import ParsedEmail
from app.models.analysis_result import AnalysisResult
from app.models.threat_enrichment import ThreatEnrichment
from app.parsers.email_parser import parse_email_file
from app.services.threat_intel_service import build_threat_enrichment
from app.testers.orchestrator import run_all_testers
from app.workers.celery_app import celery_app


@celery_app.task(name="app.workers.tasks.process_email_task")
def process_email_task(job_id: str):
    db = SessionLocal()

    try:
        job = db.query(AnalysisJob).filter(AnalysisJob.id == job_id).first()
        if not job:
            return {"error": "Job not found"}

        job.status = "running"
        db.commit()

        submitted_email = (
            db.query(SubmittedEmail)
            .filter(SubmittedEmail.id == job.submitted_email_id)
            .first()
        )

        if not submitted_email:
            job.status = "failed"
            db.commit()
            return {"error": "Submitted email not found"}

        parsed = parse_email_file(submitted_email.file_path)

        existing_parsed = (
            db.query(ParsedEmail)
            .filter(ParsedEmail.submitted_email_id == submitted_email.id)
            .first()
        )
        if existing_parsed:
            db.delete(existing_parsed)
            db.commit()

        parsed_email = ParsedEmail(
            submitted_email_id=submitted_email.id,
            subject=parsed.get("subject"),
            sender=parsed.get("sender"),
            recipient=parsed.get("recipient"),
            body_text=parsed.get("body_text"),
            body_html=parsed.get("body_html"),
            urls=json.dumps(parsed.get("urls", [])),
            domains=json.dumps(parsed.get("domains", [])),
            ip_addresses=json.dumps(parsed.get("ip_addresses", [])),
            headers=json.dumps(parsed.get("headers", {})),
            attachments=json.dumps(parsed.get("attachments", [])),
            detected_language=parsed.get("detected_language"),
        )

        db.add(parsed_email)
        db.commit()
        db.refresh(parsed_email)

        enrichment_data = build_threat_enrichment(parsed_email)

        existing_enrichment = (
            db.query(ThreatEnrichment)
            .filter(ThreatEnrichment.submitted_email_id == submitted_email.id)
            .first()
        )
        if existing_enrichment:
            db.delete(existing_enrichment)
            db.commit()

        threat_enrichment = ThreatEnrichment(
            submitted_email_id=submitted_email.id,
            domains=json.dumps(enrichment_data.get("domains", [])),
            whois_data=json.dumps(enrichment_data.get("whois_data", {})),
            suspicious_tlds=json.dumps(enrichment_data.get("suspicious_tlds", [])),
            risky_urls=json.dumps(enrichment_data.get("risky_urls", [])),
        )

        db.add(threat_enrichment)
        db.commit()
        db.refresh(threat_enrichment)

        test_result = run_all_testers(parsed_email, threat_enrichment)

        existing_result = (
            db.query(AnalysisResult)
            .filter(AnalysisResult.analysis_job_id == job.id)
            .first()
        )
        if existing_result:
            db.delete(existing_result)
            db.commit()

        analysis_result = AnalysisResult(
            analysis_job_id=job.id,
            submitted_email_id=submitted_email.id,
            risk_score=test_result["risk_score"],
            severity=test_result["severity"],
            verdict=test_result["verdict"],
            reasons=json.dumps(test_result["reasons"]),
        )

        db.add(analysis_result)

        job.status = "completed"
        submitted_email.status = "analyzed"
        db.commit()

        return {"message": "Email processed successfully", "job_id": job_id}

    except Exception as e:
        job = db.query(AnalysisJob).filter(AnalysisJob.id == job_id).first()
        if job:
            job.status = "failed"
            db.commit()
        return {"error": str(e)}

    finally:
        db.close()
