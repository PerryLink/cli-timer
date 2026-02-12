"""配置、历史与统计存储。"""

import json
import os
from datetime import datetime
from pathlib import Path


DEFAULT_CONFIG = {
    "default_duration": 1800,
    "default_style": "progress",
    "alert_repeat": 3,
    "enable_flash": True,
    "presets": {
        "default": 1800,
        "pomodoro": 1500,
        "short_break": 300,
        "long_break": 900,
    },
}


def get_data_dir() -> Path:
    override = os.environ.get("CLI_TIMER_HOME")
    if override:
        path = Path(override)
    else:
        path = Path.home() / ".cli-timer"
    path.mkdir(parents=True, exist_ok=True)
    return path


def _read_json(path: Path, fallback):
    if not path.exists():
        return fallback
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return fallback


def _write_json(path: Path, data) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")


class Config:
    def __init__(self):
        self.path = get_data_dir() / "config.json"
        self.data = self.load()

    def load(self) -> dict:
        data = _read_json(self.path, DEFAULT_CONFIG.copy())
        merged = DEFAULT_CONFIG.copy()
        merged.update({k: v for k, v in data.items() if k != "presets"})
        merged["presets"] = DEFAULT_CONFIG["presets"].copy()
        merged["presets"].update(data.get("presets", {}))
        return merged

    def save(self, config: dict | None = None) -> None:
        if config is not None:
            self.data = config
        _write_json(self.path, self.data)

    def get(self, key: str, default=None):
        return self.data.get(key, default)

    def set(self, key: str, value) -> None:
        self.data[key] = value
        self.save()

    def add_preset(self, name: str, seconds: int) -> None:
        self.data.setdefault("presets", {})[name] = seconds
        self.save()


class History:
    def __init__(self):
        self.path = get_data_dir() / "history.json"

    def _load(self) -> list[dict]:
        return _read_json(self.path, [])

    def _save(self, records: list[dict]) -> None:
        _write_json(self.path, records)

    def add_record(self, duration: int, elapsed: int, completed: bool) -> None:
        records = self._load()
        records.append(
            {
                "timestamp": datetime.now().isoformat(),
                "duration": duration,
                "elapsed": elapsed,
                "completed": completed,
            }
        )
        self._save(records)

    def get_records(self, limit: int = 10) -> list[dict]:
        return list(reversed(self._load()))[:limit]

    def get_today_stats(self) -> dict:
        today = datetime.now().date().isoformat()
        records = [r for r in self._load() if r["timestamp"][:10] == today]
        return _build_stats(records)

    def get_all_stats(self) -> dict:
        return _build_stats(self._load())


def _build_stats(records: list[dict]) -> dict:
    total_sessions = len(records)
    completed_sessions = sum(1 for r in records if r.get("completed"))
    total_time = sum(int(r.get("elapsed", 0)) for r in records)
    duration_counts: dict[int, int] = {}
    for record in records:
        duration = int(record.get("duration", 0))
        duration_counts[duration] = duration_counts.get(duration, 0) + 1
    most_used_duration = 0
    if duration_counts:
        most_used_duration = max(duration_counts, key=duration_counts.get)
    completion_rate = completed_sessions / total_sessions if total_sessions else 0.0
    return {
        "total_sessions": total_sessions,
        "completed_sessions": completed_sessions,
        "total_time": total_time,
        "completion_rate": completion_rate,
        "most_used_duration": most_used_duration,
    }
