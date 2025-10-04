# MODEL_CARD.md

Model family: demo ensemble for early dementia risk scoring (heads: speech-acoustic, speech-text, cognitive; fusion + calibration).

Intended use
- Screening aid only; not a diagnosis. For adults concerned about cognitive decline.

Limitations
- Demo mode uses lightweight mock features and small toy models; not clinically validated.
- Performance varies by language, device quality, and noise conditions.

Data & training (demo)
- Tiny synthetic dataset for testing pipelines only. Real training must use participant-level splits.

Calibration
- Isotonic mapping fitted in training; in demo, a fixed mapping is used.

Ethical considerations
- Avoid over-reliance on a single screening result. Encourage clinical follow-up if flagged.

Versioning
- models/registry.json tracks artifact URIs and feature schema.
