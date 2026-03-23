"""计时器流程集成测试。"""

from cli_timer.core import Timer, TimerState


def test_pause_resume_flow():
    timer = Timer(10)
    timer.start()
    timer.pause()
    assert timer.state == TimerState.PAUSED
    timer.resume()
    assert timer.state == TimerState.RUNNING


def test_reset_flow():
    timer = Timer(10)
    timer.start()
    timer.adjust(-3)
    timer.reset()
    assert timer.remaining_seconds == 10
    assert timer.state == TimerState.STOPPED
