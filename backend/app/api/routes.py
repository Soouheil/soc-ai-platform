from fastapi import APIRouter, Depends, File, UploadFile, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.schemas.health import HealthResponse
from app.schemas.email import EmailSubmitResponse
from app.schemas.analysis import AnalysisJobResponse
from app.schemas.parsed_email import ParsedEmailResponse
from app.schemas.analysis_result import AnalysisResultResponse
from app.schemas.threat_enrichment import ThreatEnrichmentResponse

from app.models.analysis_job import AnalysisJob
from app.models.parsed_email import ParsedEmail
from app.models.analysis_result import AnalysisResult
from app.models.threat_enrichment import ThreatEnrichment

from app.services.email_service import save_uploaded_email

router = APIRouter()


@router.get("/health", response_model=HealthResponse)
def health_check():
    return HealthResponse(status="ok", service="backend")


@router.post("/emails/submit", response_model=EmailSubmitResponse)
def submit_email(
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):
    submitted_email, analysis_job = save_uploaded_email(file, db)

    return EmailSubmitResponse(
        message="Email submitted successfully",
        email_id=submitted_email.id,
        job_id=analysis_job.id,
        status=analysis_job.status
    )


@router.get("/analysis/{job_id}", response_model=AnalysisJobResponse)
def get_analysis_job(job_id: str, db: Session = Depends(get_db)):
    job = db.query(AnalysisJob).filter(AnalysisJob.id == job_id).first()

    if not job:
        raise HTTPException(status_code=404, detail="Analysis job not found")

    return job


@router.get("/parsed-email/{submitted_email_id}", response_model=ParsedEmailResponse)
def get_parsed_email(submitted_email_id: str, db: Session = Depends(get_db)):
    parsed = (
        db.query(ParsedEmail)
        .filter(ParsedEmail.submitted_email_id == submitted_email_id)
        .first()
    )

    if not parsed:
        raise HTTPException(status_code=404, detail="Parsed email not found")

    return parsed


@router.get("/analysis-result/{submitted_email_id}", response_model=AnalysisResultResponse)
def get_analysis_result(submitted_email_id: str, db: Session = Depends(get_db)):
    result = (
        db.query(AnalysisResult)
        .filter(AnalysisResult.submitted_email_id == submitted_email_id)
        .first()
    )

    if not result:
        raise HTTPException(status_code=404, detail="Analysis result not found")

    return result


@router.get("/threat-enrichment/{submitted_email_id}", response_model=ThreatEnrichmentResponse)
def get_threat_enrichment(submitted_email_id: str, db: Session = Depends(get_db)):
    enrichment = (
        db.query(ThreatEnrichment)
        .filter(ThreatEnrichment.submitted_email_id == submitted_email_id)
        .first()
    )

    if not enrichment:
        raise HTTPException(status_code=404, detail="Threat enrichment not found")

    return enrichment
