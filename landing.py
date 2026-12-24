# -*- coding: utf-8 -*-
"""Trang chủ (/)."""
from __future__ import annotations

from urllib.parse import quote

from nicegui import ui

try:
    from core.storage import get_storage
except ModuleNotFoundError:
    from storage import Storage

    _storage_instance = None

    def get_storage():
        global _storage_instance
        if _storage_instance is None:
            _storage_instance = Storage()
        return _storage_instance

try:
    from data.catalog import get_catalog
except ModuleNotFoundError:
    from catalog import get_catalog

try:
    from data.chapters import CHAPTERS, KEYWORD_CHIPS
except ModuleNotFoundError:
    from chapters import CHAPTERS, KEYWORD_CHIPS

try:
    from ui.assets import inject_assets
except ModuleNotFoundError:
    from assets import inject_assets

try:
    from ui.components import add_button, go, navbar
except ModuleNotFoundError:
    from components import add_button, go, navbar

@ui.page('/')
def landing_page() -> None:
    inject_assets()
    navbar('')
    storage = get_storage()
    formulas = get_catalog(storage)

    with ui.element('div').classes('flex w-full flex-col items-center gap-9 px-6 py-14').style(
        'min-height:calc(100vh - 64px);'
        'background:radial-gradient(900px 420px at 50% -10%, rgba(34,211,238,.13), transparent 70%),'
        'radial-gradient(700px 380px at 85% 110%, rgba(251,146,60,.08), transparent 70%);'
    ):
        with ui.element('div').classes('flex max-w-3xl flex-col items-center gap-4 text-center'):
            ui.label('∫ Sổ tay Giải tích Đại học').classes(
                'text-[11px] font-semibold uppercase tracking-[0.28em]'
            ).style('color:#22D3EE')
            ui.label('Tra cứu nhanh. Hiểu sâu. Nhớ lâu.').classes(
                'text-4xl md:text-5xl font-extrabold tracking-tight'
            ).style('color:#F1F5F9')
            ui.label(
                'Toàn bộ Giải tích Đại học chia thành 6 chương — công thức cốt lõi, giải thích ký hiệu, '
                'điều kiện áp dụng và ví dụ giải từng bước. Gõ không dấu vẫn tìm ra, kèm Flashcard và Quiz.'
            ).classes('max-w-2xl text-[15px] leading-relaxed').style('color:#94A3B8')

            with ui.element('div').classes('mt-2 flex items-center gap-3 flex-wrap justify-center'):
                add_button(
                    'Bắt đầu tra cứu ngay',
                    lambda: go('/library'),
                    style='background:linear-gradient(135deg,#22D3EE,#67E8F9);color:#04121A;'
                          'border-radius:12px;height:46px;padding:0 26px;font-weight:600',
                    classes='text-[14px]',
                )
                add_button(
                    'Ôn tập Flashcard',
                    lambda: go('/review/flashcard'),
                    style='color:#E6EDF7;border:1px solid rgba(255,255,255,.18);border-radius:12px;'
                          'height:46px;padding:0 22px',
                    classes='text-[14px]',
                    props='flat no-caps',
                )

        with ui.element('div').classes('flex w-full max-w-4xl items-stretch justify-center gap-4 flex-wrap'):
            for value, label, accent in [
                (str(len(formulas)), 'công thức chuẩn', '#22D3EE'),
                ('6', 'chương Giải tích', '#FB923C'),
                ('∞', 'ví dụ giải từng bước', '#A78BFA'),
            ]:
                with ui.element('div').classes('ch-card flex-1 min-w-[150px] px-6 py-5 text-center'):
                    ui.label(value).classes('text-3xl font-extrabold').style(f'color:{accent}')
                    ui.label(label).classes('mt-1 text-[12px] uppercase tracking-wider').style(
                        'color:#64748B'
                    )

        with ui.element('div').classes('w-full max-w-4xl flex flex-col gap-2.5'):
            ui.label('TỪ KHOÁ NỔI BẬT').classes(
                'text-[10px] font-semibold uppercase tracking-[0.16em]'
            ).style('color:#64748B')
            with ui.element('div').classes('flex flex-wrap items-center justify-center gap-2.5'):
                for chip in KEYWORD_CHIPS:
                    ui.label(chip).classes('ch-kw').on(
                        'click', lambda _, q=chip: go(f'/library?q={quote(q)}')
                    )

        with ui.element('div').classes('grid w-full max-w-5xl grid-cols-1 md:grid-cols-2 gap-3'):
            for chapter in CHAPTERS:
                count = sum(1 for f in formulas if f['topicId'] == chapter['id'])
                with ui.element('div').classes(
                    'ch-card ch-card-hover p-4 cursor-pointer flex items-start gap-3'
                ).on('click', lambda _, tid=chapter['id']: go(f'/library?topic={tid}')):
                    ui.label(chapter['icon']).classes('text-2xl').style('color:#22D3EE')
                    with ui.element('div').classes('flex-1 min-w-0'):
                        ui.label(chapter['name']).classes('text-[13.5px] font-semibold').style(
                            'color:#E6EDF7'
                        )
                        ui.label(' · '.join(s['name'] for s in chapter['chapters'])).classes(
                            'mt-1 text-[11px] leading-relaxed'
                        ).style('color:#64748B')
                    ui.label(f'{count}').classes('text-[12px] font-bold shrink-0').style(
                        'color:#475569'
                    )

        ui.label(
            'Phím tắt: Space lật thẻ · 1/2/3 đánh giá · 1–4 chọn đáp án · Enter xác nhận · Esc thoát'
        ).classes('text-[12px]').style('color:#475569')

