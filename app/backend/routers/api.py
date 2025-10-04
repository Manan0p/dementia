from fastapi import APIRouter, Depends, UploadFile, File, Form
from fastapi.responses import StreamingResponse
from sqlalchemy.orm import Session
from uuid import UUID
from io import BytesIO
import hashlib
import json
import boto3

from app.backend.config import settings
from app.backend.db import SessionLocal, Base, engine
from app.backend import models
from app.backend.schemas import ConsentIn, ConsentOut, SessionStartIn, SessionStartOut, TaskCompleteIn, ScoreIn, ScoreOut
from app.backend.services.scoring import score_session_demo
from app.backend.services.pdf import render_pdf_report

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Ensure tables exist (alembic also handles migrations)
Base.metadata.create_all(bind=engine)

s3 = boto3.client(
    "s3",
    endpoint_url=settings.S3_ENDPOINT,
    aws_access_key_id=settings.S3_ACCESS_KEY,
    aws_secret_access_key=settings.S3_SECRET_KEY,
)

@router.post("/consent", response_model=ConsentOut)
def post_consent(payload: ConsentIn, db: Session = Depends(get_db)):
    if payload.user_id:
        user = db.get(models.User, payload.user_id)
    else:
        user = models.User()
    user.age = payload.age
    user.sex = payload.sex
    user.education_years = payload.education_years
    user.primary_language = payload.primary_language
    user.consented = payload.consent
    db.add(user)
    db.commit()
    db.refresh(user)
    return {"user_id": user.id}

@router.post("/session/start", response_model=SessionStartOut)
def start_session(payload: SessionStartIn, db: Session = Depends(get_db)):
    session = models.Session(user_id=payload.user_id, language=payload.language, device=payload.device, status="started", version=settings.MODEL_VERSION)
    db.add(session)
    db.commit()
    db.refresh(session)
    tasks_order = ["picture","fluency","recall","stroop","trailsA","trailsB","nback"]
    return {"session_id": session.id, "tasks_order": tasks_order}

@router.post("/audio/upload")
def upload_audio(session_id: UUID = Form(...), task_type: str = Form(...), duration_s: float = Form(...), file: UploadFile = File(...), db: Session = Depends(get_db)):
    data = file.file.read()
    sha256 = hashlib.sha256(data).hexdigest()
    key = f"audio/{session_id}/{task_type}/{sha256}.wav"
    s3.put_object(Bucket=settings.S3_BUCKET, Key=key, Body=data, ContentType="audio/wav")
    asset = models.Asset(session_id=session_id, task_id=None, kind="audio", uri=key, sha256=sha256, duration_s=duration_s)
    db.add(asset)
    db.commit()
    db.refresh(asset)
    return {"asset_id": str(asset.id), "uri": key}

@router.post("/task/complete")
def task_complete(payload: TaskCompleteIn, db: Session = Depends(get_db)):
    task = models.Task(session_id=payload.session_id, type=payload.task_type, meta=payload.metrics_json)
    db.add(task)
    db.commit()
    return {"ok": True}

@router.post("/score", response_model=ScoreOut)
def score(payload: ScoreIn, db: Session = Depends(get_db)):
    # In demo mode, compute synthetic features and a plausible score
    result = score_session_demo(db, payload.session_id)
    return result

@router.get("/session/{session_id}/report.pdf")
def get_report_pdf(session_id: UUID, db: Session = Depends(get_db)):
    pdf_bytes = render_pdf_report(db, session_id)
    return StreamingResponse(BytesIO(pdf_bytes), media_type="application/pdf")
