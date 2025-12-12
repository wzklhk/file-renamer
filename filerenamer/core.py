#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Core audio metadata helpers using mutagen."""
from pathlib import Path
from typing import Dict, Optional

from .utils import fix_encoding

# Import mutagen lazily to avoid hard dependency during lightweight tests
_MUTAGEN_AVAILABLE = True
try:
    from mutagen import File as MutagenFile
except Exception:
    MutagenFile = None
    _MUTAGEN_AVAILABLE = False


def _extract_tag_value(tag_value) -> Optional[str]:
    if tag_value is None:
        return None
    # mutagen often returns lists or Frame objects; coerce to str
    try:
        if isinstance(tag_value, (list, tuple)) and tag_value:
            return str(tag_value[0])
        return str(tag_value)
    except Exception:
        return None


def get_audio_metadata(path) -> Dict[str, Optional[str]]:
    """Return a dict with 'title' and 'artist' extracted from file at path.

    If tag values are found, run them through `fix_encoding` to mitigate
    common metadata encoding problems.
    """
    p = Path(path)
    title = None
    artist = None

    if not p.exists():
        return {"title": None, "artist": None}

    audio = None
    if _MUTAGEN_AVAILABLE:
        try:
            audio = MutagenFile(str(p), easy=True)
        except Exception:
            audio = None

    if audio and getattr(audio, 'tags', None):
        # easy tags use 'title' and 'artist' keys
        title_val = audio.tags.get('title') or audio.tags.get('TIT2')
        artist_val = audio.tags.get('artist') or audio.tags.get('TPE1')
        title = _extract_tag_value(title_val)
        artist = _extract_tag_value(artist_val)

    if title:
        title = fix_encoding(title)
    if artist:
        artist = fix_encoding(artist)

    return {"title": title, "artist": artist}
