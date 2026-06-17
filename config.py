import json
import os
import sys
from pathlib import Path

PROJECT_DIR = Path(__file__).resolve().parent
LOCAL_CONFIG_DIR = PROJECT_DIR / "config"
LOCAL_CONFIG_FILE = LOCAL_CONFIG_DIR / "config.json"
LOCAL_DOWNLOAD_DIR = PROJECT_DIR / "downloads"

HOME_CONFIG_DIR = Path.home() / ".super_yt_downloader"
HOME_CONFIG_FILE = HOME_CONFIG_DIR / "config.json"

DEFAULT_CONFIG = {
    "download_dir": str(LOCAL_DOWNLOAD_DIR),
    "video_format": "bestvideo[ext=mp4]+bestaudio[ext=m4a]/best[ext=mp4]/best",
    "max_height": 2160,
    "prefer_free_formats": True,
    "write_subtitles": False,
    "subtitle_langs": ["zh-CN", "en"],
    "write_thumbnail": True,
    "embed_thumbnail": True,
    "embed_subtitles": True,
    "embed_metadata": True,
    "sleep_interval": 2,
    "max_sleep_interval": 5,
    "ratelimit": None,
    "retries": 10,
    "fragment_retries": 10,
    "skip_unavailable_fragments": True,
    "noprogress": False,
    "concurrent_fragment_downloads": 4,
    "proxy": None,
    "use_tor": False,
    "user_agent": None,
    "cookies_file": None,
    "concurrent_downloads": 4,
    "ffmpeg_location": None,
    "impersonate_target": None,
}


def _get_config_paths():
    return [
        (HOME_CONFIG_DIR, HOME_CONFIG_FILE),
        (LOCAL_CONFIG_DIR, LOCAL_CONFIG_FILE),
    ]


def _get_active_config_location():
    for dir_path, file_path in _get_config_paths():
        try:
            dir_path.mkdir(parents=True, exist_ok=True)
            test_file = dir_path / ".write_test"
            test_file.touch()
            test_file.unlink()
            return dir_path, file_path
        except (PermissionError, OSError):
            continue
    return LOCAL_CONFIG_DIR, LOCAL_CONFIG_FILE


def get_config_file():
    for _, file_path in _get_config_paths():
        if file_path.exists():
            return file_path
    _, file_path = _get_active_config_location()
    return file_path


def load_config():
    config_file = get_config_file()
    if config_file.exists():
        try:
            with open(config_file, "r", encoding="utf-8") as f:
                user_config = json.load(f)
            config = DEFAULT_CONFIG.copy()
            config.update(user_config)
            return config
        except (json.JSONDecodeError, OSError):
            pass
    save_config(DEFAULT_CONFIG)
    return DEFAULT_CONFIG.copy()


def save_config(config):
    config_file = get_config_file()
    try:
        config_file.parent.mkdir(parents=True, exist_ok=True)
        with open(config_file, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=2, ensure_ascii=False)
    except (PermissionError, OSError):
        with open(LOCAL_CONFIG_FILE, "w", encoding="utf-8") as f:
            json.dump(config, f, indent=2, ensure_ascii=False)


def get_config_location():
    return str(get_config_file())


def get_download_dir(config):
    download_dir = Path(config["download_dir"])
    try:
        download_dir.mkdir(parents=True, exist_ok=True)
    except (PermissionError, OSError):
        download_dir = LOCAL_DOWNLOAD_DIR
        download_dir.mkdir(parents=True, exist_ok=True)
    return download_dir
