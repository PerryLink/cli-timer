"""测试显示样式模块。"""

import pytest

from cli_timer.core import Timer
from cli_timer.display import DisplayManager, MinimalStyle, ProgressBarStyle, SimpleStyle


class TestProgressBarStyle:
    def test_render_progress_bar(self):
        timer = Timer(100)
        timer.remaining_seconds = 50
        output = ProgressBarStyle().render(timer)
        assert "50%" in output
        assert "00:00:50" in output
        assert "00:01:40" in output


class TestSimpleStyle:
    def test_render_simple(self):
        timer = Timer(100)
        timer.remaining_seconds = 75
        output = SimpleStyle().render(timer)
        assert "00:01:15" in output
        assert "remaining" in output.lower()


class TestMinimalStyle:
    def test_render_minimal(self):
        timer = Timer(100)
        timer.remaining_seconds = 45
        output = MinimalStyle().render(timer)
        assert output == "00:45"


class TestDisplayManager:
    def test_set_style(self):
        manager = DisplayManager()
        manager.set_style("simple")
        assert isinstance(manager.current_style, SimpleStyle)
        manager.set_style("minimal")
        assert isinstance(manager.current_style, MinimalStyle)

    def test_invalid_style(self):
        manager = DisplayManager()
        with pytest.raises(ValueError):
            manager.set_style("invalid")
