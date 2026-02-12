"""键盘交互处理。"""

from typing import Callable

try:
    from pynput import keyboard
except Exception:
    keyboard = None


class InputHandler:
    def __init__(self):
        self._callbacks: dict[str, Callable[[], None]] = {}
        self._listener = None

    def register_callback(self, key: str, func: Callable[[], None]) -> None:
        self._callbacks[key] = func

    def handle_char(self, key: str) -> None:
        callback = self._callbacks.get(key)
        if callback is not None:
            callback()

    def _on_press(self, key) -> None:
        if hasattr(key, "char") and key.char:
            self.handle_char(key.char)
            return
        if keyboard is not None and key == keyboard.Key.space:
            self.handle_char("space")

    def start_listening(self) -> bool:
        if keyboard is None:
            return False
        try:
            self._listener = keyboard.Listener(on_press=self._on_press)
            self._listener.start()
            return True
        except Exception:
            self._listener = None
            return False

    def stop_listening(self) -> None:
        if self._listener is not None:
            self._listener.stop()
            self._listener = None
