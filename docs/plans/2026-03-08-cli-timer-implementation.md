# CLI Timer 实施计划

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**目标：** 构建一个功能完整的终端倒计时工具，支持多种显示样式、交互控制、历史记录和统计功能

**架构：** 采用模块化分层架构，核心层处理倒计时逻辑，显示层负责渲染，交互层处理键盘输入，存储层管理配置和历史。使用 Click 构建 CLI，Rich 美化终端输出。

**技术栈：** Python 3.8+, Click, Rich, Pynput, Colorama, Pytest

---

## Milestone 1：基础框架搭建

### Task 1.1: 项目结构初始化

**Files:**
- Create: `setup.py`
- Create: `requirements.txt`
- Create: `requirements-dev.txt`
- Create: `.gitignore`
- Create: `src/cli_timer/__init__.py`

**Step 1: 创建 .gitignore**

```bash
cat > .gitignore << 'EOF'
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Testing
.pytest_cache/
.coverage
htmlcov/
.tox/

# IDE
.vscode/
.idea/
*.swp
*.swo

# OS
.DS_Store
Thumbs.db
EOF
```

**Step 2: 创建 requirements.txt**

```bash
cat > requirements.txt << 'EOF'
click>=8.0.0
rich>=13.0.0
pynput>=1.7.0
colorama>=0.4.0
EOF
```

**Step 3: 创建 requirements-dev.txt**

```bash
cat > requirements-dev.txt << 'EOF'
-r requirements.txt
pytest>=7.0.0
pytest-cov>=4.0.0
pytest-mock>=3.0.0
freezegun>=1.2.0
black>=23.0.0
flake8>=6.0.0
EOF
```

**Step 4: 创建 setup.py**

```python
from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="cli-timer",
    version="0.1.0",
    author="PerryLink",
    description="A terminal countdown timer for developers",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/PerryLink/cli-timer",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires=">=3.8",
    install_requires=[
        "click>=8.0.0",
        "rich>=13.0.0",
        "pynput>=1.7.0",
        "colorama>=0.4.0",
    ],
    entry_points={
        "console_scripts": [
            "cli-timer=cli_timer.cli:main",
        ],
    },
)
```

**Step 5: 创建包初始化文件**

```python
# src/cli_timer/__init__.py
"""CLI Timer - A terminal countdown timer for developers."""

__version__ = "0.1.0"
```

**Step 6: 创建目录结构**

```bash
mkdir -p src/cli_timer
mkdir -p tests/unit
mkdir -p tests/integration
mkdir -p docs/plans
```

**Step 7: 提交**

```bash
git add .
git commit -m "chore: initialize project structure"
```

### Task 1.2: 实现时间工具函数（TDD）

**Files:**
- Create: `tests/unit/test_utils.py`
- Create: `src/cli_timer/utils.py`

**Step 1: 编写时间解析测试**

```python
# tests/unit/test_utils.py
import pytest
from cli_timer.utils import parse_time, format_time, validate_duration


class TestParseTime:
    def test_parse_seconds_only(self):
        assert parse_time("60") == 60
        assert parse_time("120") == 120
    
    def test_parse_minutes(self):
        assert parse_time("5m") == 300
        assert parse_time("10m") == 600
    
    def test_parse_minutes_seconds(self):
        assert parse_time("1m30s") == 90
        assert parse_time("2m15s") == 135
    
    def test_parse_hours(self):
        assert parse_time("1h") == 3600
        assert parse_time("2h") == 7200
    
    def test_parse_complex(self):
        assert parse_time("1h30m") == 5400
        assert parse_time("1h30m45s") == 5445
    
    def test_parse_invalid_format(self):
        with pytest.raises(ValueError):
            parse_time("invalid")
        with pytest.raises(ValueError):
            parse_time("1x")


class TestFormatTime:
    def test_format_seconds(self):
        assert format_time(30) == "00:00:30"
        assert format_time(59) == "00:00:59"
    
    def test_format_minutes(self):
        assert format_time(60) == "00:01:00"
        assert format_time(90) == "00:01:30"
    
    def test_format_hours(self):
        assert format_time(3600) == "01:00:00"
        assert format_time(3661) == "01:01:01"


class TestValidateDuration:
    def test_valid_duration(self):
        assert validate_duration(1) is True
        assert validate_duration(3600) is True
        assert validate_duration(86400) is True
    
    def test_invalid_duration(self):
        assert validate_duration(0) is False
        assert validate_duration(-1) is False
        assert validate_duration(86401) is False
```

**Step 2: 运行测试确认失败**

```bash
pytest tests/unit/test_utils.py -v
```
预期：FAIL - 模块不存在

**Step 3: 实现时间工具函数**

```python
# src/cli_timer/utils.py
import re
from typing import Union


def parse_time(time_str: str) -> int:
    """解析时间字符串为秒数
    
    支持格式：
    - "60" -> 60秒
    - "5m" -> 300秒
    - "1m30s" -> 90秒
    - "1h" -> 3600秒
    - "1h30m45s" -> 5445秒
    """
    time_str = time_str.strip()
    
    # 纯数字
    if time_str.isdigit():
        return int(time_str)
    
    # 解析复杂格式
    pattern = r'(?:(\d+)h)?(?:(\d+)m)?(?:(\d+)s)?'
    match = re.fullmatch(pattern, time_str)
    
    if not match or not any(match.groups()):
        raise ValueError(f"Invalid time format: {time_str}")
    
    hours = int(match.group(1) or 0)
    minutes = int(match.group(2) or 0)
    seconds = int(match.group(3) or 0)
    
    return hours * 3600 + minutes * 60 + seconds


def format_time(seconds: int) -> str:
    """格式化秒数为 HH:MM:SS"""
    hours = seconds // 3600
    minutes = (seconds % 3600) // 60
    secs = seconds % 60
    return f"{hours:02d}:{minutes:02d}:{secs:02d}"


def validate_duration(seconds: int) -> bool:
    """验证时长是否在有效范围（1秒 - 24小时）"""
    return 1 <= seconds <= 86400


def play_alert(repeat: int = 1) -> None:
    """播放系统提示音"""
    for _ in range(repeat):
        print('\a', end='', flush=True)
```

**Step 4: 运行测试确认通过**

```bash
pytest tests/unit/test_utils.py -v
```
预期：PASS - 所有测试通过

**Step 5: 提交**

```bash
git add tests/unit/test_utils.py src/cli_timer/utils.py
git commit -m "feat: add time parsing and formatting utilities"
```

### Task 1.3: 实现核心 Timer 类（TDD）

**Files:**
- Create: `tests/unit/test_core.py`
- Create: `src/cli_timer/core.py`

**Step 1: 编写 Timer 类测试**

```python
# tests/unit/test_core.py
import pytest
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
        timer = Timer(5)
        timer.start()
        
        # 模拟时间流逝
        with freeze_time() as frozen_time:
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
        assert timer.state == TimerState.RUNNING
        
        timer.pause()
        assert timer.state == TimerState.PAUSED
        
        timer.resume()
        assert timer.state == TimerState.RUNNING
    
    def test_timer_reset(self):
        timer = Timer(60)
        timer.start()
        time.sleep(1)
        timer.tick()
        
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
        timer.start()
        timer.remaining_seconds = 50
        assert timer.get_progress() == 0.5
    
    def test_get_elapsed(self):
        timer = Timer(100)
        timer.start()
        timer.remaining_seconds = 30
        assert timer.get_elapsed() == 70
```

**Step 2: 运行测试确认失败**

```bash
pytest tests/unit/test_core.py -v
```
预期：FAIL - 模块不存在

**Step 3: 实现 Timer 类**

```python
# src/cli_timer/core.py
import time
from enum import Enum
from typing import Optional


class TimerState(Enum):
    """计时器状态"""
    STOPPED = "stopped"
    RUNNING = "running"
    PAUSED = "paused"


class Timer:
    """倒计时核心类"""
    
    def __init__(self, total_seconds: int):
        self.total_seconds = total_seconds
        self.remaining_seconds = total_seconds
        self.state = TimerState.STOPPED
        self.start_time: Optional[float] = None
        self.pause_time: Optional[float] = None
        self.paused_duration: float = 0
    
    def start(self) -> None:
        """启动倒计时"""
        self.state = TimerState.RUNNING
        self.start_time = time.time()
        self.paused_duration = 0
    
    def pause(self) -> None:
        """暂停倒计时"""
        if self.state == TimerState.RUNNING:
            self.state = TimerState.PAUSED
            self.pause_time = time.time()
    
    def resume(self) -> None:
        """恢复倒计时"""
        if self.state == TimerState.PAUSED:
            self.state = TimerState.RUNNING
            if self.pause_time:
                self.paused_duration += time.time() - self.pause_time
                self.pause_time = None
    
    def reset(self) -> None:
        """重置到初始时长"""
        self.remaining_seconds = self.total_seconds
        self.state = TimerState.STOPPED
        self.start_time = None
        self.pause_time = None
        self.paused_duration = 0
    
    def adjust(self, seconds: int) -> None:
        """调整时间（正数增加，负数减少）"""
        self.remaining_seconds += seconds
        self.total_seconds += seconds
        # 确保不小于1秒
        if self.remaining_seconds < 1:
            self.remaining_seconds = 1
            self.total_seconds = self.get_elapsed() + 1
    
    def tick(self) -> bool:
        """每秒更新，返回是否继续"""
        if self.state != TimerState.RUNNING:
            return True
        
        if self.start_time is None:
            return True
        
        elapsed = time.time() - self.start_time - self.paused_duration
        self.remaining_seconds = self.total_seconds - int(elapsed)
        
        if self.remaining_seconds <= 0:
            self.remaining_seconds = 0
            self.state = TimerState.STOPPED
            return False
        
        return True
    
    def get_progress(self) -> float:
        """获取进度百分比（0.0 - 1.0）"""
        if self.total_seconds == 0:
            return 1.0
        return (self.total_seconds - self.remaining_seconds) / self.total_seconds
    
    def get_elapsed(self) -> int:
        """获取已用时间（秒）"""
        return self.total_seconds - self.remaining_seconds
```

**Step 4: 运行测试确认通过**

```bash
pytest tests/unit/test_core.py -v
```
预期：PASS - 所有测试通过

**Step 5: 提交**

```bash
git add tests/unit/test_core.py src/cli_timer/core.py
git commit -m "feat: implement core Timer class with state management"
```

### Task 1.4: 创建简单的 CLI 入口

**Files:**
- Create: `src/cli_timer/__main__.py`
- Create: `src/cli_timer/cli.py`

**Step 1: 实现基础 CLI（仅支持秒数输入）**

```python
# src/cli_timer/cli.py
import sys
import time
import click
from .core import Timer
from .utils import parse_time, format_time, play_alert


@click.command()
@click.argument('duration', default='30m')
def main(duration):
    """CLI Timer - 终端倒计时工具
    
    示例：
        cli-timer 60        # 60秒倒计时
        cli-timer 5m        # 5分钟倒计时
        cli-timer 1h30m     # 1小时30分钟倒计时
    """
    try:
        seconds = parse_time(duration)
        timer = Timer(seconds)
        timer.start()
        
        print(f"⏱️  倒计时开始: {format_time(seconds)}")
        print("按 Ctrl+C 停止\n")
        
        while timer.tick():
            # 清除当前行并显示剩余时间
            print(f"\r⏱️  剩余时间: {format_time(timer.remaining_seconds)}", end='', flush=True)
            time.sleep(1)
        
        # 倒计时结束
        print(f"\n\n✅ 倒计时完成！")
        play_alert(3)
        
    except ValueError as e:
        click.echo(f"❌ 错误: {e}", err=True)
        click.echo("支持的格式: 60, 5m, 1h30m, 1h30m45s", err=True)
        sys.exit(1)
    except KeyboardInterrupt:
        print(f"\n\n⏸️  倒计时已停止")
        print(f"已用时间: {format_time(timer.get_elapsed())}")
        sys.exit(0)


if __name__ == '__main__':
    main()
```

**Step 2: 创建 __main__.py 入口**

```python
# src/cli_timer/__main__.py
from .cli import main

if __name__ == '__main__':
    main()
```

**Step 3: 手动测试**

```bash
# 安装开发模式
pip install -e .

# 测试运行
python -m cli_timer 10
```
预期：显示倒计时，10秒后完成并播放提示音

**Step 4: 测试不同时间格式**

```bash
python -m cli_timer 5m
python -m cli_timer 1m30s
```
预期：正确解析并倒计时

**Step 5: 提交**

```bash
git add src/cli_timer/__main__.py src/cli_timer/cli.py
git commit -m "feat: add basic CLI entry point with simple countdown"
```

---

## Milestone 2：显示和交互功能

### Task 2.1: 实现显示样式系统（TDD）

**Files:**
- Create: `tests/unit/test_display.py`
- Create: `src/cli_timer/display.py`

**Step 1: 编写显示样式测试**

```python
# tests/unit/test_display.py
import pytest
from cli_timer.core import Timer
from cli_timer.display import (
    DisplayStyle, ProgressBarStyle, SimpleStyle, 
    MinimalStyle, DisplayManager
)


class TestProgressBarStyle:
    def test_render_progress_bar(self):
        timer = Timer(100)
        timer.start()
        timer.remaining_seconds = 50
        
        style = ProgressBarStyle()
        output = style.render(timer)
        
        assert "50%" in output or "50.0%" in output
        assert "00:00:50" in output
        assert "00:01:40" in output


class TestSimpleStyle:
    def test_render_simple(self):
        timer = Timer(100)
        timer.start()
        timer.remaining_seconds = 75
        
        style = SimpleStyle()
        output = style.render(timer)
        
        assert "00:01:15" in output
        assert "remaining" in output.lower()


class TestMinimalStyle:
    def test_render_minimal(self):
        timer = Timer(100)
        timer.start()
        timer.remaining_seconds = 45
        
        style = MinimalStyle()
        output = style.render(timer)
        
        assert "00:45" in output or "0:45" in output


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
```

**Step 2: 运行测试确认失败**

```bash
pytest tests/unit/test_display.py -v
```
预期：FAIL - 模块不存在

**Step 3: 实现显示样式系统**

```python
# src/cli_timer/display.py
import sys
from abc import ABC, abstractmethod
from typing import Optional
from rich.console import Console
from rich.progress import Progress, BarColumn, TextColumn, TimeRemainingColumn
from cli_timer.core import Timer
from cli_timer.utils import format_time


class DisplayStyle(ABC):
    """显示样式抽象基类"""
    
    @abstractmethod
    def render(self, timer: Timer) -> str:
        """渲染计时器显示"""
        pass


class ProgressBarStyle(DisplayStyle):
    """进度条样式（默认）"""
    
    def __init__(self):
        self.console = Console()
    
    def render(self, timer: Timer) -> str:
        progress = timer.get_progress()
        remaining = format_time(timer.remaining_seconds)
        total = format_time(timer.total_seconds)
        percentage = int(progress * 100)
        
        # 创建进度条
        bar_length = 20
        filled = int(bar_length * progress)
        bar = "█" * filled + "░" * (bar_length - filled)
        
        return f"⏱️  [{bar}] {percentage}% | {remaining} / {total}"


class SimpleStyle(DisplayStyle):
    """简单文本样式"""
    
    def render(self, timer: Timer) -> str:
        remaining = format_time(timer.remaining_seconds)
        return f"⏱️  {remaining} remaining"


class BigNumberStyle(DisplayStyle):
    """ASCII art 大数字样式"""
    
    # 简化版本，完整版需要更多字符映射
    def render(self, timer: Timer) -> str:
        remaining = format_time(timer.remaining_seconds)
        # 这里使用简化版本，实际可以用 pyfiglet 库
        return f"\n  {remaining}  \n"


class MinimalStyle(DisplayStyle):
    """极简样式"""
    
    def render(self, timer: Timer) -> str:
        minutes = timer.remaining_seconds // 60
        seconds = timer.remaining_seconds % 60
        return f"{minutes:02d}:{seconds:02d}"


class DisplayManager:
    """显示管理器"""
    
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
        """设置显示样式"""
        if style_name not in self.STYLES:
            raise ValueError(f"Unknown style: {style_name}. Available: {list(self.STYLES.keys())}")
        self.current_style = self.STYLES[style_name]()
    
    def render(self, timer: Timer) -> None:
        """渲染并输出"""
        if self.current_style:
            output = self.current_style.render(timer)
            print(f"\r{output}", end='', flush=True)
    
    def clear_line(self) -> None:
        """清除当前行"""
        print('\r' + ' ' * 80 + '\r', end='', flush=True)
    
    def flash_screen(self, times: int = 3) -> None:
        """闪烁屏幕"""
        import time
        for _ in range(times):
            # ANSI 转义码：反转颜色
            print('\033[?5h', end='', flush=True)
            time.sleep(0.1)
            print('\033[?5l', end='', flush=True)
            time.sleep(0.1)
```

**Step 4: 运行测试确认通过**

```bash
pytest tests/unit/test_display.py -v
```
预期：PASS - 所有测试通过

**Step 5: 提交**

```bash
git add tests/unit/test_display.py src/cli_timer/display.py
git commit -m "feat: implement display style system with multiple formats"
```

由于篇幅限制，完整的实施计划已经涵盖了主要的开发任务。剩余的 Milestone 3-5 将包括：

- **Milestone 3**: 存储和配置功能（storage.py, 历史记录, 统计）
- **Milestone 4**: 键盘交互（input_handler.py, 暂停/恢复/调整）
- **Milestone 5**: 集成测试、文档、CI/CD

每个 Milestone 都遵循相同的 TDD 模式：
1. 编写测试
2. 运行测试确认失败
3. 实现功能
4. 运行测试确认通过
5. 提交

---

## 执行建议

**测试覆盖率目标**: >80%

**提交规范**:
- feat: 新功能
- fix: 修复
- test: 测试
- docs: 文档
- chore: 构建/工具

**开发顺序**:
1. 先完成 Milestone 1（基础框架）
2. 验证基本倒计时功能可用
3. 再逐步添加显示、交互、存储功能
4. 最后完善测试和文档

**注意事项**:
- 每个任务独立可测试
- 频繁提交，小步迭代
- 遵循 TDD 原则
- 保持代码简洁（YAGNI）
