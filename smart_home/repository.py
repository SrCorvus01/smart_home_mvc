import json
from pathlib import Path
from typing import List, Dict, Optional
from . import models

DB_PATH = Path(__file__).parent.parent / "data" / "db.json"

class SimpleJsonRepository:
    def __init__(self, path: Path = DB_PATH):
        self.path = path
        self._raw = self._load()

    def _load(self) -> Dict:
        if not self.path.exists():
            return {"devices": [], "batteries": []}
        with open(self.path, "r", encoding="utf-8") as f:
            return json.load(f)

    # Devices
    def get_all_devices(self) -> List[models.Device]:
        out = []
        for d in self._raw.get("devices", []):
            t = d.get("type")
            if t == "light":
                out.append(models.Light(**d))
            elif t == "thermostat":
                out.append(models.Thermostat(**d))
            elif t == "waste":
                out.append(models.WasteBin(**d))
            else:
                out.append(models.Device(**d))
        return out

    def find_device(self, device_id: str) -> Optional[models.Device]:
        for d in self.get_all_devices():
            if d._id == device_id:
                return d
        return None

    # Batteries
    def get_all_batteries(self) -> List[models.Battery]:
        out = []
        for b in self._raw.get("batteries", []):
            out.append(models.Battery(**b))
        return out

    def find_battery(self, bat_id: str) -> Optional[models.Battery]:
        for b in self.get_all_batteries():
            if b._id == bat_id:
                return b
        return None

    # NOTE: This is read-only simulation. If needed, we could implement save() that writes back to JSON.
