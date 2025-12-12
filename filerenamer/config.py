#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Configuration helpers for extension list persistence."""
import json
from pathlib import Path
from typing import List, Optional


def _normalize_ext(ext: str) -> str:
    e = ext.strip().lower()
    if not e:
        return ""
    if not e.startswith("."):
        e = "." + e
    return e


def default_config_path() -> Path:
    return Path.cwd() / "extensions.json"


def load_extensions(config_path: Optional[Path] = None) -> List[str]:
    """Load extensions list from JSON config file. Returns normalized list.

    If config file does not exist or is invalid, returns an empty list.
    """
    path = Path(config_path) if config_path else default_config_path()
    if not path.exists():
        return []
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        exts = data.get("extensions") if isinstance(data, dict) else None
        if not isinstance(exts, list):
            return []
        return [_normalize_ext(str(x)) for x in exts if str(x).strip()]
    except Exception:
        return []


def save_extensions(exts: List[str], config_path: Optional[Path] = None) -> Path:
    """Save a list of extensions to the config file and return the path used."""
    path = Path(config_path) if config_path else default_config_path()
    norm = [_normalize_ext(e) for e in exts if e and str(e).strip()]
    data = {"extensions": norm}
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False), encoding="utf-8")
    return path
