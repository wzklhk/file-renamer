#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Simple CLI entry module kept for backwards compatibility.

This module exposes a `main()` function so the top-level script can
import `filerenamer.cli.main` for launching the tool.
"""
from .cli_main import main  # re-export from detailed implementation
