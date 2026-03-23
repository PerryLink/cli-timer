"""测试 core.py 模块的倒计时逻辑。"""

import time

from freezegun import freeze_time

from cli_timer.core import Timer, TimerState


class TestTimer:
    def test_timer_initialization(self):
        timer = Timer(60)
        assert timer.total_seconds == 60
        assert timer.remaining_seconds == 60
        assert timer.state == TimerState.STOPPED

    def test_timer_start(self):
        timer = Timer(60)
        timer.start()
        assert timer.state == TimerState.RUNNING
        assert timer.start_time is not None

    def test_timer_tick(self):
        with freeze_time() as frozen_time:
            timer = Timer(5)
            timer.start()
            frozen_time.tick(1)
            should_continue = timer.tick()
            assert should_continue is True
            assert timer.remaining_seconds == 4

    def test_timer_completion(self):
        timer = Timer(1)
        timer.start()
        time.sleep(1.1)
        should_continue = timer.tick()
        assert should_continue is False
        assert timer.remaining_seconds == 0
        assert timer.state == TimerState.STOPPED

    def test_timer_pause_resume(self):
        timer = Timer(60)
        timer.start()
        timer.pause()
        assert timer.state == TimerState.PAUSED
        timer.resume()
        assert timer.state == TimerState.RUNNING

    def test_timer_reset(self):
        timer = Timer(60)
        timer.start()
        timer.remaining_seconds = 30
        timer.reset()
        assert timer.remaining_seconds == 60
        assert timer.state == TimerState.STOPPED

    def test_timer_adjust(self):
        timer = Timer(60)
        timer.adjust(30)
        assert timer.remaining_seconds == 90
        timer.adjust(-30)
        assert timer.remaining_seconds == 60

    def test_timer_adjust_negative_clamp(self):
        timer = Timer(60)
        timer.adjust(-100)
        assert timer.remaining_seconds == 1

    def test_get_progress(self):
        timer = Timer(100)
        timer.remaining_seconds = 50
        assert timer.get_progress() == 0.5

    def test_get_elapsed(self):
        timer = Timer(100)
        timer.remaining_seconds = 30
        assert timer.get_elapsed() == 70
