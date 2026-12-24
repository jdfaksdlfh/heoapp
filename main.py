# -*- coding: utf-8 -*-
"""CalcHub — Sổ tay Giải tích Đại học (Modular NiceGUI App).

Chạy ứng dụng:
    pip install -r requirements.txt
    python main.py
"""
from __future__ import annotations

from nicegui import ui

from config import HOST, PORT, RELOAD

# Import các module trang để NiceGUI đăng ký route @ui.page(...)
import admin  # noqa: F401
import flashcard  # noqa: F401
import landing  # noqa: F401
import library  # noqa: F401
import quiz  # noqa: F401
import saved  # noqa: F401
from ui.pages import (  # noqa: F401
    admin,
    flashcard,
    landing,
    library,
    quiz,
    saved,
)


def main() -> None:
    ui.run(
        host=HOST,
        port=PORT,
        title='CalcHub — Sổ tay Giải tích Đại học',
        dark=True,
        reload=RELOAD,
        show=False,
        favicon='∫',
    )


if __name__ in {'__main__', '__mp_main__'}:
    main()
