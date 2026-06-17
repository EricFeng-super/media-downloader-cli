import os
import sys
import time
import shutil
import random
from pathlib import Path
from urllib.parse import urlparse, parse_qs

import yt_dlp

from config import get_download_dir

USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 14_4) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.4 Safari/605.1.15",
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64; rv:124.0) Gecko/20100101 Firefox/124.0",
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36",
]


def get_random_user_agent():
    return random.choice(USER_AGENTS)


def detect_js_runtime():
    for runtime in ["node", "deno", "quickjs", "qjs"]:
        path = shutil.which(runtime)
        if path:
            if runtime in ["quickjs", "qjs"]:
                return f"quickjs:{path}"
            return f"{runtime}:{path}"
    return None


_cached_available_targets = None


def check_curl_cffi_available():
    try:
        import curl_cffi
        return True
    except ImportError:
        return False


def get_available_impersonate_targets():
    global _cached_available_targets
    if _cached_available_targets is not None:
        return _cached_available_targets

    try:
        import yt_dlp
        ydl = yt_dlp.YoutubeDL({"quiet": True})
        handler = ydl._request_director.handlers.get("CurlCFFI")
        if handler is not None and hasattr(handler, "supported_targets"):
            targets = list(handler.supported_targets)
            ydl.close()
            _cached_available_targets = targets
            return targets
        ydl.close()
    except Exception:
        pass
    _cached_available_targets = []
    return []


def get_random_impersonate_target():
    targets = get_available_impersonate_targets()
    if not targets:
        return None
    return random.choice(targets)


def build_ytdlp_options(config, output_template=None, is_playlist=False):
    download_dir = get_download_dir(config)

    if output_template is None:
        if is_playlist:
            output_template = str(download_dir / "%(playlist_title)s" / "%(title)s [%(id)s].%(ext)s")
        else:
            output_template = str(download_dir / "%(title)s [%(id)s].%(ext)s")

    max_height = config.get("max_height", 2160)
    format_spec = (
        f"bestvideo[height<={max_height}][ext=mp4]+bestaudio[ext=m4a]/"
        f"bestvideo[height<={max_height}]+bestaudio/"
        f"best[height<={max_height}]/best"
    )

    ydl_opts = {
        "outtmpl": output_template,
        "format": format_spec,
        "merge_output_format": "mp4",
        "retries": config.get("retries", 10),
        "fragment_retries": config.get("fragment_retries", 10),
        "skip_unavailable_fragments": config.get("skip_unavailable_fragments", True),
        "concurrent_fragment_downloads": config.get("concurrent_fragment_downloads", 4),
        "noprogress": config.get("noprogress", False),
        "writethumbnail": config.get("write_thumbnail", True),
        "embedthumbnail": config.get("embed_thumbnail", True),
        "embedsubtitles": config.get("embed_subtitles", True),
        "embedmetadata": config.get("embed_metadata", True),
        "sleep_interval": config.get("sleep_interval", 2),
        "max_sleep_interval": config.get("max_sleep_interval", 5),
        "quiet": False,
        "no_warnings": False,
        "ignoreerrors": True,
        "continuedl": True,
        "nopart": False,
        "updatetime": True,
    }

    if config.get("write_subtitles"):
        ydl_opts["writesubtitles"] = True
        ydl_opts["subtitleslangs"] = config.get("subtitle_langs", ["en"])
        ydl_opts["writeautomaticsub"] = True

    if config.get("ratelimit"):
        ydl_opts["ratelimit"] = config["ratelimit"]

    if config.get("proxy"):
        ydl_opts["proxy"] = config["proxy"]

    if config.get("use_tor"):
        ydl_opts["proxy"] = "socks5://127.0.0.1:9150"

    if config.get("user_agent"):
        ydl_opts["user_agent"] = config["user_agent"]
    else:
        ydl_opts["user_agent"] = get_random_user_agent()

    if config.get("cookies_file"):
        cookies_path = Path(config["cookies_file"])
        if cookies_path.exists():
            ydl_opts["cookiefile"] = str(cookies_path)

    if config.get("ffmpeg_location"):
        ydl_opts["ffmpeg_location"] = config["ffmpeg_location"]

    if check_curl_cffi_available():
        from yt_dlp import ImpersonateTarget
        target = None
        config_target = config.get("impersonate_target")
        if config_target:
            try:
                target = ImpersonateTarget.from_str(config_target.lower())
            except Exception:
                target = None
        if target is None:
            target = get_random_impersonate_target()
        if target is not None:
            ydl_opts["impersonate"] = target
            print(f"[客户端] {target}")

    js_runtime = detect_js_runtime()
    if js_runtime:
        runtime_name, runtime_path = js_runtime.split(":", 1)
        ydl_opts["js_runtimes"] = {runtime_name: {"path": runtime_path}}
        ydl_opts["executables"] = {runtime_name: runtime_path}
        ydl_opts["remote_components"] = ["ejs:github"]

    ydl_opts["http_headers"] = {
        "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,*/*;q=0.8",
        "Accept-Language": "zh-CN,zh;q=0.9,en-US;q=0.8,en;q=0.7",
        "Accept-Encoding": "gzip, deflate, br",
        "DNT": "1",
        "Connection": "keep-alive",
        "Upgrade-Insecure-Requests": "1",
        "Sec-Fetch-Dest": "document",
        "Sec-Fetch-Mode": "navigate",
        "Sec-Fetch-Site": "none",
        "Sec-Fetch-User": "?1",
        "TE": "trailers",
    }

    return ydl_opts


def is_playlist_url(url):
    if "youtube.com" in url or "youtu.be" in url:
        parsed = urlparse(url)
        query = parse_qs(parsed.query)
        return "list" in query or "/playlist" in parsed.path
    return False


def get_video_info(url, config):
    ydl_opts = build_ytdlp_options(config)
    ydl_opts["quiet"] = True
    ydl_opts["skip_download"] = True

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        info = ydl.extract_info(url, download=False)
        return info


def download_single_video(url, config):
    print(f"\n{'=' * 60}")
    print(f"开始下载: {url}")
    print(f"{'=' * 60}\n")

    ydl_opts = build_ytdlp_options(config, is_playlist=False)

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=True)
            if info:
                title = info.get("title", "Unknown")
                print(f"\n[完成] {title}")
                return True
    except Exception as e:
        print(f"\n[错误] 下载失败: {e}")
        return False
    return False


def download_playlist(url, config):
    print(f"\n{'=' * 60}")
    print(f"检测到播放列表，开始批量下载...")
    print(f"{'=' * 60}\n")

    ydl_opts = build_ytdlp_options(config, is_playlist=True)
    ydl_opts["yes_playlist"] = True
    ydl_opts["noplaylist"] = False

    try:
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            ydl.download([url])
        print(f"\n[完成] 播放列表下载结束")
        return True
    except Exception as e:
        print(f"\n[错误] 播放列表下载失败: {e}")
        return False


def download_from_file(file_path, config):
    file_path = Path(file_path)
    if not file_path.exists():
        print(f"[错误] 文件不存在: {file_path}")
        return False

    urls = []
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if line and not line.startswith("#"):
                urls.append(line)

    if not urls:
        print("[警告] 文件中没有找到有效的 URL")
        return True

    print(f"\n从文件读取到 {len(urls)} 个 URL，开始批量下载...\n")

    success_count = 0
    for i, url in enumerate(urls, 1):
        print(f"\n[{i}/{len(urls)}] {url}")
        if is_playlist_url(url):
            ok = download_playlist(url, config)
        else:
            ok = download_single_video(url, config)
        if ok:
            success_count += 1
        if i < len(urls):
            sleep_time = random.uniform(
                config.get("sleep_interval", 2),
                config.get("max_sleep_interval", 5)
            )
            print(f"\n等待 {sleep_time:.1f} 秒后继续...")
            time.sleep(sleep_time)

    print(f"\n{'=' * 60}")
    print(f"[结果] 成功 {success_count}/{len(urls)} 个")
    print(f"{'=' * 60}\n")
    return success_count > 0


def list_formats(url, config):
    ydl_opts = build_ytdlp_options(config)
    ydl_opts["quiet"] = False
    ydl_opts["skip_download"] = True
    ydl_opts["listformats"] = True

    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
