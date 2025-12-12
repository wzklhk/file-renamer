#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Utility helpers: encoding fixes and filename sanitization."""
import re
from typing import Optional

_ILLEGAL_FILENAME_CHARS = r'[<>:"/\\|?*\x00-\x1f]'

def fix_encoding(text: Optional[str]) -> Optional[str]:
    """Attempt to fix common mojibake/encoding issues in metadata strings.

    This function tries a few common re-encode/decode heuristics and
    returns the first variant that looks reasonable. It's conservative and
    falls back to the original string on failure.
    """
    if not text:
        return text

    # If the string is already mostly printable, return it quickly
    try:
        if all(ord(c) < 128 for c in text):
            return text
    except Exception:
        pass

    candidates = []
    # try interpreting the bytes as latin1 then decoding as utf-8
    try:
        candidates.append(text.encode('latin1').decode('utf-8'))
    except Exception:
        pass

    # try cp1252 -> utf-8
    try:
        candidates.append(text.encode('cp1252').decode('utf-8'))
    except Exception:
        pass

    # try the reverse (utf-8 bytes interpreted as latin1)
    try:
        candidates.append(text.encode('utf-8').decode('latin1'))
    except Exception:
        pass

    # return the first candidate which changes the string
    for cand in candidates:
        if cand and cand != text:
            return cand

    # nothing helped, return original
    return text


def sanitize_filename(name: Optional[str]) -> str:
    """Remove illegal filesystem characters and trim whitespace/periods."""
    if not name:
        return ""
    cleaned = re.sub(_ILLEGAL_FILENAME_CHARS, '', name)
    cleaned = cleaned.strip().strip('.')
    return cleaned
