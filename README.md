# CalcHub — Sổ tay Giải tích Đại học

Ứng dụng web NiceGUI đã được tách thành các module gọn gàng để dễ bảo trì và mở rộng.

## Cấu trúc thư mục

```text
calchub/
├── main.py              # Điểm khởi chạy ứng dụng
├── config.py            # Cấu hình (DB path, KaTeX version, Host/Port)
├── requirements.txt     # Thư viện phụ thuộc (nicegui)
├── data/
│   ├── chapters.py      # 6 chương, mục con & KEYWORD_CHIPS
│   ├── seed_formulas.py # Hàm F() và dữ liệu SEED_FORMULAS
│   └── catalog.py       # Tìm kiếm không dấu, gợi ý & gộp dữ liệu
├── core/
│   ├── storage.py       # SQLite storage (tiến độ, bookmark, custom)
│   └── review.py        # Logic Flashcard deck & QuizSession
└── ui/
    ├── assets.py        # Fonts, KaTeX, CSS dark theme
    ├── components.py    # Navbar, render LaTeX, card, detail panel
    └── pages/           # Các trang theo từng route
        ├── landing.py   # /
        ├── library.py   # /library
        ├── saved.py     # /saved
        ├── flashcard.py # /review/flashcard
        ├── quiz.py      # /review/quiz
        └── admin.py     # /admin
```

## Cách chạy

```bash
pip install -r requirements.txt
python main.py
```

Mở trình duyệt tại `http://localhost:7860`.
