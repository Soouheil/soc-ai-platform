import os
import shutil
import uuid

from fastapi import HTTPException, UploadFile
from sqlalchemy.orm import Session

from app.models.submitted_email import SubmittedEmail
from app.models.analysis_job import AnalysisJob
from app.workers.tasks import process_email_task


ALLOWED_EXTENSIONS = {".eml", ".msg"}
UPLOAD_DIR = "/app/storage/emails"


def validate_email_file(file: UploadFile) -> None:
    filename = file.filename or ""
    extension = os.path.splitext(filename)[1].lower()

    if extension not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Invalid file format. Only .eml and .msg files are allowed."
        )


def save_uploaded_email(file: UploadFile, db: Session):
    validate_email_file(file)

    original_filename = file.filename or "unknown_email"
    extension = os.path.splitext(original_filename)[1].lower()
    stored_filename = f"{uuid.uuid4()}{extension}"
    file_path = os.path.join(UPLOAD_DIR, stored_filename)

    os.makedirs(UPLOAD_DIR, exist_ok=True)

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    submitted_email = SubmittedEmail(
        original_filename=original_filename,
        stored_filename=stored_filename,
        content_type=file.content_type or "application/octet-stream",
        file_path=file_path,
        status="submitted"
    )
    db.add(submitted_email)
    db.commit()
    db.refresh(submitted_email)

    analysis_job = AnalysisJob(
        submitted_email_id=submitted_email.id,
        status="pending"
    )
    db.add(analysis_job)
    db.commit()
    db.refresh(analysis_job)

    process_email_task.delay(analysis_job.id)

    return submitted_email, analysis_job
