# 刺客标志与终端文案轮换预览

![屏保预览](preview.png)


一个 Windows 窗口预览：由字符组成的红色标志逐步显现并解码消散，与原文案交替显示。文案轮流使用 BinaryPath、Decrypt、ErrorCorrect 和 Print 动效。

仓库包含窗口预览和 Windows 屏保源码。`screensaver-previewfix.py` 支持全屏运行（/s）、设置提示（/c）及屏保设置页嵌入预览（/p）；预览首次加载可能需要数秒。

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


## Windows 屏保

`AC-Screensaver.scr` 是打包后的 Windows 屏保。将它复制到 `C:\Windows\System32`（可能需要管理员权限），然后在 Windows 的“屏幕保护程序设置”中选择 AC-Screensaver，并按需设置等待时间和恢复时登录选项。

全屏预览可从设置页启动，按键或移动鼠标退出。设置页中的小预览支持嵌入显示，加载可能需要数秒。`/c` 目前仅显示无可配置项的提示。

### 从源码打包

在上述环境中安装 `pyinstaller==6.22.3`，然后在项目目录运行：

`.\.venv\Scripts\python -m pip install pyinstaller==6.22.3`

`.\.venv\Scripts\python -m PyInstaller --onefile --windowed --name AC-Screensaver --add-data "logo.txt;." --add-data "config-original.json;." screensaver-previewfix.py`


将 `dist\AC-Screensaver.exe` 重命名为 `AC-Screensaver.scr`。打包需要 Windows，以及上面列出的依赖和资源文件。