"""终端显示样式。"""

import time
from abc import ABC, abstractmethod
from typing import Optional

from .core import Timer
from .utils import format_time


class DisplayStyle(ABC):
    @abstractmethod
    def render(self, timer: Timer) -> str:
        pass


class ProgressBarStyle(DisplayStyle):
    def render(self, timer: Timer) -> str:
        progress = timer.get_progress()
        percent = int(progress * 100)
        bar_length = 20
        filled = int(bar_length * progress)
        bar = "█" * filled + "░" * (bar_length - filled)
        remaining = format_time(timer.remaining_seconds)
        total = format_time(timer.total_seconds)
        return f"⏱️  [{bar}] {percent}% | {remaining} / {total}"


class SimpleStyle(DisplayStyle):
    def render(self, timer: Timer) -> str:
        return f"⏱️  {format_time(timer.remaining_seconds)} remaining"


class BigNumberStyle(DisplayStyle):
    def render(self, timer: Timer) -> str:
        return f"\n  {format_time(timer.remaining_seconds)}  \n"


class MinimalStyle(DisplayStyle):
    def render(self, timer: Timer) -> str:
        minutes = timer.remaining_seconds // 60
        seconds = timer.remaining_seconds % 60
        return f"{minutes:02d}:{seconds:02d}"


class DisplayManager:
    STYLES = {
        "progress": ProgressBarStyle,
        "simple": SimpleStyle,
        "big": BigNumberStyle,
        "minimal": MinimalStyle,
    }

    def __init__(self, style_name: str = "progress"):
        self.current_style: Optional[DisplayStyle] = None
        self.set_style(style_name)

    def set_style(self, style_name: str) -> None:
        if style_name not in self.STYLES:
            raise ValueError(f"Unknown style: {style_name}")
        self.current_style = self.STYLES[style_name]()

    def render(self, timer: Timer) -> None:
        if self.current_style is None:
            return
        print(f"\r{self.current_style.render(timer)}", end="", flush=True)

    def clear_line(self) -> None:
        print("\r" + " " * 120 + "\r", end="", flush=True)

    def flash_screen(self, times: int = 3) -> None:
        for _ in range(times):
            print("\033[?5h", end="", flush=True)
            time.sleep(0.1)
            print("\033[?5l", end="", flush=True)
            time.sleep(0.1)
