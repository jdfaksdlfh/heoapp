# -*- coding: utf-8 -*-
"""Cấu hình chung cho CalcHub."""
from __future__ import annotations

import os
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
DEFAULT_DB_PATH = Path(
    os.environ.get('CALCHUB_DB', str(BASE_DIR / 'calchub.db'))
)
KATEX_VERSION = '0.16.11'
HOST = os.environ.get('HOST', '0.0.0.0')
PORT = int(os.environ.get('PORT', '7860'))
RELOAD = os.environ.get('CALCHUB_RELOAD', '0') == '1'
