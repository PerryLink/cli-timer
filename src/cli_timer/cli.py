"""CLI 入口。"""

import time

import click

from .core import Timer
from .display import DisplayManager
from .input_handler import InputHandler
from .storage import Config, History
from .utils import format_time, parse_time, play_alert, validate_duration


def _print_stats(stats: dict) -> None:
    click.echo(f"总次数: {stats['total_sessions']}")
    click.echo(f"完成次数: {stats['completed_sessions']}")
    click.echo(f"总时长: {format_time(stats['total_time'])}")
    click.echo(f"完成率: {stats['completion_rate']:.0%}")
    if stats["most_used_duration"]:
        click.echo(f"最常用时长: {format_time(stats['most_used_duration'])}")


@click.command()
@click.argument("duration", required=False)
@click.option("--style", type=click.Choice(["progress", "simple", "big", "minimal"]))
@click.option("--preset", help="使用预设名称")
@click.option("--alert-repeat", type=int)
@click.option("--no-flash", is_flag=True, help="关闭闪烁提醒")
@click.option("--message", help="完成时显示的自定义消息")
@click.option("--history", "show_history", is_flag=True, help="查看历史记录")
@click.option("--stats", "show_stats", is_flag=True, help="查看统计信息")
@click.option("--today", is_flag=True, help="结合 --stats 查看今日统计")
@click.option("--add-preset", nargs=2, type=str, help="添加预设，例如 --add-preset work 45m")
@click.option("--list-presets", is_flag=True, help="列出所有预设")
def main(
    duration: str | None,
    style: str | None,
    preset: str | None,
    alert_repeat: int | None,
    no_flash: bool,
    message: str | None,
    show_history: bool,
    show_stats: bool,
    today: bool,
    add_preset: tuple[str, str] | None,
    list_presets: bool,
) -> None:
    """启动一个终端倒计时。"""
    config = Config()
    history = History()

    if add_preset:
        name, raw_duration = add_preset
        try:
            seconds = parse_time(raw_duration)
            if not validate_duration(seconds):
                raise ValueError("时长必须在 1 秒到 24 小时之间")
        except ValueError as exc:
            click.echo(f"❌ 错误: {exc}", err=True)
            click.echo("支持格式: 60, 5m, 1m30s, 1h30m45s", err=True)
            raise SystemExit(1)
        config.add_preset(name, seconds)
        click.echo(f"已添加预设 {name}: {format_time(seconds)}")
        return

    if list_presets:
        for name, seconds in config.get("presets", {}).items():
            click.echo(f"{name}: {format_time(seconds)}")
        return

    if show_history:
        for record in history.get_records():
            click.echo(
                f"{record['timestamp']} | duration={format_time(record['duration'])} | "
                f"elapsed={format_time(record['elapsed'])} | completed={record['completed']}"
            )
        return

    if show_stats:
        stats = history.get_today_stats() if today else history.get_all_stats()
        _print_stats(stats)
        return

    try:
        if preset:
            presets = config.get("presets", {})
            if preset not in presets:
                raise ValueError(f"无效预设: {preset}")
            seconds = presets[preset]
        elif duration:
            seconds = parse_time(duration)
        else:
            seconds = config.get("default_duration", 1800)

        if not validate_duration(seconds):
            raise ValueError("时长必须在 1 秒到 24 小时之间")

        selected_style = style or config.get("default_style", "progress")
        repeat = alert_repeat if alert_repeat is not None else config.get("alert_repeat", 3)

        timer = Timer(seconds)
        display = DisplayManager(selected_style)
        input_handler = InputHandler()

        def reset_timer() -> None:
            timer.reset()
            timer.start()

        input_handler.register_callback("space", lambda: timer.resume() if timer.state.value == "paused" else timer.pause())
        input_handler.register_callback("r", reset_timer)
        input_handler.register_callback("R", reset_timer)
        input_handler.register_callback("+", lambda: timer.adjust(60))
        input_handler.register_callback("-", lambda: timer.adjust(-60))
        input_handler.start_listening()

        timer.start()
        click.echo(f"⏱️  倒计时开始: {format_time(seconds)}")
        click.echo("按 Ctrl+C 停止，Space 暂停/恢复，R 重置，+/- 调整\n")

        while timer.tick():
            display.render(timer)
            time.sleep(1)

        display.clear_line()
        click.echo("✅ 倒计时完成！")
        if message:
            click.echo(message)
        play_alert(repeat)
        if not no_flash and config.get("enable_flash", True):
            display.flash_screen(repeat)
        history.add_record(duration=seconds, elapsed=timer.get_elapsed(), completed=True)
    except ValueError as exc:
        click.echo(f"❌ 错误: {exc}", err=True)
        click.echo("支持格式: 60, 5m, 1m30s, 1h30m45s", err=True)
        raise SystemExit(1)
    except KeyboardInterrupt:
        click.echo("\n\n⏸️  倒计时已停止")
        history.add_record(duration=seconds, elapsed=timer.get_elapsed(), completed=False)
        click.echo(f"已用时间: {format_time(timer.get_elapsed())}")
        raise SystemExit(0)
    finally:
        if 'input_handler' in locals():
            input_handler.stop_listening()


if __name__ == "__main__":
    main()
