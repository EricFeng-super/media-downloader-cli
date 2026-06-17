# Media Downloader CLI

> Started from a Warning.
>
> I thought it would take 5 minutes.
>
> Three days later, it became a CLI tool.

A lightweight Python CLI for media retrieval, metadata processing and workflow automation.

---

## ✨ Features

* ✅ Command Line Interface (CLI)
* ✅ Single URL download
* ✅ Playlist / batch download
* ✅ Automatic best quality selection
* ✅ Video + audio merge (FFmpeg)
* ✅ Subtitle download (multi-language)
* ✅ Thumbnail & metadata embedding
* ✅ Resume interrupted downloads
* ✅ Configurable runtime & proxy support
* ✅ Compatible with multiple client profiles

---

## 📦 Prerequisites

Please make sure the following dependencies are installed locally.

### Python

Python 3.8+

```bash
python3 --version
```

---

### Node.js

Used for JavaScript runtime support.

```bash
node --version
```

Recommended:

```
Node.js 22.x+
```

---

### FFmpeg

Required for merging video/audio streams and metadata processing.

macOS

```bash
brew install ffmpeg
```

Ubuntu

```bash
sudo apt install ffmpeg
```

Windows

Download and add FFmpeg to PATH.

---

## 🚀 Installation

Clone this repository

```bash
git clone https://github.com/<yourname>/media-downloader-cli.git

cd media-downloader-cli
```

(Optional)

Create a virtual environment

```bash
python3 -m venv .venv

source .venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

You can open the project with:

* PyCharm
* VS Code
* Cursor
* Any Python IDE

---

## ⚡ Quick Start

Download a single URL

```bash
python3 main.py download "<URL>"
```

Batch download

```bash
python3 main.py batch urls.txt
```

View available formats

```bash
python3 main.py formats "<URL>"
```

View media information

```bash
python3 main.py info "<URL>"
```

---

## ⚙ Configuration

Set proxy

```bash
python3 main.py config --set proxy=http://127.0.0.1:7890
```

Limit maximum resolution

```bash
python3 main.py config --set max_height=1080
```

Enable subtitles

```bash
python3 main.py config --set write_subtitles=true subtitle_langs=zh-CN,en
```

---

## 📁 Project Structure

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

## 💡 Why this project exists

It started from a single Warning.

```
WARNING: Signature solving failed.
```

I just wanted to understand why it appeared.

Three days later, it became a reusable CLI tool.

---

## 🤝 Contributing

Issues and Pull Requests are welcome.

If you find a Warning, an Error or a compatibility issue, feel free to open an Issue.

---

## ⚠ Disclaimer

This project is intended for learning, research and personal workflow automation.

It does not provide, host or distribute any media content.

Users are responsible for complying with the Terms of Service of the platforms they access and the applicable laws in their jurisdiction.

---

## ⭐ Star History

If this project saved you a few hours of debugging,

please consider giving it a Star.

That little yellow star is probably easier to fix than the original Warning.
