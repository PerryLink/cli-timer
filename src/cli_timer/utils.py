"""时间解析、格式化与提醒工具。"""

import re


_TIME_PATTERN = re.compile(r"^(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?$")


def parse_time(time_str: str) -> int:
    """将时间字符串解析为秒数。"""
    value = time_str.strip()
    if not value:
        raise ValueError("时间不能为空")

    if value.isdigit():
        return int(value)

    match = _TIME_PATTERN.fullmatch(value)
    if not match or not any(match.groups()):
        raise ValueError(f"无效的时间格式: {time_str}")

    hours = int(match.group(1) or 0)
    minutes = int(match.group(2) or 0)
    seconds = int(match.group(3) or 0)
    return hours * 3600 + minutes * 60 + seconds


def format_time(seconds: int) -> str:
    """将秒数格式化为 HH:MM:SS。"""
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def validate_duration(seconds: int) -> bool:
    """验证时长是否位于 1 秒到 24 小时之间。"""
    return 1 <= seconds <= 86400


def play_alert(repeat: int = 1) -> None:
    """播放终端提示音。"""
    for _ in range(repeat):
        print("\a", end="", flush=True)
