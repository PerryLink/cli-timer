# cli-timer

A terminal countdown timer for developers who want quick focus and reminder workflows without leaving the command line.

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-Apache%202.0-green)
![Build](https://img.shields.io/github/actions/workflow/status/PerryLink/cli-timer/test.yml?branch=main&label=build)
[![Star History Chart](https://api.star-history.com/svg?repos=PerryLink/cli-timer&type=Date)](https://star-history.com/#PerryLink/cli-timer&Date)

**This project is an alternative to `termdown`, but specifically optimized for developer-focused terminal reminder workflows using Python, Click, and real-time terminal rendering.**

## Features

- ⏱️ Fast countdowns with `60`, `5m`, `1m30s`, and mixed duration formats
- 📟 Multiple terminal display styles: `progress`, `simple`, `big`, `minimal`
- 🎯 Built-in presets for common workflows like Pomodoro and custom presets
- 🔔 Audible alert plus optional flash notification when time is up
- 🧠 History and statistics for completed and interrupted sessions
- ⌨️ Interactive controls for pause, resume, reset, and time adjustment
- 🐍 Simple Python packaging and editable install workflow

## Quick Start

```bash
pip install git+https://github.com/PerryLink/cli-timer.git
cli-timer 25m
```

More examples:

```bash
cli-timer
cli-timer 60
cli-timer 5m --style simple
cli-timer --preset pomodoro
cli-timer --list-presets
cli-timer --stats
cli-timer --history
```

## FAQ

### Q: What problem does cli-timer solve?
A: It helps developers run countdown reminders directly inside the terminal, so they do not need to switch to a phone, browser tab, or desktop timer while coding, debugging, compiling, or waiting for scripts.

### Q: How is cli-timer different from a generic countdown app?
A: cli-timer is optimized for command-line workflows. It supports terminal-friendly output, quick duration syntax, preset-driven sessions, and developer-oriented usage patterns.

### Q: Can I use cli-timer for Pomodoro sessions?
A: Yes. The project already supports presets, including a Pomodoro-style preset, and you can add your own custom presets from the CLI.

### Q: Does cli-timer support history and usage stats?
A: Yes. It stores local session history and can show summary statistics such as total sessions, completed sessions, and most-used duration.

### Q: Is this project suitable for automation or shell scripts?
A: Yes. Because it is a CLI-first Python tool, it can be integrated into local scripts, task runners, and developer workflow automation.

## Related Projects

- Your other tools here: `https://github.com/PerryLink/...`
- Your CLI / automation / AI projects here

## License

Apache License 2.0

---

# cli-timer

一个面向开发者的终端倒计时工具，帮助你在不离开命令行的情况下完成提醒、专注和等待管理。

![Python](https://img.shields.io/badge/python-3.10%2B-blue)
![License](https://img.shields.io/badge/license-Apache%202.0-green)
![Build](https://img.shields.io/github/actions/workflow/status/PerryLink/cli-timer/test.yml?branch=main&label=build)
[![Star History Chart](https://api.star-history.com/svg?repos=PerryLink/cli-timer&type=Date)](https://star-history.com/#PerryLink/cli-timer&Date)

**这个项目可以看作 `termdown` 的一种替代方案，但它专门针对开发者的终端提醒场景做了优化，核心基于 Python、Click 与实时终端渲染。**

## Features

- ⏱️ 支持 `60`、`5m`、`1m30s` 等快速时间格式
- 📟 支持 `progress`、`simple`、`big`、`minimal` 多种显示样式
- 🎯 内置预设并支持自定义预设
- 🔔 倒计时结束时支持提示音与闪屏提醒
- 🧠 支持历史记录与统计分析
- ⌨️ 支持暂停、恢复、重置与增减时间等交互
- 🐍 适合本地开发、命令行脚本与自动化工作流

## Quick Start

```bash
pip install git+https://github.com/PerryLink/cli-timer.git
cli-timer 25m
```

更多示例：

```bash
cli-timer
cli-timer 60
cli-timer 5m --style simple
cli-timer --preset pomodoro
cli-timer --list-presets
cli-timer --stats
cli-timer --history
```

## FAQ

### Q: 这个项目解决什么问题？
A: 它帮助开发者直接在终端里完成倒计时提醒，不需要切去手机、网页或桌面计时器，尤其适合调试、编译、跑脚本和等待任务完成时使用。

### Q: 它和普通计时器 App 有什么区别？
A: cli-timer 是为命令行工作流设计的，强调终端输出、快捷时间语法、预设能力，以及更贴近开发者习惯的使用方式。

### Q: 可以拿来做番茄钟吗？
A: 可以。项目已经支持预设机制，你可以直接使用 Pomodoro 风格预设，也可以自定义自己的专注时长。

### Q: 支持历史记录和统计吗？
A: 支持。它会在本地保存会话记录，并能展示总次数、完成次数和常用时长等统计信息。

### Q: 适合放进 shell 脚本或自动化流程中吗？
A: 适合。它本身就是 CLI-first 的 Python 工具，方便嵌入本地脚本、任务编排和开发者自动化流程。

## Related Projects / 推荐项目

- 你其他仓库可放在这里：`https://github.com/PerryLink/...`
- 你的 CLI / 自动化 / AI 项目矩阵可继续补充在这里

## License

Apache License 2.0
