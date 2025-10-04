from sqlalchemy.orm import Session
from uuid import UUID
from app.backend.config import settings
from app.backend import models

# Simple, deterministic demo scoring and SHAP-like drivers

def _band(prob: float) -> str:
    if prob < 0.30:
        return "Green"
    if prob < 0.60:
        return "Amber"
    return "Red"


def score_session_demo(db: Session, session_id: UUID):
    # Aggregate quick heuristics from tasks/assets to simulate head probabilities
    # Speech-acoustic: use average duration_s of audio assets as a proxy
    assets = db.query(models.Asset).filter(models.Asset.session_id == session_id).all()
    total_dur = sum([a.duration_s or 0.0 for a in assets]) or 1.0
    speech_acoustic_prob = min(0.9, 0.1 + (total_dur / 600.0))  # up to 10 min -> ~0.2

    # Speech-text: count words from fluency task in meta if present (simulated)
    tasks = db.query(models.Task).filter(models.Task.session_id == session_id).all()
    fluency = next((t for t in tasks if t.type == "fluency"), None)
    unique_items = 12
    if fluency and fluency.meta:
        unique_items = int(fluency.meta.get("unique_items", 12))
    speech_text_prob = max(0.05, 0.5 - (unique_items - 12) * 0.02)

    # Cognitive: use simple accuracy from nback if present
    nback = next((t for t in tasks if t.type == "nback"), None)
    hit_rate = 0.8
    false_alarm = 0.2
    if nback and nback.meta:
        hit_rate = float(nback.meta.get("hit_rate", 0.8))
        false_alarm = float(nback.meta.get("false_alarm", 0.2))
    cognitive_prob = max(0.05, 0.7 - 0.5 * hit_rate + 0.3 * false_alarm)

    # Fusion: simple weighted average
    fused = 0.4 * speech_acoustic_prob + 0.3 * speech_text_prob + 0.3 * cognitive_prob

    # Calibration: piecewise isotonic-like mapping
    if fused < 0.2:
        calibrated = fused * 0.8
    elif fused < 0.5:
        calibrated = 0.16 + (fused - 0.2) * 0.9
    else:
        calibrated = 0.43 + (fused - 0.5) * 0.7
    calibrated = max(0.0, min(1.0, calibrated))

    risk_int = int(round(100 * calibrated))
    band = _band(calibrated)

    top_drivers = [
        "speech duration", "fluency unique items", "n-back hit/false alarm"
    ]

    # Persist score row for history
    score = models.Score(
        session_id=session_id,
        head_speech_acoustic_prob=speech_acoustic_prob,
        head_speech_text_prob=speech_text_prob,
        head_cognitive_prob=cognitive_prob,
        fused_prob=fused,
        calibrated_prob=calibrated,
        risk_int=risk_int,
        band=band,
        shap_top=top_drivers,
    )
    db.add(score)
    db.commit()

    return {
        "risk": risk_int,
        "band": band,
        "calibrated_prob": calibrated,
        "top_drivers": top_drivers,
        "version": settings.MODEL_VERSION,
    }
