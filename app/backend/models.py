from datetime import datetime
from sqlalchemy import Column, String, DateTime, Integer, Float, Boolean, ForeignKey, JSON, CheckConstraint, Text
from sqlalchemy.dialects.postgresql import UUID
import uuid

from app.backend.db import Base

class User(Base):
    __tablename__ = "users"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    created_at = Column(DateTime, default=datetime.utcnow)
    age = Column(Integer)
    sex = Column(String)
    education_years = Column(Integer)
    primary_language = Column(String)
    consented = Column(Boolean, default=False)

class Session(Base):
    __tablename__ = "sessions"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    user_id = Column(UUID(as_uuid=True), ForeignKey("users.id"), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
    language = Column(String)
    device = Column(String)
    snr_db = Column(Float)
    status = Column(String)
    version = Column(String)

class Task(Base):
    __tablename__ = "tasks"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID(as_uuid=True), ForeignKey("sessions.id"), nullable=False)
    type = Column(String)
    started_at = Column(DateTime)
    ended_at = Column(DateTime)
    duration_ms = Column(Integer)
    meta = Column(JSON)

class Asset(Base):
    __tablename__ = "assets"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID(as_uuid=True), ForeignKey("sessions.id"), nullable=False)
    task_id = Column(UUID(as_uuid=True), ForeignKey("tasks.id"), nullable=True)
    kind = Column(String)
    uri = Column(Text)
    sha256 = Column(String)
    duration_s = Column(Float)

class Features(Base):
    __tablename__ = "features"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID(as_uuid=True), ForeignKey("sessions.id"), nullable=False)
    speech_acoustic = Column(JSON)
    speech_text = Column(JSON)
    cognitive = Column(JSON)
    demographics = Column(JSON)

class Score(Base):
    __tablename__ = "scores"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    session_id = Column(UUID(as_uuid=True), ForeignKey("sessions.id"), nullable=False)
    head_speech_acoustic_prob = Column(Float)
    head_speech_text_prob = Column(Float)
    head_cognitive_prob = Column(Float)
    fused_prob = Column(Float)
    calibrated_prob = Column(Float)
    risk_int = Column(Integer)
    band = Column(String)
    shap_top = Column(JSON)

class ModelVersion(Base):
    __tablename__ = "model_versions"
    id = Column(UUID(as_uuid=True), primary_key=True, default=uuid.uuid4)
    created_at = Column(DateTime, default=datetime.utcnow)
    speech_acoustic_uri = Column(Text)
    speech_text_uri = Column(Text)
    cognitive_uri = Column(Text)
    fusion_uri = Column(Text)
    calibration_uri = Column(Text)
    feature_schema_sha = Column(String)
