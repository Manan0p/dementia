# PRIVACY.md

Consent & privacy
- Consent is required before starting a session.
- Pseudonymous user IDs stored; minimal PII collected (age, sex, education, primary_language).
- Optionally “process but do not store audio”; when enabled, audio is deleted after feature extraction.

Data storage
- Postgres: users, sessions, tasks, features, scores, model versions.
- S3-compatible object storage (MinIO) for audio and PDF reports.
- Encryption at rest and in transit (TLS assumed via reverse proxy in production).

Usage note
- Screening aid only; consult a clinician if flagged Amber/Red.
