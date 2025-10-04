import hashlib
from typing import Dict, Any

# Demo feature definitions; real pipeline integrates ASR, wav2vec, openSMILE, etc.

def demo_feature_row(tasks: Dict[str, Any], audio_total_s: float) -> Dict[str, Any]:
    flu = tasks.get("fluency", {})
    nback = tasks.get("nback", {})
    stroop = tasks.get("stroop", {})
    trailsA = tasks.get("trailsA", {})
    trailsB = tasks.get("trailsB", {})

    speech_acoustic = {
        "audio_total_s": round(audio_total_s, 2),
        "pause_rate": 0.1,
    }
    speech_text = {
        "unique_items": int(flu.get("unique_items", 12)),
        "ttr": 0.55,
    }
    cognitive = {
        "nback_hit": float(nback.get("hit_rate", 0.8)),
        "nback_fa": float(nback.get("false_alarm", 0.2)),
        "stroop_interference": float(stroop.get("interference", 300.0)),
        "trails_ba_ratio": float((trailsB.get("total_ms", 80000)+1) / (trailsA.get("total_ms", 60000)+1)),
    }
    return {
        "speech_acoustic": speech_acoustic,
        "speech_text": speech_text,
        "cognitive": cognitive,
    }
