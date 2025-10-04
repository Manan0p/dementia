import os
import json
import boto3
from uuid import uuid4
from app.backend.db import SessionLocal
from app.backend import models
from app.backend.config import settings

"""
Seeds a demo user/session with tasks and uploads 2 short WAVs (if present) to MinIO.
Run inside the api container:
  docker-compose run --rm api bash -lc "python -m scripts.seed_data"
"""

def main():
    db = SessionLocal()

    # Create user
    user = models.User(age=70, sex="F", education_years=12, primary_language="en", consented=True)
    db.add(user)
    db.commit()
    db.refresh(user)

    # Create session
    session = models.Session(user_id=user.id, language="en", device="web", status="started", version=settings.MODEL_VERSION)
    db.add(session)
    db.commit()
    db.refresh(session)

    # Create fluency task meta
    flu = models.Task(session_id=session.id, type="fluency", meta={"unique_items": 14})
    db.add(flu)
    db.commit()

    # Upload audio samples if present
    s3 = boto3.client(
        "s3",
        endpoint_url=settings.S3_ENDPOINT,
        aws_access_key_id=settings.S3_ACCESS_KEY,
        aws_secret_access_key=settings.S3_SECRET_KEY,
    )
    audio_dir = "./scripts/mock_audio"
    if os.path.isdir(audio_dir):
        for fname in os.listdir(audio_dir):
            if fname.endswith(".wav"):
                p = os.path.join(audio_dir, fname)
                with open(p, "rb") as f:
                    data = f.read()
                key = f"audio/{session.id}/picture/{fname}"
                s3.put_object(Bucket=settings.S3_BUCKET, Key=key, Body=data, ContentType="audio/wav")
                asset = models.Asset(session_id=session.id, kind="audio", uri=key, sha256=fname, duration_s=1.5)
                db.add(asset)
        db.commit()

    print("Seeded user:", user.id)
    print("Session:", session.id)

if __name__ == "__main__":
    main()
