"""测试存储模块。"""

from cli_timer.storage import Config, History


def test_config_loads_defaults(monkeypatch, tmp_path):
    monkeypatch.setenv("CLI_TIMER_HOME", str(tmp_path))
    config = Config()
    assert config.get("default_duration") == 1800
    assert config.get("default_style") == "progress"


def test_add_preset(monkeypatch, tmp_path):
    monkeypatch.setenv("CLI_TIMER_HOME", str(tmp_path))
    config = Config()
    config.add_preset("work", 2700)
    reloaded = Config()
    assert reloaded.get("presets")["work"] == 2700


def test_history_records_and_stats(monkeypatch, tmp_path):
    monkeypatch.setenv("CLI_TIMER_HOME", str(tmp_path))
    history = History()
    history.add_record(duration=60, elapsed=60, completed=True)
    history.add_record(duration=120, elapsed=30, completed=False)
    records = history.get_records()
    assert len(records) == 2
    stats = history.get_all_stats()
    assert stats["total_sessions"] == 2
    assert stats["completed_sessions"] == 1
    assert stats["total_time"] == 90
