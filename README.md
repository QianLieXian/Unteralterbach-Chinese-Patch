# 《伯恩德与翁特阿尔特巴赫之谜》简体中文补丁

适用于 Windows 版 2.5D 和指定的安卓版 2.5。包含简体中文对白、剧情选项、主要界面、逐字字幕和德语论坛梗译注。这是玩家制作的汉化补丁，需要自备对应版本的游戏。

[下载正式发布版](https://github.com/QianLieXian/Unteralterbach-Chinese-Patch/releases/latest)

## Windows 版

1. 下载并解压 `Unteralterbach-2.5D-PC-zh-CN-v1.0.0.zip`。
2. 把解压出来的 `game` 文件夹复制到 `Unteralterbach.exe` 所在目录，合并同名目录。更新本项目的旧版汉化时，覆盖同名汉化文件。
3. 打开游戏。如当前显示其他语言，在主菜单点「简体中文」。

如需还原成原版，退出游戏后移走游戏目录下的 `game/tl/schinese`。

## 安卓版

1. 下载并在 64 位 Windows 上解压 `Unteralterbach-2.5-Android-zh-CN-v1.0.0.zip`。
2. 把原版 `com.memento.krautzi-release.apk` 放到补丁同一目录，再双击 `Apply-Android-Chinese.exe`。也可把原版 APK 拖到补丁程序上。
3. 把生成的 `com.memento.krautzi-release-zh-CN.apk` 传到安卓设备安装。若目标文件已经存在，先将旧 APK 移到别处，补丁程序会保留已有文件。

| 支持的原版 APK | 值 |
| --- | --- |
| 版本 | 2.5 |
| 包名 | `com.memento.krautzi` |
| SHA-256 | `c2b8a9e2f84600a48c7bc32c51f3f95f749475235ab51a6e4ca95483b311b724` |

安卓补丁使用单独的汉化签名，可覆盖采用同一签名的汉化测试包。若手机上装的是原作者签名的版本，Android 会拒绝覆盖安装。若打算卸载旧包再安装，请先自行备份存档。已验证补丁生成的 APK 与打包时的签名成品逐字节一致，尚未在安卓实机测试。

## 汉化范围

- 11,023 个对白段、350 条剧情选项，以及开场、转场和结局等 232 条逐字字幕。逐字字幕覆盖 250 处脚本调用。
- 主菜单、设置、帮助和主要交互界面。部分日期卡、报纸等图片仍有原文，动态文字尚未全流程检查。
- 对白里的「〔注〕」可以点开。剧情选项和界面的译注也可查看 [回填译注](回填译注.md)。

## 源文件

[game/tl/schinese](game/tl/schinese) 存放 Ren’Py 翻译脚本、已汉化的菜单图和中文字体。[tools](tools) 存放安卓差分补丁工具的源码。Noto Sans CJK SC 的许可见 [OFL](game/tl/schinese/NotoSans-OFL.txt)。
