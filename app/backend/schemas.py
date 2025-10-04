from pydantic import BaseModel, Field
from typing import Optional, List
from uuid import UUID

class ConsentIn(BaseModel):
    user_id: Optional[UUID] = None
    age: int
    sex: str
    education_years: int
    primary_language: str
    consent: bool

class ConsentOut(BaseModel):
    user_id: UUID

class SessionStartIn(BaseModel):
    user_id: UUID
    language: str
    device: str

class SessionStartOut(BaseModel):
    session_id: UUID
    tasks_order: List[str]

class TaskCompleteIn(BaseModel):
    session_id: UUID
    task_type: str
    metrics_json: dict

class ScoreIn(BaseModel):
    session_id: UUID

class ScoreOut(BaseModel):
    risk: int
    band: str
    calibrated_prob: float
    top_drivers: List[str]
    baseline_delta: Optional[float] = None
    version: str