#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Command-line interface implementation for the filerenamer tool.

Adds support for saving/loading a configurable list of file extensions
so the tool only processes files matching those extensions.
"""
import argparse
from pathlib import Path
from typing import Iterable, List, Optional

from ..core import get_audio_metadata
from ..utils import sanitize_filename
from ..config import load_extensions, save_extensions


def _iter_files(
    path: Path, recursive: bool, allowed_exts: Optional[List[str]] = None
) -> Iterable[Path]:
    if path.is_file():
        if not allowed_exts or path.suffix.lower() in allowed_exts:
            yield path
        return
    if recursive:
        iterator = path.rglob("*")
    else:
        iterator = path.iterdir()

    for p in iterator:
        if not p.is_file():
            continue
        if allowed_exts and p.suffix.lower() not in allowed_exts:
            continue
        yield p


def main():
    parser = argparse.ArgumentParser(prog="audio_renamer", description="Audio file renamer")
    parser.add_argument("path", nargs="?", default=".", help="Path to folder or file")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--no-recursive", action="store_true")
    parser.add_argument("--verbose", action="store_true")
    parser.add_argument(
        "--set-exts", help="Comma-separated list of extensions to save to config (e.g. mp3,flac)."
    )
    parser.add_argument("--config", help="Path to extensions config file (JSON).")
    args = parser.parse_args()

    p = Path(args.path)

    # If user wants to set the extensions, write and exit
    if args.set_exts:
        raw = [x.strip() for x in args.set_exts.split(",") if x.strip()]
        saved = save_extensions(raw, config_path=Path(args.config) if args.config else None)
        print(f"Extensions saved to: {saved}")
        return

    # Load allowed extensions from config (if any). If empty, process all files.
    allowed_exts = load_extensions(config_path=Path(args.config) if args.config else None)

    files = list(_iter_files(p, recursive=not args.no_recursive, allowed_exts=allowed_exts or None))

    for f in files:
        meta = get_audio_metadata(f)
        title = meta.get("title") or "Unknown"
        artist = meta.get("artist") or "Unknown Artist"
        new_name = f"{sanitize_filename(title)} - {sanitize_filename(artist)}{f.suffix}"
        if args.verbose or args.dry_run:
            print(f"{f} -> {new_name}")
        if not args.dry_run:
            try:
                target = f.with_name(new_name)
                if not target.exists():
                    f.rename(target)
                else:
                    if args.verbose:
                        print(f"跳过, 目标已存在: {target}")
            except Exception as e:
                if args.verbose:
                    print(f"无法重命名 {f}: {e}")
