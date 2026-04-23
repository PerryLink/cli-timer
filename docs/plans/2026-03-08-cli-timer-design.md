# CLI Timer 项目设计文档

**项目代号：** Project-080
**项目名称：** cli-timer
**设计日期：** 2026-03-08
**版本：** 1.0

## 1. 项目概述

### 1.1 核心定位
终端倒计时工具，专为程序员设计的轻量级时间管理助手。解决程序员在调试或等待时需要简单提醒，不想切换到手机定闹钟的痛点。

### 1.2 目标受众
- Python 开发者
- CLI 工具用户
- 技术极客
- 需要时间管理的程序员

### 1.3 核心价值
- 无需离开终端即可设置倒计时
- 支持多种时间输入格式
- 可视化进度显示
- 交互式控制（暂停/恢复/调整）
- 历史记录和统计分析

## 2. 功能需求

### 2.1 核心功能（MVP）
1. **倒计时基础功能**
   - 支持秒数输入（默认方式）：`cli-timer 60`
   - 支持时间格式：`cli-timer 1m30s`、`cli-timer 5m`
   - 支持交互式输入
   - 默认 30 分钟倒计时

2. **显示样式**
   - 进度条 + 时间显示（默认）
   - 简单单行文本
   - ASCII art 大数字
   - 极简模式
   - 通过命令行参数切换

3. **提醒方式**
   - 系统提示音 + 终端闪烁（默认）
   - 可配置重复次数
   - 可配置自定义消息
   - 可关闭闪烁效果

4. **交互控制**
   - 空格键：暂停/恢复
   - R 键：重置
   - +/- 键：增加/减少 1 分钟
   - Q 或 Ctrl+C：退出

5. **历史记录和统计**
   - 记录每次倒计时历史
   - 统计总时长、完成率
   - 今日统计
   - 最常用时长分析

6. **预设功能**
   - 内置预设（pomodoro: 25分钟等）
   - 自定义预设
   - 配置文件管理

### 2.2 暂不开发
- 图形界面
- 多语言支持（仅中英文提示）
- 云同步
- 移动端支持

## 3. 技术栈

### 3.1 核心依赖
```
Python >= 3.8
click >= 8.0          # 命令行参数解析
rich >= 13.0          # 终端美化和进度条
pynput >= 1.7         # 键盘事件监听
colorama >= 0.4       # 跨平台终端颜色
```

### 3.2 开发依赖
```
pytest >= 7.0         # 测试框架
pytest-cov >= 4.0     # 代码覆盖率
pytest-mock >= 3.0    # Mock 工具
freezegun >= 1.2      # 时间模拟
black >= 23.0         # 代码格式化
flake8 >= 6.0         # 代码检查
```

### 3.3 包管理
使用传统的 setup.py + requirements.txt 方式

## 4. 项目结构

```
cli-timer/
├── .github/
│   └── workflows/
│       ├── test.yml              # CI 测试流程
│       └── publish.yml           # PyPI 发布流程
├── src/
│   └── cli_timer/
│       ├── __init__.py           # 包初始化，版本信息
│       ├── __main__.py           # 入口点（python -m cli_timer）
│       ├── cli.py                # Click 命令行接口
│       ├── core.py               # 倒计时核心逻辑
│       ├── display.py            # 显示样式管理器
│       ├── input_handler.py     # 键盘交互处理
│       ├── storage.py            # 历史记录和配置管理
│       └── utils.py              # 时间解析等工具函数
├── tests/
│   ├── unit/│   │   ├── test_core.py          # 核心逻辑测试
│   │   ├── test_utils.py         # 工具函数测试
│   │   ├── test_storage.py       # 存储功能测试
│   │   └── test_display.py       # 显示功能测试
│   └── integration/
│       ├── test_cli_integration.py   # CLI 集成测试
│       └── test_timer_flow.py        # 完整流程测试
├── docs/
│   ├── plans/
│   │   └── 2026-03-08-cli-timer-design.md  # 本设计文档
│   └── README.md                 # 文档索引
├── .gitignore
├── LICENSE
├── README.md                     # 项目说明
├── setup.py                      # 安装配置
├── requirements.txt              # 运行依赖
└── requirements-dev.txt          # 开发依赖
```

## 5. 核心模块设计

### 5.1 core.py - 倒计时核心逻辑

```python
class Timer:
    """倒计时核心类"""
    
    属性：
    - total_seconds: int          # 总时长（秒）
    - remaining_seconds: int      # 剩余时长（秒）
    - state: TimerState           # 状态（running/paused/stopped）
    - start_time: float           # 开始时间戳
    - pause_time: float           # 暂停时间戳
    
    方法：
    - start() -> None             # 启动倒计时
    - pause() -> None             # 暂停
    - resume() -> None            # 恢复
    - reset() -> None             # 重置到初始时长
    - adjust(seconds: int) -> None  # 调整时间（正数增加，负数减少）
    - tick() -> bool              # 每秒更新，返回是否继续
    - get_progress() -> float     # 获取进度百分比
    - get_elapsed() -> int        # 获取已用时间
```

**状态机：**
```
stopped -> running -> paused -> running -> stopped
   ↑                                         ↓
   └─────────────── reset ──────────────────┘
```

### 5.2 display.py - 显示样式管理

```python
class DisplayStyle(ABC):
    """显示样式抽象基类"""
    @abstractmethod
    def render(self, timer: Timer) -> str:
        pass

class ProgressBarStyle(DisplayStyle):
    """进度条样式（默认）"""
    输出示例：
    ⏱️  倒计时进行中
    [████████████░░░░░░░░] 60% | 00:03:00 / 00:05:00
    
class SimpleStyle(DisplayStyle):
    """简单文本样式"""
    输出示例：
    ⏱️  00:03:00 remaining

class BigNumberStyle(DisplayStyle):
    """ASCII art 大数字样式"""
    输出示例：
    ╔═══╗ ╔═══╗   ╔═══╗ ╔═══╗
    ║ 0 ║ ║ 3 ║ : ║ 0 ║ ║ 0 ║
    ╚═══╝ ╚═══╝   ╚═══╝ ╚═══╝

class MinimalStyle(DisplayStyle):
    """极简样式"""
    输出示例：
    03:00

class DisplayManager:
    """显示管理器"""
    - set_style(style_name: str) -> None
    - render(timer: Timer) -> None
    - clear_line() -> None
    - flash_screen(times: int) -> None
```

### 5.3 input_handler.py - 键盘交互

```python
class InputHandler:
    """键盘输入处理器"""
    
    监听按键映射：
    - Space: 暂停/恢复
    - R/r: 重置
    - +/=: 增加 1 分钟
    - -/_: 减少 1 分钟
    - Q/q: 退出
    - Ctrl+C: 退出
    
    方法：
    - start_listening() -> None       # 启动监听线程
    - stop_listening() -> None        # 停止监听
    - register_callback(key, func)    # 注册按键回调
```

**实现要点：**
- 使用独立线程监听，不阻塞主循环
- 跨平台兼容（Windows/Linux/macOS）
- 优雅降级：如果键盘监听失败，仅支持 Ctrl+C

### 5.4 storage.py - 数据持久化

```python
配置文件位置：~/.cli-timer/config.json
历史记录位置：~/.cli-timer/history.json
错误日志位置：~/.cli-timer/error.log

class Config:
    """配置管理"""
    结构：
    {
        "default_duration": 1800,  # 默认30分钟
        "default_style": "progress",
        "alert_repeat": 3,
        "enable_flash": true,
        "presets": {
            "pomodoro": 1500,      # 25分钟
            "short_break": 300,    # 5分钟
            "long_break": 900      # 15分钟
        }
    }
    
    方法：
    - load() -> dict
    - save(config: dict) -> None
    - get(key: str, default=None) -> Any
    - set(key: str, value: Any) -> None
    - add_preset(name: str, seconds: int) -> None

class History:
    """历史记录管理"""
    记录结构：
    {
        "timestamp": "2026-03-08T10:30:00",
        "duration": 1800,
        "completed": true,
        "interrupted_at": null,
        "elapsed": 1800
    }
    
    方法：
    - add_record(timer: Timer) -> None
    - get_records(limit: int = 10) -> List[dict]
    - get_today_stats() -> dict
    - get_all_stats() -> dict
    - clear_old_records(days: int = 30) -> None

class Statistics:
    """统计分析"""
    - total_sessions: int          # 总次数
    - completed_sessions: int      # 完成次数
    - total_time: int              # 总时长
    - completion_rate: float       # 完成率
    - most_used_duration: int      # 最常用时长
    - today_time: int              # 今日时长
```

### 5.5 utils.py - 工具函数

```python
def parse_time(time_str: str) -> int:
    """解析时间字符串为秒数"""
    支持格式：
    - "60" -> 60秒
    - "1m30s" -> 90秒
    - "5m" -> 300秒
    - "1h" -> 3600秒
    - "1h30m" -> 5400秒

def format_time(seconds: int) -> str:
    """格式化秒数为 HH:MM:SS"""
    示例：3661 -> "01:01:01"

def validate_duration(seconds: int) -> bool:
    """验证时长是否在有效范围（1秒 - 24小时）"""

def play_alert(repeat: int = 1) -> None:
    """播放系统提示音"""
```

### 5.6 cli.py - 命令行接口

```python
使用 Click 框架构建 CLI

主命令：
@click.command()
@click.argument('duration', default='30m')
@click.option('--style', type=click.Choice(['progress', 'simple', 'big', 'minimal']))
@click.option('--preset', help='使用预设')
@click.option('--alert-repeat', type=int, default=3)
@click.option('--no-flash', is_flag=True)
@click.option('--message', help='自定义提醒消息')
def timer(duration, style, preset, alert_repeat, no_flash, message):
    """主倒计时命令"""

子命令：
- cli-timer --history          # 查看历史
- cli-timer --stats            # 查看统计
- cli-timer --stats --today    # 今日统计
- cli-timer --config           # 打开配置文件
- cli-timer --add-preset NAME DURATION  # 添加预设
- cli-timer --list-presets     # 列出预设
```

## 6. 数据流设计

```
用户输入
   ↓
CLI 参数解析（cli.py）
   ↓
时间格式解析（utils.py）
   ↓
加载配置（storage.py）
   ↓
初始化 Timer（core.py）
   ↓
启动显示管理器（display.py）
   ↓
启动输入监听器（input_handler.py）
   ↓
主循环：
   - Timer.tick() 更新状态
   - DisplayManager.render() 刷新显示
   - InputHandler 处理按键
   ↓
倒计时结束或中断
   ↓
触发提醒（utils.py）
   ↓
保存历史记录（storage.py）
   ↓
退出
```

## 7. 错误处理策略

### 7.1 输入验证
- **时间格式错误**：使用 Rich 显示友好提示，给出正确格式示例
- **时间范围限制**：最小 1 秒，最大 24 小时，超出范围给出警告
- **无效预设名称**：列出所有可用预设

### 7.2 运行时错误
- **键盘监听失败**：降级到无交互模式，仅支持 Ctrl+C 退出，显示警告
- **终端不支持颜色**：自动降级到纯文本模式
- **配置文件损坏**：使用默认配置并提示用户，备份损坏文件

### 7.3 存储错误
- **无法创建配置目录**：警告但继续运行（不保存历史）
- **历史文件写入失败**：尝试写入临时文件，记录错误日志
- **磁盘空间不足**：清理旧历史记录（保留最近 30 天）

### 7.4 优雅退出
- **Ctrl+C 中断**：
  - 显示已用时间和剩余时间
  - 询问是否保存到历史（默认是）
  - 清理资源（停止监听线程）
  
- **异常崩溃**：
  - 捕获所有未处理异常
  - 记录到 ~/.cli-timer/error.log
  - 显示友好错误信息和 GitHub issue 链接

### 7.5 边界情况
- **倒计时为 0 秒**：立即触发提醒
- **暂停后长时间未恢复**：记录暂停时长到历史
- **调整时间导致负数**：重置为 1 秒并提示
- **终端窗口调整大小**：捕获 SIGWINCH 信号，重新渲染显示
- **多实例运行**：允许，每个实例独立运行

## 8. 测试策略

### 8.1 单元测试（tests/unit/）

**test_core.py**
- Timer 类所有方法测试
- 状态转换测试
- 时间计算准确性测试
- 边界值测试（0秒、最大值）

**test_utils.py**
- 时间格式解析测试（所有支持格式）
- 边界值测试（负数、超大值、无效格式）
- 时间格式化测试

**test_storage.py**
- 配置读写测试
- 历史记录 CRUD 测试
- 统计计算逻辑测试
- 文件损坏恢复测试

**test_display.py**
- 各种样式渲染输出测试
- Mock 终端输出验证
- 颜色降级测试

### 8.2 集成测试（tests/integration/）

**test_cli_integration.py**
- 使用 Click 的 CliRunner
- 完整命令行参数测试
- 子命令测试（--history, --stats 等）
- 错误输入处理测试

**test_timer_flow.py**
- 完整倒计时流程（启动→运行→结束）
- 暂停/恢复流程
- 中断和恢复流程
- 历史记录保存验证

### 8.3 测试工具
- **pytest**：测试框架
- **pytest-cov**：代码覆盖率（目标 >80%）
- **pytest-mock**：Mock 对象
- **freezegun**：时间模拟（避免真实等待）

### 8.4 CI/CD
- **GitHub Actions**：自动运行测试
- **多 Python 版本**：3.8, 3.9, 3.10, 3.11
- **多平台**：Ubuntu, macOS, Windows
- **覆盖率报告**：上传到 Codecov

## 9. 开发里程碑

### Milestone 1：基础框架搭建（第1天）
**目标**：建立项目结构，实现核心倒计时逻辑

**任务清单**：
1. 创建项目目录结构
2. 编写 setup.py 和 requirements.txt
3. 实现 `utils.py`：时间解析和格式化函数
4. 实现 `core.py`：Timer 类基础功能（start/tick/stop）
5. 编写单元测试：test_utils.py 和 test_core.py（基础部分）
6. 实现简单的命令行入口（仅支持秒数输入）

**验收标准**：
- 可以运行 `python -m cli_timer 60` 完成 60 秒倒计时
- 单元测试通过
- 代码覆盖率 >70%

**涉及文件**：
```
setup.py
requirements.txt
requirements-dev.txt
src/cli_timer/__init__.py
src/cli_timer/__main__.py
src/cli_timer/utils.py
src/cli_timer/core.py
tests/unit/test_utils.py
tests/unit/test_core.py
```

### Milestone 2：显示和交互功能（第2天）
**目标**：实现多种显示样式和键盘交互

**任务清单**：
1. 实现 `display.py`：所有显示样式类
2. 实现 `input_handler.py`：键盘监听和回调
3. 集成显示和交互到主循环
4. 实现提醒功能（提示音+闪烁）
5. 编写单元测试：test_display.py 和 test_input_handler.py
6. 完善 CLI 参数（--style, --alert-repeat 等）

**验收标准**：
- 支持 4 种显示样式切换
- 支持空格暂停/恢复、R 重置、+/- 调整时间
- 倒计时结束有提示音和闪烁
- 单元测试通过

**涉及文件**：
```
src/cli_timer/display.py
src/cli_timer/input_handler.py
src/cli_timer/cli.py（扩展）
tests/unit/test_display.py
tests/unit/test_input_handler.py
```

### Milestone 3：存储和配置功能（第3天）
**目标**：实现历史记录、统计和配置管理

**任务清单**：
1. 实现 `storage.py`：Config、History、Statistics 类
2. 集成配置加载到主流程
3. 实现历史记录保存（倒计时结束/中断时）
4. 实现统计功能（--stats, --stats --today）
5. 实现预设功能（--preset, --add-preset, --list-presets）
6. 编写单元测试：test_storage.py

**验收标准**：
- 配置文件正确读写
- 历史记录正确保存和查询
- 统计数据准确
- 预设功能正常工作
- 单元测试通过

**涉及文件**：
```
src/cli_timer/storage.py
src/cli_timer/cli.py（扩展）
tests/unit/test_storage.py
```

### Milestone 4：完善和测试（第4天）
**目标**：错误处理、集成测试、文档完善

**任务清单**：
1. 完善错误处理（所有模块）
2. 实现优雅退出逻辑
3. 编写集成测试：test_cli_integration.py 和 test_timer_flow.py
4. 编写 README.md（使用说明、安装指南、示例）
5. 添加 LICENSE 文件
6. 配置 .gitignore
7. 代码格式化和 lint 检查

**验收标准**：
- 所有错误场景有友好提示
- 集成测试通过
- 代码覆盖率 >80%
- README 完整清晰
- 代码符合 PEP 8 规范

**涉及文件**：
```
tests/integration/test_cli_integration.py
tests/integration/test_timer_flow.py
README.md
LICENSE
.gitignore
所有源文件（错误处理完善）
```

### Milestone 5：CI/CD 和发布准备（第5天）
**目标**：配置自动化流程，准备发布

**任务清单**：
1. 配置 GitHub Actions：test.yml
2. 配置 GitHub Actions：publish.yml（PyPI 发布）
3. 创建演示 GIF（使用 asciinema 或 terminalizer）
4. 完善 README（添加 badges、GIF 演示）
5. 本地测试安装流程（pip install -e .）
6. 准备 PyPI 发布（测试 setup.py sdist bdist_wheel）
7. 编写 CHANGELOG.md

**验收标准**：
- CI 自动测试通过
- 可以通过 pip 安装
- README 有吸引力的演示
- 准备好发布到 PyPI

**涉及文件**：
```
.github/workflows/test.yml
.github/workflows/publish.yml
README.md（完善）
CHANGELOG.md
docs/demo.gif
```

## 10. 非功能性需求

### 10.1 性能要求
- 倒计时精度：±0.1 秒
- 内存占用：<50MB
- CPU 占用：<5%（空闲时）
- 启动时间：<1 秒

### 10.2 兼容性
- Python 3.8+
- 操作系统：Windows 10+, macOS 10.14+, Linux（主流发行版）
- 终端：支持 ANSI 颜色的现代终端

### 10.3 可维护性
- 代码覆盖率 >80%
- 遵循 PEP 8 规范
- 类型注解（Python 3.8+ typing）
- 清晰的文档字符串

### 10.4 安全性
- 不收集用户数据
- 本地存储加密（可选）
- 输入验证防止注入

## 11. 未来扩展方向

### 11.1 短期（v1.1 - v1.3）
- 番茄钟模式（自动循环工作/休息）
- 声音主题（不同提示音）
- 更多显示样式
- 导出历史记录（CSV/JSON）

### 11.2 中期（v2.0）
- 多倒计时并行运行
- 任务标签和分类
- 云同步（可选）
- Web 仪表板

### 11.3 长期（v3.0+）
- 团队协作功能
- 集成第三方服务（Todoist, Notion 等）
- AI 时间管理建议
- 移动端应用

## 12. 参考资料

### 12.1 类似项目
- termdown：终端倒计时工具
- pomo：番茄钟 CLI 工具
- timer：简单的命令行计时器

### 12.2 技术文档
- Click 文档：https://click.palletsprojects.com/
- Rich 文档：https://rich.readthedocs.io/
- Pynput 文档：https://pynput.readthedocs.io/

---

**设计完成日期：** 2026-03-08
**设计者：** Claude (Opus 4.6)
**审核状态：** 已通过
