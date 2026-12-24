# -*- coding: utf-8 -*-
"""Trang ôn tập Flashcard (/review/flashcard)."""
from __future__ import annotations

from typing import Any
from urllib.parse import quote

from nicegui import ui

try:
    from core.review import build_deck
except ModuleNotFoundError:
    from review import build_deck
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
    from data.catalog import chapter_short_name, get_catalog, section_name
except ModuleNotFoundError:
    from catalog import chapter_short_name, get_catalog, section_name
from data.chapters import CHAPTERS, CHAPTER_BY_ID
from ui.assets import inject_assets, set_body_scroll
try:
    from data.chapters import CHAPTERS, CHAPTER_BY_ID
except ModuleNotFoundError:
    from chapters import CHAPTERS, CHAPTER_BY_ID

try:
    from ui.assets import inject_assets, set_body_scroll
except ModuleNotFoundError:
    from assets import inject_assets, set_body_scroll

try:
    from ui.components import (
        add_button,
        go,
        navbar,
        query_params,
        render_latex,
        render_rich_math,
    )
except ModuleNotFoundError:
    from components import (
        add_button,
        go,
        navbar,
        query_params,
        render_latex,
        render_rich_math,
    )
@ui.page('/review/flashcard')
def flashcard_page() -> None:
    inject_assets()
    set_body_scroll(False)
    navbar('flashcard')
    storage = get_storage()
    formulas = get_catalog(storage)
    params = query_params()

    scope_options: dict[str, str] = {'all': 'Tất cả công thức'}
    for chapter in CHAPTERS:
        scope_options[chapter['id']] = f"{chapter['icon']} {chapter['name']}".strip()
    scope_options['weak'] = '⚠ Cần ôn lại'
    scope_options['favorites'] = '★ Đã lưu'
    scope_options['mastered'] = '✓ Đã thuộc vững'

    initial_scope = params.get('scope', 'all')
    if initial_scope not in scope_options:
        initial_scope = 'all'

    state: dict[str, Any] = {
        'scope': initial_scope,
        'deck': [],
        'index': 0,
        'flipped': False,
        'ratings': {'know': 0, 'unsure': 0, 'forgot': 0},
    }

    def blur_active() -> None:
        try:
            ui.run_javascript('document.activeElement && document.activeElement.blur()')
        except Exception:
            pass

    def rebuild(scope: str | None = None) -> None:
        blur_active()
        if scope:
            state['scope'] = scope
        state['deck'] = build_deck(
            formulas, state['scope'],
            progress=storage.all_progress(),
            favorites=storage.favorites(),
            do_shuffle=True,
        )
        state['index'] = 0
        state['flipped'] = False
        state['ratings'] = {'know': 0, 'unsure': 0, 'forgot': 0}
        hud.refresh()
        stage.refresh()

    def current() -> dict[str, Any] | None:
        deck = state['deck']
        if not deck or state['index'] >= len(deck):
            return None
        return deck[state['index']]

    def flip() -> None:
        if state['index'] >= len(state['deck']):
            return
        state['flipped'] = not state['flipped']
        stage.refresh()

    def move(delta: int) -> None:
        new_index = state['index'] + delta
        if 0 <= new_index < len(state['deck']):
            state['index'] = new_index
            state['flipped'] = False
            hud.refresh()
            stage.refresh()

    def rate(rating: str, label: str) -> None:
        blur_active()
        formula = current()
        if formula is None or not state['flipped']:
            ui.notify('Lật thẻ trước rồi hãy đánh giá.', type='warning')
            return
        storage.record_rating(formula['id'], rating)
        state['ratings'][rating] = state['ratings'].get(rating, 0) + 1
        ui.notify(f'Đã ghi nhận: {label}', timeout=700)
        if state['index'] + 1 < len(state['deck']):
            state['index'] += 1
            state['flipped'] = False
        else:
            state['index'] = len(state['deck'])
            state['flipped'] = False
        hud.refresh()
        stage.refresh()

    def handle_key(event) -> None:
        if event.action.keyup:
            return
        key = event.key
        if key.escape:
            go('/library')
        elif key.space or key.arrow_right:
            flip()
        elif key.arrow_left:
            move(-1)
        elif key.number in (1, 2, 3):
            rate(
                {1: 'know', 2: 'unsure', 3: 'forgot'}[key.number],
                {1: 'Biết', 2: 'Không chắc', 3: 'Quên'}[key.number],
            )

    with ui.element('div').classes('w-full flex flex-col items-center px-6 py-8').style(
        'min-height:calc(100vh - 64px);'
        'background:radial-gradient(900px 400px at 50% -10%, rgba(34,211,238,.09), transparent 70%);'
    ):
        with ui.element('div').classes('w-full max-w-3xl flex flex-col gap-4'):
            with ui.element('div').classes('flex items-center justify-between gap-4 flex-wrap'):
                with ui.element('div'):
                    ui.label('Ôn tập Flashcard').classes(
                        'text-2xl font-bold tracking-tight'
                    ).style('color:#F1F5F9')
                    ui.label(
                        'Space / → để lật · 1/2/3 để chấm · ← quay lại · Esc thoát'
                    ).classes('mt-1 text-[11.5px]').style('color:#64748B')
                with ui.element('div').classes('flex items-center gap-2'):
                    ui.select(
                        scope_options, value=initial_scope, label='Phạm vi',
                        on_change=lambda event: rebuild(event.value),
                    ).props('outlined dense dark options-dense').style(
                        'background:#151B26;border-radius:9px;min-width:240px'
                    )
                    add_button(
                        'Thư viện', lambda: go('/library'),
                        style='color:#94A3B8', props='flat no-caps dense',
                    )

            @ui.refreshable
            def hud() -> None:
                total = len(state['deck'])
                index = min(state['index'] + 1, total) if total else 0
                with ui.element('div').classes('flex items-center justify-between gap-3'):
                    ui.label(f'Thẻ {index} / {total}' if total else 'Chưa có thẻ').classes(
                        'text-[12px]'
                    ).style('color:#94A3B8')
                    with ui.element('div').classes('flex items-center gap-3 text-[11px]'):
                        for label, value, color in [
                            ('Biết', state['ratings']['know'], '#22D3EE'),
                            ('Không chắc', state['ratings']['unsure'], '#FBBF24'),
                            ('Quên', state['ratings']['forgot'], '#FB923C'),
                        ]:
                            with ui.element('div').classes('flex items-center gap-1'):
                                ui.label('●').style(f'color:{color};font-size:8px')
                                ui.label(f'{label} {value}').style('color:#64748B')
                ratio = (index / total) if total else 0
                with ui.element('div').classes('w-full mt-2 overflow-hidden rounded-full').style(
                    'height:4px;background:rgba(255,255,255,.06)'
                ):
                    ui.element('div').style(
                        f'height:4px;border-radius:999px;transition:width .2s ease;'
                        f'width:{max(0, min(100, ratio * 100))}%;'
                        'background:linear-gradient(90deg,#22D3EE,#FB923C);'
                    )

            @ui.refreshable
            def stage() -> None:
                formula = current()
                if not state['deck']:
                    with ui.element('div').classes('ch-card p-10 text-center w-full'):
                        ui.label('Không có thẻ nào trong phạm vi này.').classes(
                            'text-[14px]'
                        ).style('color:#94A3B8')
                        ui.label(
                            'Thử chọn phạm vi khác hoặc đánh dấu ★ / tự đánh giá ở thư viện.'
                        ).classes('mt-2 text-[12px]').style('color:#64748B')
                        add_button(
                            'Về thư viện', lambda: go('/library'),
                            style='background:#22D3EE;color:#04121A;border-radius:9px',
                        )
                    return

                if formula is None:
                    with ui.element('div').classes('ch-card p-10 text-center w-full'):
                        ui.label('🎉 Đã ôn xong bộ thẻ!').classes(
                            'text-2xl font-bold'
                        ).style('color:#F1F5F9')
                        ui.label(
                            f"Biết {state['ratings']['know']} · Không chắc {state['ratings']['unsure']} · "
                            f"Quên {state['ratings']['forgot']}"
                        ).classes('mt-2 text-[13px]').style('color:#94A3B8')
                        with ui.element('div').classes(
                            'flex items-center justify-center gap-2 mt-5'
                        ):
                            add_button(
                                'Ôn lại bộ này', lambda: rebuild(),
                                style='background:#22D3EE;color:#04121A;border-radius:9px',
                            )
                            add_button(
                                'Làm Quiz bộ này', lambda: go(
                                    f"/review/quiz?scope={quote(state['scope'])}"
                                ),
                                style='background:#FB923C;color:#1A0B02;border-radius:9px',
                            )
                            add_button(
                                'Về thư viện', lambda: go('/library'),
                                style='color:#E6EDF7;border:1px solid rgba(255,255,255,.18);'
                                      'border-radius:9px',
                                props='outline no-caps',
                            )
                    return

                chapter = CHAPTER_BY_ID.get(formula['topicId'])
                with ui.element('div').classes(
                    'ch-card w-full min-h-[420px] p-7 flex flex-col cursor-pointer'
                ).on('click', flip):
                    with ui.element('div').classes('flex items-center justify-between gap-3'):
                        ui.label(
                            f"{chapter['icon'] if chapter else ''} "
                            f"{chapter_short_name(formula['topicId'])} · "
                            f"{section_name(formula['chapterId'])}"
                        ).classes('text-[10px] uppercase tracking-[0.14em]').style('color:#64748B')
                        ui.label('Câu hỏi' if not state['flipped'] else 'Đáp án').classes(
                            'ch-chip'
                        ).style('color:#22D3EE;border-color:rgba(34,211,238,.3)')

                    if not state['flipped']:
                        with ui.element('div').classes(
                            'flex-1 flex flex-col justify-center gap-4 py-8'
                        ):
                            ui.label(
                                formula.get('statementText') or formula['name']
                            ).classes('text-xl font-semibold leading-relaxed text-center').style(
                                'color:#E6EDF7'
                            )
                            if formula.get('tags'):
                                with ui.element('div').classes(
                                    'flex justify-center gap-2 flex-wrap'
                                ):
                                    for tag in formula['tags']:
                                        ui.label(tag).classes('ch-chip')
                        ui.label('Nhấn Space hoặc click để lật thẻ').classes(
                            'text-center text-[11.5px]'
                        ).style('color:#475569')
                    else:
                        with ui.element('div').classes(
                            'flex-1 flex flex-col justify-center gap-4 py-6'
                        ):
                            ui.label(formula['name']).classes(
                                'text-[14px] font-semibold text-center'
                            ).style('color:#94A3B8')
                            with ui.element('div').classes(
                                'w-full overflow-x-auto ch-scroll text-left'
                            ):
                                render_latex(formula['latex'], display_mode=True)
                            if formula.get('conditions'):
                                with ui.element('div').classes(
                                    'ch-card p-3 w-full text-[12.5px] leading-relaxed'
                                ).style('background:rgba(255,255,255,.02)'):
                                    for condition in formula['conditions']:
                                        with ui.element('div').classes('flex gap-2'):
                                            ui.label('•').style('color:#22D3EE')
                                            with ui.element('div').classes('min-w-0'):
                                                render_rich_math(condition)

                if state['flipped']:
                    with ui.element('div').classes('flex items-stretch gap-2 w-full'):
                        for rating, label, color, border in [
                            ('know', '1 · Biết', '#22D3EE', 'rgba(34,211,238,.40)'),
                            ('unsure', '2 · Không chắc', '#FBBF24', 'rgba(251,191,36,.40)'),
                            ('forgot', '3 · Quên', '#FB923C', 'rgba(251,146,60,.40)'),
                        ]:
                            add_button(
                                label,
                                lambda _, r=rating, l=label: rate(r, l),
                                style=(
                                    f'color:{color};border:1px solid {border};'
                                    'background:rgba(255,255,255,.03);border-radius:9px'
                                ),
                                classes='flex-1 h-10 text-[12px]',
                            )

            with ui.element('div').classes('w-full'):
                hud()
                with ui.element('div').classes('mt-3'):
                    stage()

        ui.keyboard(on_key=handle_key)

    rebuild()

