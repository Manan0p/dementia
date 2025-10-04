from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
from reportlab.lib.units import cm
from io import BytesIO
from sqlalchemy.orm import Session
from uuid import UUID
from app.backend import models
from app.backend.config import settings
from datetime import datetime

def render_pdf_report(db: Session, session_id: UUID) -> bytes:
    buf = BytesIO()
    c = canvas.Canvas(buf, pagesize=A4)
    width, height = A4

    # Header
    c.setFont("Helvetica-Bold", 16)
    c.drawString(2*cm, height - 2*cm, "Dementia Screening Report")

    # Fetch last score
    score = (
        db.query(models.Score)
        .filter(models.Score.session_id == session_id)
        .order_by(models.Score.id.desc())
        .first()
    )

    y = height - 3.5*cm
    c.setFont("Helvetica", 12)
    c.drawString(2*cm, y, f"Session: {session_id}")
    y -= 0.7*cm
    c.drawString(2*cm, y, f"Date: {datetime.utcnow().strftime('%Y-%m-%d %H:%M UTC')}")
    y -= 0.7*cm
    if score:
        c.drawString(2*cm, y, f"Risk: {score.risk_int} ({score.band})")
        y -= 0.7*cm
        c.drawString(2*cm, y, f"Calibrated Prob: {round(score.calibrated_prob,3)}")
        y -= 0.7*cm
        c.drawString(2*cm, y, "Top drivers:")
        y -= 0.6*cm
        for d in score.shap_top or []:
            c.drawString(2.5*cm, y, f"- {d}")
            y -= 0.6*cm
    else:
        c.drawString(2*cm, y, "No score available.")
        y -= 0.7*cm

    y -= 0.5*cm
    c.setFont("Helvetica-Oblique", 10)
    c.drawString(2*cm, y, "Screening aid only; talk to a clinician if flagged.")
    y -= 0.6*cm
    c.drawString(2*cm, y, f"Model version: {settings.MODEL_VERSION}")

    c.showPage()
    c.save()
    pdf = buf.getvalue()
    buf.close()
    return pdf
