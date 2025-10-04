from app.ml.feature_defs import demo_feature_row

def test_demo_feature_row():
    tasks = {
        "fluency": {"unique_items": 15},
        "nback": {"hit_rate": 0.7, "false_alarm": 0.1},
        "stroop": {"interference": 250.0},
        "trailsA": {"total_ms": 50000},
        "trailsB": {"total_ms": 70000},
    }
    f = demo_feature_row(tasks, audio_total_s=90.0)
    assert f["speech_acoustic"]["audio_total_s"] == 90.0
    assert f["speech_text"]["unique_items"] == 15
    assert 0.0 <= f["cognitive"]["trails_ba_ratio"] <= 10.0
