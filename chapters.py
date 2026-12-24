# -*- coding: utf-8 -*-
"""Chương trình học (6 chương Giải tích) & các từ khoá nổi bật."""
from __future__ import annotations

from typing import Any

CHAPTERS: list[dict[str, Any]] = [
    {
        'id': 'c1-gioi-han', 'slug': 'c1-gioi-han',
        'name': 'Chương 1 · Giới hạn & Hàm số liên tục', 'icon': '∞', 'order': 1,
        'chapters': [
            {'id': 'c1-day-so', 'name': 'Giới hạn dãy số', 'order': 1},
            {'id': 'c1-ham-so', 'name': 'Giới hạn hàm số', 'order': 2},
            {'id': 'c1-vo-cung-be', 'name': 'Vô cùng bé & ngắt bậc', 'order': 3},
            {'id': 'c1-lien-tuc', 'name': 'Hàm số liên tục', 'order': 4},
            {'id': 'c1-lhopital', 'name': "Quy tắc L'Hôpital", 'order': 5},
        ],
    },
    {
        'id': 'c2-dao-ham', 'slug': 'c2-dao-ham',
        'name': 'Chương 2 · Đạo hàm & Vi phân', 'icon': '∂', 'order': 2,
        'chapters': [
            {'id': 'c2-dinh-nghia', 'name': 'Định nghĩa & quy tắc đạo hàm', 'order': 1},
            {'id': 'c2-co-ban', 'name': 'Bảng đạo hàm cơ bản', 'order': 2},
            {'id': 'c2-cap-cao', 'name': 'Đạo hàm cấp cao & vi phân', 'order': 3},
            {'id': 'c2-trung-binh', 'name': 'Các định lý giá trị trung bình', 'order': 4},
            {'id': 'c2-ung-dung', 'name': 'Ứng dụng đạo hàm', 'order': 5},
        ],
    },
    {
        'id': 'c3-tich-phan', 'slug': 'c3-tich-phan',
        'name': 'Chương 3 · Tích phân một biến', 'icon': '∫', 'order': 3,
        'chapters': [
            {'id': 'c3-nguyen-ham', 'name': 'Nguyên hàm & bảng cơ bản', 'order': 1},
            {'id': 'c3-phuong-phap', 'name': 'Đổi biến & từng phần', 'order': 2},
            {'id': 'c3-xac-dinh', 'name': 'Tích phân xác định', 'order': 3},
            {'id': 'c3-ung-dung', 'name': 'Ứng dụng hình học', 'order': 4},
            {'id': 'c3-suy-rong', 'name': 'Tích phân suy rộng', 'order': 5},
        ],
    },
    {
        'id': 'c4-chuoi', 'slug': 'c4-chuoi',
        'name': 'Chương 4 · Chuỗi số & Chuỗi lũy thừa', 'icon': 'Σ', 'order': 4,
        'chapters': [
            {'id': 'c4-chuoi-so', 'name': 'Chuỗi số & sự hội tụ', 'order': 1},
            {'id': 'c4-tieu-chuan', 'name': 'Tiêu chuẩn hội tụ', 'order': 2},
            {'id': 'c4-luy-thua', 'name': 'Chuỗi lũy thừa', 'order': 3},
            {'id': 'c4-taylor', 'name': 'Taylor & Maclaurin', 'order': 4},
        ],
    },
    {
        'id': 'c5-ham-nhieu-bien', 'slug': 'c5-ham-nhieu-bien',
        'name': 'Chương 5 · Giải tích hàm nhiều biến', 'icon': '∇', 'order': 5,
        'chapters': [
            {'id': 'c5-dao-ham-rieng', 'name': 'Đạo hàm riêng & vi phân toàn phần', 'order': 1},
            {'id': 'c5-cuc-tri', 'name': 'Cực trị & nhân tử Lagrange', 'order': 2},
            {'id': 'c5-tich-phan-boi', 'name': 'Tích phân bội & đổi biến', 'order': 3},
            {'id': 'c5-truong-vector', 'name': 'Trường vector & các định lý', 'order': 4},
        ],
    },
    {
        'id': 'c6-ptvp', 'slug': 'c6-ptvp',
        'name': 'Chương 6 · Phương trình vi phân', 'icon': 'ⅆ', 'order': 6,
        'chapters': [
            {'id': 'c6-cap-1', 'name': 'PTVP cấp một', 'order': 1},
            {'id': 'c6-cap-2', 'name': 'PTVP cấp hai & hệ PTVP', 'order': 2},
            {'id': 'c6-ung-dung', 'name': 'Ứng dụng PTVP', 'order': 3},
        ],
    },
]

CHAPTER_BY_ID: dict[str, dict[str, Any]] = {c['id']: c for c in CHAPTERS}
SECTION_BY_ID: dict[str, tuple[dict[str, Any], dict[str, Any]]] = {
    sec['id']: (chapter, sec)
    for chapter in CHAPTERS
    for sec in chapter['chapters']
}

KEYWORD_CHIPS: list[str] = [
    "L'Hôpital", 'Vô cùng bé', 'Taylor', 'Maclaurin', 'Tích phân từng phần',
    'Newton-Leibniz', "D'Alembert", 'Gradient', 'Lagrange', 'Tọa độ cực',
    'Đổi biến', 'Green',
]


