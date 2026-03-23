"""CLI 集成测试。"""

from click.testing import CliRunner

from cli_timer.cli import main


def test_invalid_duration_returns_error():
    runner = CliRunner()
    result = runner.invoke(main, ["invalid"])
    assert result.exit_code == 1
    assert "错误" in result.output


def test_list_presets(monkeypatch, tmp_path):
    monkeypatch.setenv("CLI_TIMER_HOME", str(tmp_path))
    runner = CliRunner()
    result = runner.invoke(main, ["--list-presets"])
    assert result.exit_code == 0
    assert "pomodoro" in result.output
