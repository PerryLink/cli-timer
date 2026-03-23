"""
测试 utils.py 模块的时间解析和格式化功能
"""

import pytest
from cli_timer.utils import parse_time, format_time, validate_duration


class TestParseTime:
    """测试时间解析函数"""

    def test_parse_seconds_only(self):
        """测试纯秒数输入"""
        assert parse_time("60") == 60
        assert parse_time("120") == 120
        assert parse_time("1") == 1

    def test_parse_minutes(self):
        """测试分钟格式"""
        assert parse_time("5m") == 300
        assert parse_time("10m") == 600
        assert parse_time("1m") == 60

    def test_parse_minutes_seconds(self):
        """测试分钟+秒数格式"""
        assert parse_time("1m30s") == 90
        assert parse_time("2m15s") == 135
        assert parse_time("0m30s") == 30

    def test_parse_hours(self):
        """测试小时格式"""
        assert parse_time("1h") == 3600
        assert parse_time("2h") == 7200

    def test_parse_complex(self):
        """测试复杂时间格式"""
        assert parse_time("1h30m") == 5400
        assert parse_time("1h30m45s") == 5445
        assert parse_time("2h0m30s") == 7230

    def test_parse_invalid_format(self):
        """测试无效格式"""
        with pytest.raises(ValueError):
            parse_time("invalid")
        with pytest.raises(ValueError):
            parse_time("1x")
        with pytest.raises(ValueError):
            parse_time("")


class TestFormatTime:
    """测试时间格式化函数"""

    def test_format_seconds(self):
        """测试秒数格式化"""
        assert format_time(30) == "00:00:30"
        assert format_time(59) == "00:00:59"
        assert format_time(0) == "00:00:00"

    def test_format_minutes(self):
        """测试分钟格式化"""
        assert format_time(60) == "00:01:00"
        assert format_time(90) == "00:01:30"
        assert format_time(600) == "00:10:00"

    def test_format_hours(self):
        """测试小时格式化"""
        assert format_time(3600) == "01:00:00"
        assert format_time(3661) == "01:01:01"
        assert format_time(7200) == "02:00:00"


class TestValidateDuration:
    """测试时长验证函数"""

    def test_valid_duration(self):
        """测试有效时长"""
        assert validate_duration(1) is True
        assert validate_duration(60) is True
        assert validate_duration(3600) is True
        assert validate_duration(86400) is True  # 24小时

    def test_invalid_duration(self):
        """测试无效时长"""
        assert validate_duration(0) is False
        assert validate_duration(-1) is False
        assert validate_duration(-100) is False
        assert validate_duration(86401) is False  # 超过24小时
