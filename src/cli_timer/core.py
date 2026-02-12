"""倒计时核心逻辑。"""

import time
from enum import Enum
from typing import Optional


class TimerState(Enum):
    STOPPED = "stopped"
    RUNNING = "running"
    PAUSED = "paused"


class Timer:
    """可暂停、恢复和调整的倒计时器。"""

    def __init__(self, total_seconds: int):
        self.initial_seconds = total_seconds
        self.total_seconds = total_seconds
        self.remaining_seconds = total_seconds
        self.state = TimerState.STOPPED
        self.start_time: Optional[float] = None
        self.pause_time: Optional[float] = None
        self.paused_duration = 0.0

    def start(self) -> None:
        self.state = TimerState.RUNNING
        self.start_time = time.time()
        self.pause_time = None
        self.paused_duration = 0.0

    def pause(self) -> None:
        if self.state == TimerState.RUNNING:
            self.state = TimerState.PAUSED
            self.pause_time = time.time()

    def resume(self) -> None:
        if self.state == TimerState.PAUSED and self.pause_time is not None:
            self.state = TimerState.RUNNING
            self.paused_duration += time.time() - self.pause_time
            self.pause_time = None

    def reset(self) -> None:
        self.total_seconds = self.initial_seconds
        self.remaining_seconds = self.initial_seconds
        self.state = TimerState.STOPPED
        self.start_time = None
        self.pause_time = None
        self.paused_duration = 0.0

    def adjust(self, seconds: int) -> None:
        elapsed = self.get_elapsed()
        self.remaining_seconds = max(1, self.remaining_seconds + seconds)
        self.total_seconds = max(elapsed + 1, self.remaining_seconds + elapsed)

    def tick(self) -> bool:
        if self.state != TimerState.RUNNING or self.start_time is None:
            return True

        elapsed = time.time() - self.start_time - self.paused_duration
        self.remaining_seconds = self.total_seconds - int(elapsed)
        if self.remaining_seconds <= 0:
            self.remaining_seconds = 0
            self.state = TimerState.STOPPED
            return False
        return True

    def get_progress(self) -> float:
        if self.total_seconds == 0:
            return 1.0
        return (self.total_seconds - self.remaining_seconds) / self.total_seconds

    def get_elapsed(self) -> int:
        return self.total_seconds - self.remaining_seconds
