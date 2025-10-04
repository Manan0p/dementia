from app.backend.services.scoring import _band

def test_band_thresholds():
    assert _band(0.0) == "Green"
    assert _band(0.29) == "Green"
    assert _band(0.3) == "Amber"
    assert _band(0.59) == "Amber"
    assert _band(0.6) == "Red"
