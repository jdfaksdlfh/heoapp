# -*- coding: utf-8 -*-
"""Trang kho lưu trữ cá nhân (/saved)."""
from __future__ import annotations

from typing import Any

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
    from data.catalog import (
        chapter_short_name,
        get_catalog,
        normalize_ascii,
        section_name,
        sort_formulas,
    )
except ModuleNotFoundError:
    from catalog import (
        chapter_short_name,
        get_catalog,
        normalize_ascii,
        section_name,
        sort_formulas,
    )

try:
    from data.chapters import CHAPTER_BY_ID
except ModuleNotFoundError:
    from chapters import CHAPTER_BY_ID

try:
    from ui.assets import inject_assets, set_body_scroll
except ModuleNotFoundError:
    from assets import inject_assets, set_body_scroll

try:
    from ui.components import add_button, go, navbar, query_params, render_latex
except ModuleNotFoundError:
    from components import add_button, go, navbar, query_params, render_latex
@ui.page('/saved')
def saved_page() -> None:
    inject_assets()
    set_body_scroll(True)
    navbar('saved')
    storage = get_storage()
    all_formulas = sort_formulas(get_catalog(storage))
    by_id = {f['id']: f for f in all_formulas}

    state: dict[str, Any] = {'tab': 'favorites'}

    TABS = [
        ('favorites', '★ Đã lưu', 'Công thức đã lưu (Bookmark)', '#FBBF24'),
        ('weak', '⚠ Cần ôn lại', 'Công thức cần nhớ (Cần ôn lại)', '#FB923C'),
        ('mastered', '✓ Đã thuộc vững', 'Công thức đã thuộc vững', '#4ADE80'),
    ]

    def ids_for(tab: str) -> set[str]:
        if tab == 'favorites':
            return set(storage.favorites())
        if tab == 'weak':
            return storage.weak_ids()
        return storage.mastered_ids()

    with ui.element('div').classes('w-full px-6 py-7').style('min-height:calc(100vh - 64px)'):
        with ui.element('div').classes('w-full max-w-7xl mx-auto flex flex-col gap-4'):
            with ui.element('div').classes('flex items-end justify-between gap-4 flex-wrap'):
                with ui.element('div'):
                    ui.label('Kho lưu trữ cá nhân').classes(
                        'text-2xl font-bold tracking-tight'
                    ).style('color:#F1F5F9')
                    ui.label(
                        'Quản lý riêng công thức đã lưu ★, cần ôn lại và đã thuộc vững — '
                        'chuyển thẳng sang Flashcard hoặc Quiz trên đúng danh sách này.'
                    ).classes('mt-1 text-[12px]').style('color:#64748B')

            @ui.refreshable
            def tabs_row() -> None:
                with ui.element('div').classes('flex items-center gap-2 flex-wrap'):
                    for key, label, _title, color in TABS:
                        count = len(ids_for(key))
                        active = state['tab'] == key
                        add_button(
                            f'{label} ({count})',
                            lambda _, k=key: set_tab(k),
                            style=(
                                f'color:{color if active else "#94A3B8"};'
                                f'border:1px solid {("rgba(34,211,238,.45)" if active else "rgba(255,255,255,.12)")};'
                                f'background:{("rgba(34,211,238,.10)" if active else "rgba(255,255,255,.02)")};'
                                'border-radius:9px;height:34px;padding:0 14px'
                            ),
                            props='flat no-caps dense',
                            classes='text-[12.5px]',
                        )

            def set_tab(key: str) -> None:
                state['tab'] = key
                tabs_row.refresh()
                content.refresh()

            tabs_row()

            @ui.refreshable
            def content() -> None:
                tab = state['tab']
                title = next((t[2] for t in TABS if t[0] == tab), '')
                ids = ids_for(tab)
                formulas = [by_id[fid] for fid in sorted(
                    ids & set(by_id), key=lambda i: normalize_ascii(by_id[i]['name'])
                )] if ids else []

                with ui.element('div').classes('flex items-center justify-between gap-3 flex-wrap'):
                    with ui.element('div'):
                        ui.label(title).classes('text-[16px] font-bold').style('color:#E6EDF7')
                        ui.label(f'{len(formulas)} công thức').classes('mt-0.5 text-[11.5px]').style(
                            'color:#64748B'
                        )
                    if formulas:
                        with ui.element('div').classes('flex items-center gap-2'):
                            add_button(
                                '🃏 Ôn Flashcard danh sách này',
                                lambda: go(f'/review/flashcard?scope={tab}'),
                                style='background:#22D3EE;color:#04121A;border-radius:9px;height:34px;'
                                      'padding:0 14px',
                                classes='text-[12px] font-semibold',
                            )
                            add_button(
                                '🎯 Làm Quiz trên danh sách này',
                                lambda: go(f'/review/quiz?scope={tab}'),
                                style='background:#FB923C;color:#1A0B02;border-radius:9px;height:34px;'
                                      'padding:0 14px',
                                classes='text-[12px] font-semibold',
                            )

                if not formulas:
                    with ui.element('div').classes('ch-card p-8 mt-2 text-center'):
                        ui.label('Danh sách này đang trống.').classes('text-[14px]').style(
                            'color:#94A3B8'
                        )
                        ui.label(
                            'Hãy bấm ★ để lưu công thức, hoặc tự đánh giá 1/2/3 trong phần chi tiết '
                            'công thức để đưa vào Cần ôn lại / Đã thuộc vững.'
                        ).classes('mt-2 text-[12px]').style('color:#64748B')
                    return

                with ui.element('div').classes('grid grid-cols-1 lg:grid-cols-2 gap-3 mt-1'):
                    for formula in formulas:
                        with ui.element('div').classes('ch-card ch-card-hover p-4 flex flex-col gap-2'):
                            with ui.element('div').classes(
                                'flex items-center justify-between gap-2'
                            ):
                                ui.label(
                                    f"{CHAPTER_BY_ID.get(formula['topicId'], {}).get('icon', '')} "
                                    f"{chapter_short_name(formula['topicId'])} · "
                                    f"{section_name(formula['chapterId'])}"
                                ).classes('text-[10px] uppercase tracking-[0.10em] truncate').style(
                                    'color:#64748B'
                                )
                                progress = storage.get_progress(formula['id'])
                                with ui.element('div').classes('flex items-center gap-1 shrink-0'):
                                    if progress and progress.get('weak'):
                                        ui.label('Cần ôn').classes('ch-chip').style(
                                            'color:#FB923C;border-color:rgba(251,146,60,.35)'
                                        )
                                    if progress and progress.get('mastered'):
                                        ui.label('Đã thuộc').classes('ch-chip').style(
                                            'color:#4ADE80;border-color:rgba(74,222,128,.35)'
                                        )
                                    if storage.is_favorite(formula['id']):
                                        ui.label('★').style('color:#FBBF24;font-size:12px')
                            ui.label(formula['name']).classes(
                                'text-[13.5px] font-semibold leading-snug'
                            ).style('color:#E6EDF7')
                            with ui.element('div').classes(
                                'overflow-x-auto ch-scroll w-full min-w-0'
                            ):
                                with ui.element('div').style('min-width:max-content;color:#94A3B8'):
                                    render_latex(formula['latex'])
                            with ui.element('div').classes('flex items-center gap-2 mt-1'):
                                add_button(
                                    'Xem chi tiết →',
                                    lambda _, fid=formula['id']: go(f'/library?formula={fid}'),
                                    style='color:#67E8F9;border:1px solid rgba(34,211,238,.32);'
                                          'border-radius:8px',
                                    props='flat no-caps dense',
                                    classes='text-[11.5px]',
                                )
                                add_button(
                                    '★ Bỏ lưu' if formula['id'] in set(storage.favorites())
                                    else '☆ Lưu',
                                    lambda _, fid=formula['id']: (
                                        storage.toggle_favorite(fid),
                                        ui.notify('Đã cập nhật danh sách đã lưu', type='positive'),
                                        tabs_row.refresh(),
                                        content.refresh(),
                                    ),
                                    style='color:#FBBF24', props='flat no-caps dense',
                                    classes='text-[11.5px]',
                                )

            with ui.element('div'):
                content()

