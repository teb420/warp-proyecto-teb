from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path
from typing import Any


def utc_now_iso() -> str:
    return datetime.now(timezone.utc).isoformat()


class FeatureStore:
    def __init__(self, db_path: str | Path = "data/features.json") -> None:
        self.db_path = Path(db_path)

    def initialize(self) -> None:
        if not self.db_path.parent.exists():
            self.db_path.parent.mkdir(parents=True, exist_ok=True)
        if not self.db_path.exists():
            self._write_data({"next_id": 1, "features": []})

    def add_feature(self, title: str, description: str = "") -> dict[str, Any]:
        data = self._read_data()
        feature = {
            "id": data["next_id"],
            "title": title.strip(),
            "description": description.strip(),
            "done": False,
            "created_at": utc_now_iso(),
            "completed_at": None,
        }
        data["features"].append(feature)
        data["next_id"] += 1
        self._write_data(data)
        return feature

    def list_features(self, include_done: bool = False) -> list[dict[str, Any]]:
        data = self._read_data()
        if include_done:
            return data["features"]
        return [item for item in data["features"] if not item["done"]]

    def mark_done(self, feature_id: int) -> dict[str, Any] | None:
        data = self._read_data()
        for item in data["features"]:
            if item["id"] == feature_id:
                item["done"] = True
                item["completed_at"] = utc_now_iso()
                self._write_data(data)
                return item
        return None

    def remove_feature(self, feature_id: int) -> dict[str, Any] | None:
        data = self._read_data()
        for index, item in enumerate(data["features"]):
            if item["id"] == feature_id:
                removed = data["features"].pop(index)
                self._write_data(data)
                return removed
        return None

    def _read_data(self) -> dict[str, Any]:
        self.initialize()
        with self.db_path.open("r", encoding="utf-8") as f:
            return json.load(f)

    def _write_data(self, payload: dict[str, Any]) -> None:
        with self.db_path.open("w", encoding="utf-8") as f:
            json.dump(payload, f, ensure_ascii=False, indent=2)
