#!/usr/bin/env python3
import sys
import argparse
import json

from config import load_config, save_config, get_download_dir, DEFAULT_CONFIG
from downloader import (
    download_single_video,
    download_playlist,
    download_from_file,
    list_formats,
    is_playlist_url,
)


def print_banner():
    banner = r"""
   _____  _    _ ______  _____ ______    ______ _____  _    _ _    _ _____ 
  / ____|| |  | |  ____|/ ____|  ____|  |  ____|  __ \| |  | | |  | |  __ \
 | (___  | |  | | |__  | (___ | |__     | |__  | |__) | |  | | |  | | |__) |
  \___ \ | |  | |  __|  \___ \|  __|    |  __| |  _  /| |  | | |  | |  _  /
  ____) || |__| | |____ ____) | |____   | |____| | \ \| |__| | |__| | | \ \
 |_____/  \____/|______|_____/|______|  |______|_|  \_\\____/ \____/|_|  \_\
                                                                            
                     [ YouTube 超级下载器 - v1.0 ]
    """
    print(banner)


def cmd_download(args, config):
    url = args.url
    if args.playlist or is_playlist_url(url):
        return download_playlist(url, config)
    return download_single_video(url, config)


def cmd_batch(args, config):
    return download_from_file(args.file, config)


def cmd_formats(args, config):
    list_formats(args.url, config)
    return True


def cmd_config(args, config):
    if args.show:
        print(json.dumps(config, indent=2, ensure_ascii=False))
        return True

    if args.set:
        for item in args.set:
            if "=" in item:
                key, value = item.split("=", 1)
                key = key.strip()
                value = value.strip()
                if key in DEFAULT_CONFIG:
                    default_val = DEFAULT_CONFIG[key]
                    if isinstance(default_val, bool):
                        config[key] = value.lower() in ("true", "1", "yes", "on")
                    elif isinstance(default_val, int):
                        try:
                            config[key] = int(value) if value != "None" else None
                        except ValueError:
                            config[key] = None
                    elif isinstance(default_val, list):
                        config[key] = [v.strip() for v in value.split(",")]
                    else:
                        config[key] = value if value != "None" else None
                    print(f"[OK] {key} = {config[key]}")
                else:
                    print(f"[警告] 未知配置项: {key}")
        save_config(config)
        return True

    if args.reset:
        save_config(DEFAULT_CONFIG)
        print("[OK] 配置已重置为默认值")
        return True

    print(f"\n下载目录: {get_download_dir(config)}")
    print(f"最高清晰度: {config.get('max_height')}p")
    print(f"代理: {config.get('proxy') or '未设置'}")
    print(f"\n使用 'main.py config --set key=value' 修改配置")
    print(f"使用 'main.py config --show' 查看完整配置")
    return True


def cmd_info(args, config):
    from downloader import get_video_info
    info = get_video_info(args.url, config)
    if info:
        print(f"\n标题: {info.get('title', 'N/A')}")
        print(f"时长: {info.get('duration_string', 'N/A')}")
        print(f"上传者: {info.get('uploader', 'N/A')}")
        print(f"ID: {info.get('id', 'N/A')}")
        print(f"观看数: {info.get('view_count', 'N/A')}")
        if "formats" in info:
            print(f"\n可用清晰度:")
            seen = set()
            for fmt in info["formats"]:
                h = fmt.get("height")
                if h and h not in seen:
                    seen.add(h)
                    print(f"  - {h}p  {'(视频+音频)' if fmt.get('acodec') != 'none' else '(仅视频)'}")
    return True


def main():
    parser = argparse.ArgumentParser(
        description="Super YouTube Downloader - 强大的 YouTube 视频下载工具",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    p_download = subparsers.add_parser("download", aliases=["d"], help="下载单个视频或播放列表")
    p_download.add_argument("url", help="视频或播放列表 URL")
    p_download.add_argument("--playlist", action="store_true", help="强制作为播放列表处理")

    p_batch = subparsers.add_parser("batch", aliases=["b"], help="从文本文件批量下载")
    p_batch.add_argument("file", help="包含 URL 列表的文本文件（每行一个）")

    p_formats = subparsers.add_parser("formats", aliases=["f"], help="列出视频的可用格式")
    p_formats.add_argument("url", help="视频 URL")

    p_info = subparsers.add_parser("info", aliases=["i"], help="显示视频信息")
    p_info.add_argument("url", help="视频 URL")

    p_config = subparsers.add_parser("config", aliases=["c"], help="管理配置")
    p_config.add_argument("--show", action="store_true", help="显示完整配置")
    p_config.add_argument("--set", nargs="+", metavar="KEY=VALUE", help="设置配置项")
    p_config.add_argument("--reset", action="store_true", help="重置为默认配置")

    args = parser.parse_args()

    if not args.command:
        print_banner()
        parser.print_help()
        sys.exit(1)

    config = load_config()

    commands = {
        "download": cmd_download,
        "d": cmd_download,
        "batch": cmd_batch,
        "b": cmd_batch,
        "formats": cmd_formats,
        "f": cmd_formats,
        "info": cmd_info,
        "i": cmd_info,
        "config": cmd_config,
        "c": cmd_config,
    }

    handler = commands.get(args.command)
    if handler:
        success = handler(args, config)
        sys.exit(0 if success else 1)
    else:
        parser.print_help()
        sys.exit(1)


if __name__ == "__main__":
    main()
