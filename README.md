# 刺客标志与终端文案轮换预览

一个 Windows 窗口预览：由字符组成的红色标志逐步显现并解码消散，与原文案交替显示。文案轮流使用 BinaryPath、Decrypt、ErrorCorrect 和 Print 动效。

这是预览程序，不是可安装的 Windows 屏保（.scr）；运行它不会替换当前屏保。

## 运行

已在 Windows 和 Python 3.13 上测试，需要系统的 Consolas 字体。在项目目录中依次运行：

`py -3 -m venv .venv`
`.venv\Scripts\python -m pip install pygame==2.6.1 terminaltexteffects==0.15.0`
`.venv\Scripts\python preview.py`

按 Esc 关闭预览。`config-original.json` 的 `ascii_art` 是文案；`logo.txt` 是标志字符网格。

## 致谢与来源

原项目：TTE Screensaver，作者 limehawk：https://github.com/limehawk/tte-screensaver。其 MIT 许可及版权声明见 LICENSE-upstream.txt。

特效库：TerminalTextEffects，作者 ChrisBuilds：https://github.com/ChrisBuilds/terminaltexteffects

标志字符图参考 The-Masked-Max 的 Assassin's Creed Logo ASCII Art：https://www.deviantart.com/the-masked-max/art/Assassin-s-Creed-Logo-ASCII-Art-730479943 。此网格是基于参考图生成的近似版本，不包含原图。
