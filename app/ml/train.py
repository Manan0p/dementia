import json
import numpy as np
from pathlib import Path
from sklearn.ensemble import GradientBoostingClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.isotonic import IsotonicRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import roc_auc_score, average_precision_score, brier_score_loss

from .feature_defs import demo_feature_row

# Train tiny demo models on synthetic features; saves JSON artifacts

def train_demo(output_dir: str = "models/demo"):
    rng = np.random.RandomState(42)
    X = rng.rand(200, 6)
    y = (X[:,0]*0.6 + X[:,1]*0.2 + X[:,2]*0.2 + rng.randn(200)*0.05 > 0.6).astype(int)

    Xtr, Xte, ytr, yte = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)

    # Heads
    head_speech_acoustic = GradientBoostingClassifier(random_state=42).fit(Xtr[:,:2], ytr)
    head_speech_text = GradientBoostingClassifier(random_state=42).fit(Xtr[:,2:4], ytr)
    head_cognitive = GradientBoostingClassifier(random_state=42).fit(Xtr[:,4:], ytr)

    # Fusion using LR
    pa = head_speech_acoustic.predict_proba(Xtr[:,:2])[:,1]
    pt = head_speech_text.predict_proba(Xtr[:,2:4])[:,1]
    pc = head_cognitive.predict_proba(Xtr[:,4:])[:,1]
    P = np.c_[pa, pt, pc]
    fusion = LogisticRegression(max_iter=1000).fit(P, ytr)

    # Calibration on val set
    pa_t = head_speech_acoustic.predict_proba(Xte[:,:2])[:,1]
    pt_t = head_speech_text.predict_proba(Xte[:,2:4])[:,1]
    pc_t = head_cognitive.predict_proba(Xte[:,4:])[:,1]
    P_t = np.c_[pa_t, pt_t, pc_t]
    fused_t = fusion.predict_proba(P_t)[:,1]
    calib = IsotonicRegression(out_of_bounds='clip').fit(fused_t, yte)

    # Save light JSON artifacts (tree-based models converted to stumps approximation)
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)

    # Save fusion LR
    fusion_art = {"coef": fusion.coef_.ravel().tolist(), "intercept": float(fusion.intercept_[0])}
    (out/"fusion.json").write_text(json.dumps(fusion_art))

    # Save calibration as piecewise samples
    xs = np.linspace(0,1,21)
    ys = calib.predict(xs)
    calib_art = {"xs": xs.tolist(), "ys": ys.tolist()}
    (out/"calibration.json").write_text(json.dumps(calib_art))

    # Registry
    registry = {
        "version": "demo-v1",
        "speech_acoustic_uri": "demo/head_acoustic.json",  # placeholder
        "speech_text_uri": "demo/head_text.json",          # placeholder
        "cognitive_uri": "demo/head_cognitive.json",       # placeholder
        "fusion_uri": "demo/fusion.json",
        "calibration_uri": "demo/calibration.json",
        "feature_schema_sha": "demo-schema-sha",
    }
    Path("models").mkdir(exist_ok=True)
    Path("models/registry.json").write_text(json.dumps(registry, indent=2))

    # Heads placeholders
    (out/"head_acoustic.json").write_text(json.dumps({"note":"demo placeholder"}))
    (out/"head_text.json").write_text(json.dumps({"note":"demo placeholder"}))
    (out/"head_cognitive.json").write_text(json.dumps({"note":"demo placeholder"}))

    # Metrics
    auroc = roc_auc_score(yte, fused_t)
    auprc = average_precision_score(yte, fused_t)
    brier = brier_score_loss(yte, fused_t)
    (out/"metrics.json").write_text(json.dumps({"auroc":auroc,"auprc":auprc,"brier":brier}, indent=2))

if __name__ == "__main__":
    train_demo()
