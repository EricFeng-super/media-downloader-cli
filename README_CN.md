# Media Downloader CLI

> 起点只是一个 Warning。
>
> 我以为五分钟能解决。
>
> 三天以后，它变成了一个 CLI 工具。

一个基于 Python 的轻量级媒体下载与处理命令行工具，专注于稳定性、兼容性和工程化体验。

---

# ✨ 功能特性

* ✅ 命令行（CLI）操作
* ✅ 单个链接下载
* ✅ 播放列表 / 批量下载
* ✅ 自动选择最佳画质
* ✅ 视频音频自动合并（FFmpeg）
* ✅ 多语言字幕下载
* ✅ 自动保存封面与元数据
* ✅ 支持断点续传
* ✅ 可配置代理及运行参数
* ✅ 多客户端兼容策略

---

# 📦 环境要求

请确保本机已经安装以下组件。

## Python

Python 3.8+

```bash
python3 --version
```

---

## Node.js

用于 JavaScript Runtime 支持。

```bash
node --version
```

推荐版本：

```
Node.js 22.x+
```

---

## FFmpeg

用于音视频合并、元数据处理等功能。

macOS：

```bash
brew install ffmpeg
```

Ubuntu：

```bash
sudo apt install ffmpeg
```

Windows：

请下载安装 FFmpeg，并加入系统 PATH。

---

# 🚀 安装方式

克隆项目：

```bash
git clone https://github.com/<yourname>/media-downloader-cli.git

cd media-downloader-cli
```

（推荐）

创建 Python 虚拟环境：

```bash
python3 -m venv .venv

source .venv/bin/activate
```

安装依赖：

```bash
pip install -r requirements.txt
```

然后可以使用：

* PyCharm
* VS Code
* Cursor
* 任何支持 Python 的 IDE

打开项目。

---

# ⚡ 快速开始

下载单个链接：

```bash
python3 main.py download "<URL>"
```

批量下载：

```bash
python3 main.py batch urls.txt
```

查看可用格式：

```bash
python3 main.py formats "<URL>"
```

查看媒体信息：

```bash
python3 main.py info "<URL>"
```

---

# ⚙ 配置示例

配置代理：

```bash
python3 main.py config --set proxy=http://127.0.0.1:7890
```

限制最高分辨率：

```bash
python3 main.py config --set max_height=1080
```

开启字幕下载：

```bash
python3 main.py config --set write_subtitles=true subtitle_langs=zh-CN,en
```

---

# 📁 项目结构

```
media-downloader-cli/

├── main.py
├── downloader.py
├── config.py
├── requirements.txt
├── config/
└── downloads/
```

---

# 💡 为什么会有这个项目？

一切都始于一个 Warning。

```
WARNING: Signature solving failed.
```

视频可以正常下载。

只是终端一直在那里提醒。

很多人会选择忽略。

我没有。

于是一路查了下去。

三天以后，它变成了一个可以复用的 CLI 工具。

---

# 🤝 欢迎参与

欢迎提交：

* Issue
* Pull Request
* Bug Report
* 功能建议
* 兼容性反馈

如果你也遇到了类似的问题，希望这个项目能帮你少查几个小时资料。

---

# ⚠ 免责声明

本项目仅用于学习、研究以及个人工作流自动化。

项目本身不提供、不存储、不分发任何媒体内容。

用户应自行确保拥有访问相关资源的合法权限，并遵守目标平台的服务条款以及所在国家/地区的法律法规。

因用户自身使用行为产生的任何法律责任，由用户自行承担。

---

# ⭐ Star 一下？

如果这个项目帮你节省了几个小时 Debug 时间，

欢迎回来点一个 Star。

那个黄色的小星星，

应该会比最开始那个黄色 Warning 更让人开心。
