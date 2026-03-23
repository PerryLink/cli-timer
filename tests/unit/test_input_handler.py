"""测试输入处理模块。"""

from cli_timer.input_handler import InputHandler


def test_register_and_handle_callback():
    handler = InputHandler()
    called = []

    handler.register_callback("r", lambda: called.append("reset"))
    handler.handle_char("r")

    assert called == ["reset"]
