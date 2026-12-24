# -*- coding: utf-8 -*-
"""Trang Quiz 4 đáp án (/review/quiz)."""
from __future__ import annotations

from typing import Any
from urllib.parse import quote

from nicegui import ui

try:
    from core.review import QuizSession, build_deck, build_quiz_questions
except ModuleNotFoundError:
    from review import QuizSession, build_deck, build_quiz_questions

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

try:
    from data.chapters import CHAPTERS, CHAPTER_BY_ID
except ModuleNotFoundError:
    from chapters import CHAPTERS, CHAPTER_BY_ID

try:
    from ui.assets import inject_assets, set_body_scroll
except ModuleNotFoundError:
    from assets import inject_assets, set_body_scroll

try:
    from ui.components import add_button, go, navbar, query_params, render_latex
except ModuleNotFoundError:
    from components import add_button, go, navbar, query_params, render_latex

@ui.page('/review/quiz')
def quiz_page() -> None:
    inject_assets()
    set_body_scroll(False)
    navbar('quiz')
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
        'session': None,
        'error': '',
        'deck': [],
    }

    def blur_active() -> None:
        try:
            ui.run_javascript('document.activeElement && document.activeElement.blur()')
        except Exception:
            pass

    def start(scope: str | None = None) -> None:
        blur_active()
        if scope:
            state['scope'] = scope
        deck = build_deck(
            formulas, state['scope'],
            progress=storage.all_progress(),
            favorites=storage.favorites(),
            do_shuffle=True,
        )
        state['deck'] = deck
        if len(deck) < 4:
            state['session'] = None
            state['error'] = (
                f'Cần ít nhất 4 công thức để tạo quiz (hiện có {len(deck)}). '
                'Hãy chọn phạm vi rộng hơn.'
            )
        else:
            state['session'] = QuizSession(build_quiz_questions(deck))
            state['error'] = ''
        hud.refresh()
        stage.refresh()

    def choose(option_index: int) -> None:
        session = state['session']
        if session is None:
            return
        session.select(option_index)
        stage.refresh()

    def confirm_or_next() -> None:
        session = state['session']
        if session is None:
            return
        blur_active()
        if session.confirmed:
            session.next_question()
            hud.refresh()
            stage.refresh()
            return
        if session.selected is None:
            ui.notify('Hãy chọn một đáp án (phím 1–4).', type='info')
            return
        question = session.current
        correct = session.confirm()
        if correct is not None and question is not None:
            storage.record_quiz(question['formula_id'], correct)
            ui.notify(
                'Chính xác!' if correct else 'Chưa đúng — xem lại công thức.',
                type='positive' if correct else 'negative',
            )
            hud.refresh()
            stage.refresh()

    def handle_key(event) -> None:
        if event.action.keyup:
            return
        key = event.key
        if key.escape:
            go('/library')
        elif key.number in (1, 2, 3, 4):
            choose(key.number - 1)
        elif key.enter:
            confirm_or_next()

    with ui.element('div').classes('w-full flex flex-col items-center px-6 py-8').style(
        'min-height:calc(100vh - 64px);'
        'background:radial-gradient(900px 400px at 50% -10%, rgba(251,146,60,.07), transparent 70%);'
    ):
        with ui.element('div').classes('w-full max-w-3xl flex flex-col gap-4'):
            with ui.element('div').classes('flex items-center justify-between gap-4 flex-wrap'):
                with ui.element('div'):
                    ui.label('Quiz 4 đáp án').classes(
                        'text-2xl font-bold tracking-tight'
                    ).style('color:#F1F5F9')
                    ui.label(
                        'Phím 1–4 chọn · Enter xác nhận / câu tiếp · Esc thoát'
                    ).classes('mt-1 text-[11.5px]').style('color:#64748B')
                with ui.element('div').classes('flex items-center gap-2'):
                    ui.select(
                        scope_options, value=initial_scope, label='Phạm vi',
                        on_change=lambda event: start(event.value),
                    ).props('outlined dense dark options-dense').style(
                        'background:#151B26;border-radius:9px;min-width:240px'
                    )
                    add_button(
                        'Thoát', lambda: go('/library'),
                        style='color:#94A3B8', props='flat no-caps dense',
                    )

            @ui.refreshable
            def hud() -> None:
                session: QuizSession | None = state['session']
                total = len(session.questions) if session else 0
                index = (
                    min(session.index + 1, total) if session and total else 0
                )
                with ui.element('div').classes('flex items-center justify-between gap-3'):
                    ui.label(
                        f'Câu {index} / {total}' if total else 'Chưa bắt đầu'
                    ).classes('text-[12px]').style('color:#94A3B8')
                    if session is not None:
                        with ui.element('div').classes('flex items-center gap-3 text-[11px]'):
                            ui.label(f'Đúng {session.score}').style('color:#22D3EE')
                            ui.label(f'Đã trả lời {session.answered}').style('color:#64748B')
                            if session.answered > 0:
                                ui.label(f'{session.percent()}%').style('color:#FB923C')
                ratio = (session.index / total) if session and total else 0
                with ui.element('div').classes('w-full mt-2 overflow-hidden rounded-full').style(
                    'height:4px;background:rgba(255,255,255,.06)'
                ):
                    ui.element('div').style(
                        f'height:4px;border-radius:999px;transition:width .2s ease;'
                        f'width:{max(0, min(100, ratio * 100))}%;'
                        'background:linear-gradient(90deg,#FB923C,#22D3EE);'
                    )

            @ui.refreshable
            def stage() -> None:
                session: QuizSession | None = state['session']
                if session is None:
                    with ui.element('div').classes('ch-card p-10 text-center w-full'):
                        ui.label(state['error'] or 'Chưa có bộ câu hỏi.').classes(
                            'text-[14px] leading-relaxed'
                        ).style('color:#94A3B8')
                        add_button(
                            'Về thư viện', lambda: go('/library'),
                            style='background:#22D3EE;color:#04121A;border-radius:9px',
                            classes='mt-4 text-[12px] font-semibold',
                        )
                    return

                if session.finished:
                    with ui.element('div').classes('ch-card p-8 text-center w-full'):
                        ui.label('Hoàn thành!').classes('text-2xl font-bold').style(
                            'color:#F1F5F9'
                        )
                        ui.label(
                            f'{session.score} / {session.answered} câu đúng · '
                            f'{session.percent()}%'
                        ).classes('mt-2 text-[15px]').style('color:#22D3EE')
                        with ui.element('div').classes(
                            'flex items-center justify-center gap-2 mt-5 flex-wrap'
                        ):
                            add_button(
                                'Làm lại', lambda: start(state['scope']),
                                style='background:#FB923C;color:#1A0B02;border-radius:9px',
                                classes='text-[12px] font-semibold',
                            )
                            add_button(
                                'Ôn Flashcard bộ này',
                                lambda: go(f"/review/flashcard?scope={quote(state['scope'])}"),
                                style='color:#22D3EE;border:1px solid rgba(34,211,238,.35);'
                                      'border-radius:9px', props='flat no-caps',
                                classes='text-[12px]',
                            )
                            add_button(
                                'Về thư viện', lambda: go('/library'),
                                style='color:#E6EDF7;border:1px solid rgba(255,255,255,.18);'
                                      'border-radius:9px', props='outline no-caps',
                                classes='text-[12px]',
                            )

                    wrong_items = [item for item in session.history if not item['correct']]
                    with ui.element('div').classes('w-full mt-3 text-left'):
                        ui.label(
                            f'XEM LẠI CÂU SAI ({len(wrong_items)})'
                            if wrong_items else 'KHÔNG CÓ CÂU SAI — TUYỆT VỜI!'
                        ).classes('text-[10px] font-semibold uppercase tracking-[0.14em]').style(
                            'color:#FB923C' if wrong_items else '#4ADE80'
                        )
                        for item in wrong_items:
                            question = item['question']
                            picked = question['options'][item['selected']]
                            correct_opt = question['options'][question['correct_index']]
                            with ui.element('div').classes('ch-card mt-2 p-4 w-full min-w-0'):
                                ui.label(question['prompt']).classes(
                                    'text-[13px] font-medium leading-relaxed'
                                ).style('color:#E6EDF7')
                                ui.label(
                                    f"{chapter_short_name(question['topic_id'])} · "
                                    f"{section_name(question['chapter_id'])} · {question['name']}"
                                ).classes('mt-1 text-[10.5px]').style('color:#64748B')
                                ui.label('Bạn chọn').classes('mt-2 text-[10px] uppercase tracking-wider').style(
                                    'color:#EF4444'
                                )
                                with ui.element('div').classes(
                                    'w-full overflow-x-auto ch-scroll text-left'
                                ):
                                    render_latex(picked['latex'])
                                ui.label('Đáp án đúng').classes(
                                    'mt-2 text-[10px] uppercase tracking-wider'
                                ).style('color:#22C55E')
                                with ui.element('div').classes(
                                    'w-full overflow-x-auto ch-scroll text-left'
                                ):
                                    render_latex(correct_opt['latex'])
                                add_button(
                                    'Xem chi tiết công thức →',
                                    lambda _, fid=question['formula_id']: go(
                                        f'/library?formula={fid}'
                                    ),
                                    style='color:#67E8F9;margin-top:8px',
                                    props='flat no-caps dense', classes='text-[11.5px]',
                                )
                    return

                question = session.current
                if question is None:
                    return
                chapter = CHAPTER_BY_ID.get(question['topic_id'])
                ui.label(
                    f"{chapter['icon'] if chapter else ''} {chapter_short_name(question['topic_id'])}"
                    f" · {section_name(question['chapter_id'])}"
                ).classes('text-[10px] uppercase tracking-[0.14em]').style('color:#64748B')

                with ui.element('div').classes('ch-card w-full p-5'):
                    ui.label(question['prompt']).classes(
                        'text-[16px] font-semibold leading-relaxed'
                    ).style('color:#E6EDF7')

                for option_index, option in enumerate(question['options']):
                    picked = session.selected == option_index
                    border = 'rgba(255,255,255,.10)'
                    background = 'rgba(255,255,255,.02)'
                    badge = '#64748B'
                    if session.confirmed and option['correct']:
                        border = 'rgba(34,197,94,.65)'
                        background = 'rgba(34,197,94,.10)'
                        badge = '#22C55E'
                    elif session.confirmed and picked:
                        border = 'rgba(239,68,68,.65)'
                        background = 'rgba(239,68,68,.10)'
                        badge = '#EF4444'
                    elif picked:
                        border = 'rgba(34,211,238,.65)'
                        background = 'rgba(34,211,238,.08)'
                        badge = '#22D3EE'
                    with ui.element('div').classes(
                        'ch-card flex w-full min-w-0 items-start gap-3 p-3.5'
                    ).style(
                        f'border-color:{border};background:{background};'
                        f"cursor:{'default' if session.confirmed else 'pointer'}"
                    ).on('click', lambda _, i=option_index: choose(i)):
                        ui.label(str(option_index + 1)).classes(
                            'flex h-6 w-6 shrink-0 items-center justify-center rounded-md '
                            'text-[11px] font-bold'
                        ).style(
                            f'color:{badge};border:1px solid {border};background:rgba(0,0,0,.15)'
                        )
                        with ui.element('div').classes(
                            'ch-scroll min-w-0 flex-1 overflow-x-auto text-left'
                        ):
                            with ui.element('div').style('min-width:max-content'):
                                render_latex(option['latex'])

                if session.confirmed:
                    is_correct = session.is_correct
                    with ui.element('div').classes('ch-card w-full p-4').style(
                        'border-color:rgba(34,197,94,.4)' if is_correct
                        else 'border-color:rgba(239,68,68,.4)'
                    ):
                        ui.label('✓ Chính xác' if is_correct else '✗ Chưa đúng').classes(
                            'text-[13px] font-semibold'
                        ).style('color:#22C55E' if is_correct else '#EF4444')
                        ui.label('Đáp án đúng').classes('mt-2 text-[10px] uppercase tracking-wider').style(
                            'color:#64748B'
                        )
                        with ui.element('div').classes(
                            'mt-1 w-full overflow-x-auto ch-scroll text-left'
                        ):
                            render_latex(question['answer_latex'], display_mode=True)
                        ui.label(f"Công thức: {question['name']}").classes(
                            'mt-2 text-[11.5px]'
                        ).style('color:#94A3B8')

                with ui.element('div').classes(
                    'flex w-full items-center justify-between gap-3'
                ):
                    ui.label(
                        'Nhấn Enter để sang câu tiếp' if session.confirmed
                        else 'Chọn đáp án rồi nhấn Enter'
                    ).classes('text-[11.5px]').style('color:#64748B')
                    if session.confirmed:
                        add_button(
                            'Câu tiếp →', confirm_or_next,
                            style='background:#FB923C;color:#1A0B02;border-radius:9px',
                            classes='text-[12px] font-semibold',
                        )
                    else:
                        add_button(
                            'Xác nhận', confirm_or_next,
                            style='background:#22D3EE;color:#04121A;border-radius:9px',
                            classes='text-[12px] font-semibold',
                        )

            with ui.element('div').classes('w-full flex flex-col gap-3'):
                hud()
                with ui.element('div').classes('flex w-full flex-col gap-3'):
                    stage()

        ui.keyboard(on_key=handle_key)

    start()

