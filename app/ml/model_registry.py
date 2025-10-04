import json
from dataclasses import dataclass
from pathlib import Path
from typing import Dict, Any

REGISTRY_PATH = Path("models/registry.json")

@dataclass
class Registry:
    version: str
    speech_acoustic_uri: str
    speech_text_uri: str
    cognitive_uri: str
    fusion_uri: str
    calibration_uri: str
    feature_schema_sha: str


def load_registry() -> Dict[str, Any]:
    if REGISTRY_PATH.exists():
        return json.loads(REGISTRY_PATH.read_text())
    return {}


def save_registry(reg: Dict[str, Any]):
    REGISTRY_PATH.parent.mkdir(parents=True, exist_ok=True)
    REGISTRY_PATH.write_text(json.dumps(reg, indent=2))
