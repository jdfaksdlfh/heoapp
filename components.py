# -*- coding: utf-8 -*-
"""Các component giao diện dùng chung: LaTeX render, Navbar, Card, Detail Panel."""
from __future__ import annotations

import html as html_lib
import re
from typing import Any

from nicegui import context, ui

try:
    from core.storage import Storage
except ModuleNotFoundError:
    from storage import Storage
try:
    from data.catalog import chapter_short_name, section_name, topic_name
except ModuleNotFoundError:
    from catalog import chapter_short_name, section_name, topic_name
try:
    from data.chapters import CHAPTER_BY_ID
except ModuleNotFoundError:
    from chapters import CHAPTER_BY_ID

def safe_html(content: str, tag: str = 'div'):
    try:
        return ui.html(content, sanitize=False, tag=tag)
    except TypeError:
        return ui.html(content, tag=tag)


def parse_rich(text: str) -> list[tuple[str, str]]:
    """Split rich text into ('text'|'inline'|'block', value) segments."""
    segments: list[tuple[str, str]] = []
    buffer: list[str] = []
    index = 0

    def flush() -> None:
        if buffer:
            segments.append(('text', ''.join(buffer)))
            buffer.clear()

    while index < len(text):
        if text[index] == '\\' and index + 1 < len(text) and text[index + 1] == '$':
            buffer.append('$')
            index += 2
            continue
        if text.startswith('$$', index):
            end = text.find('$$', index + 2)
            if end == -1:
                buffer.append('$$')
                index += 2
                continue
            flush()
            segments.append(('block', text[index + 2:end]))
            index = end + 2
            continue
        if text[index] == '$':
            end = text.find('$', index + 1)
            if end == -1:
                buffer.append('$')
                index += 1
                continue
            flush()
            segments.append(('inline', text[index + 1:end]))
            index = end + 1
            continue
        buffer.append(text[index])
        index += 1
    flush()
    return segments


def _math_span(latex: str, display_mode: bool) -> str:
    escaped = html_lib.escape(latex, quote=False)
    if display_mode:
        return (
            '<span class="calchub-math calchub-block" '
            f'aria-label="{html_lib.escape(latex, quote=True)}">\\[{escaped}\\]</span>'
        )
    return (
        '<span class="calchub-math calchub-inline" '
        f'aria-label="{html_lib.escape(latex, quote=True)}">\\({escaped}\\)</span>'
    )


def render_latex(latex: str, display_mode: bool = False):
    latex = (latex or '').strip()
    if not latex:
        return safe_html('<span class="text-slate-500 italic">—</span>', tag='span')
    return safe_html(_math_span(latex, display_mode), tag='span')


def render_latex_html(latex: str, display_mode: bool = False) -> str:
    latex = (latex or '').strip()
    return _math_span(latex, display_mode) if latex else ''


def render_rich_math(text: str):
    pieces: list[str] = []
    for kind, value in parse_rich(text or ''):
        if kind == 'text':
            escaped = html_lib.escape(value, quote=False).replace('\n', '<br>')
            pieces.append(f'<span class="whitespace-pre-wrap">{escaped}</span>')
        else:
            pieces.append(_math_span(value.strip(), display_mode=(kind == 'block')))
    return safe_html(''.join(pieces), tag='span')


def _answer_is_rich(answer: str) -> bool:
    return '$' in answer or bool(re.search(r'[À-ỹ]', answer))


def copy_text(text: str, message: str = 'Đã copy LaTeX') -> None:
    try:
        ui.clipboard.write(text)
        ui.notify(message, type='positive')
    except Exception as exc:  # pragma: no cover
        ui.notify(f'Không copy được: {exc}', type='negative')


def add_button(label: str, on_click, *, style: str = '', props: str = 'unelevated no-caps dense',
               classes: str = 'text-[12px]'):
    return ui.button(label, on_click=on_click).props(props).classes(classes).style(style)


def go(url: str):
    ui.navigate.to(url)


def navbar(active: str = '') -> None:
    links = [
        ('library', '📚 Thư viện', '/library'),
        ('saved', '★ Kho lưu trữ', '/saved'),
        ('flashcard', '🃏 Flashcard', '/review/flashcard'),
        ('quiz', '🎯 Quiz', '/review/quiz'),
        ('admin', '⚙️ Quản trị', '/admin'),
    ]
    with ui.element('div').classes('w-full flex items-center justify-between px-5').style(
        'height:64px;background:#0B0F17;border-bottom:1px solid rgba(255,255,255,.10);'
        'position:sticky;top:0;z-index:40;'
    ):
        with ui.element('div').classes('flex items-center gap-2.5 cursor-pointer').on(
            'click', lambda: go('/')
        ):
            ui.label('∫').classes('text-xl font-extrabold').style(
                'color:#22D3EE;line-height:1;'
            )
            ui.label('CalcHub').classes('text-[16px] font-extrabold tracking-tight').style(
                'color:#F1F5F9'
            )
            ui.label('Sổ tay Giải tích').classes(
                'text-[10px] uppercase tracking-[0.18em] hidden sm:inline-block'
            ).style('color:#64748B;margin-left:4px')

        with ui.element('div').classes('flex items-center gap-1 flex-wrap justify-end'):
            for key, label, path in links:
                ui.label(label).classes(
                    'ch-nav-link' + (' active' if active == key else '')
                ).on('click', lambda _, target=path: go(target))


def formula_card_html(formula: dict[str, Any], *, selected: bool = False, icon_buttons: str = '') -> str:
    """Not used directly; cards are built as elements for click handlers."""
    raise NotImplementedError


def render_formula_card(formula: dict[str, Any], *, selected: bool = False) -> Any:
    chapter = CHAPTER_BY_ID.get(formula['topicId'])
    section = section_name(formula['chapterId'])
    with ui.element('div').classes(
        'ch-card ch-card-hover p-4 cursor-pointer w-full min-w-0 flex flex-col gap-2'
    ) as card:
        if selected:
            card.style(
                'border-color:rgba(34,211,238,.62);'
                'box-shadow:0 0 0 1px rgba(34,211,238,.18),0 10px 34px rgba(0,0,0,.35);'
            )
        with ui.element('div').classes('flex items-center justify-between gap-2'):
            ui.label(
                f"{chapter['icon'] if chapter else ''} {chapter_short_name(formula['topicId'])} · {section}"
            ).classes('text-[10px] uppercase tracking-[0.10em] truncate').style('color:#64748B')
            with ui.element('div').classes('flex items-center gap-1 shrink-0'):
                for tag in (formula.get('tags') or [])[:2]:
                    ui.label(tag).classes('ch-chip').style('padding:1px 7px')
                if formula.get('source') == 'user':
                    ui.label('của bạn').classes('ch-chip').style(
                        'color:#FB923C;border-color:rgba(251,146,60,.35)'
                    )
        ui.label(formula['name']).classes('text-[13.5px] font-semibold leading-snug').style(
            'color:#E6EDF7'
        )
        with ui.element('div').classes('overflow-x-auto ch-scroll w-full min-w-0').style(
            'padding-bottom:2px'
        ):
            with ui.element('div').style('min-width:max-content;color:#94A3B8'):
                render_latex(formula['latex'])
    return card


def render_detail(formula: dict[str, Any] | None, storage: Storage, *, badge_refresh=None,
                  on_favorite_changed=None) -> None:
    """Right-hand detail panel shared by library and saved pages."""
    if formula is None:
        ui.label('Chọn một công thức để xem chi tiết.').classes('text-[13px] italic').style(
            'color:#64748B'
        )
        return
    chapter = CHAPTER_BY_ID.get(formula['topicId'])

    with ui.element('div').classes('flex items-start justify-between gap-3'):
        with ui.element('div').classes('min-w-0'):
            ui.label(formula['name']).classes('text-[17px] font-bold leading-snug').style(
                'color:#F1F5F9'
            )
            ui.label(
                f"{chapter['icon'] if chapter else ''} {topic_name(formula['topicId'])} · "
                f"{section_name(formula['chapterId'])}"
            ).classes('mt-1 text-[11px]').style('color:#64748B')

        with ui.element('div').classes('flex items-center gap-1.5 shrink-0'):
            def toggle_fav(button, fid=formula['id']):
                saved = storage.toggle_favorite(fid)
                button.set_text('★' if saved else '☆')
                ui.notify('Đã lưu công thức' if saved else 'Đã bỏ lưu', type='positive')
                if badge_refresh:
                    badge_refresh()
                if on_favorite_changed:
                    on_favorite_changed()

            fav = ui.button('★' if storage.is_favorite(formula['id']) else '☆').props(
                'flat dense no-caps'
            ).style('color:#FBBF24;font-size:16px')
            fav.on('click', lambda _, b=fav: toggle_fav(b))

            add_button(
                'Copy LaTeX',
                lambda: copy_text(formula['latex']),
                style=(
                    'background:rgba(34,211,238,.14);color:#67E8F9;'
                    'border:1px solid rgba(34,211,238,.35);border-radius:8px'
                ),
                classes='text-[11px]',
            )

    with ui.element('div').classes('ch-card mt-4 p-4 w-full min-w-0'):
        with ui.element('div').classes('w-full overflow-x-auto ch-scroll text-left'):
            render_latex(formula['latex'], display_mode=True)

    @ui.refreshable
    def progress_badge() -> None:
        progress = storage.get_progress(formula['id'])
        with ui.element('div').classes('flex items-center gap-2 mt-3 flex-wrap'):
            if progress:
                ui.label(f"Đã xem {progress['seen']} lần").classes('ch-chip')
                ui.label(f"Đúng {progress['correct']}").classes('ch-chip')
                if progress.get('weak'):
                    ui.label('Cần ôn').classes('ch-chip').style(
                        'color:#FB923C;border-color:rgba(251,146,60,.35)'
                    )
                if progress.get('mastered'):
                    ui.label('Đã thuộc').classes('ch-chip').style(
                        'color:#22D3EE;border-color:rgba(34,211,238,.35)'
                    )
            else:
                ui.label('Chưa ôn lần nào').classes('ch-chip')

    progress_badge()

    if formula.get('statementText'):
        ui.label('MÔ TẢ').classes(
            'mt-5 text-[10px] font-semibold uppercase tracking-[0.14em]'
        ).style('color:#64748B')
        with ui.element('div').classes('mt-1.5 text-[12.5px] leading-relaxed').style(
            'color:#CBD5E1'
        ):
            render_rich_math(formula['statementText'])

    if formula.get('conditions'):
        ui.label('ĐIỀU KIỆN ÁP DỤNG').classes(
            'mt-5 text-[10px] font-semibold uppercase tracking-[0.14em]'
        ).style('color:#64748B')
        with ui.element('div').classes('mt-1.5 flex flex-col gap-1'):
            for condition in formula['conditions']:
                with ui.element('div').classes('flex gap-2 text-[12.5px] leading-relaxed'):
                    ui.label('•').style('color:#22D3EE')
                    with ui.element('div').classes('min-w-0'):
                        render_rich_math(condition)

    if formula.get('symbols'):
        ui.label('KÝ HIỆU').classes(
            'mt-5 text-[10px] font-semibold uppercase tracking-[0.14em]'
        ).style('color:#64748B')
        with ui.element('div').classes('mt-1.5 flex flex-col gap-1.5'):
            for symbol in formula['symbols']:
                with ui.element('div').classes('flex items-start gap-2'):
                    with ui.element('div').classes('w-24 shrink-0 overflow-x-auto ch-scroll'):
                        render_latex(symbol['symbol'])
                    ui.label(symbol['meaning']).classes('flex-1 min-w-0 text-[12.5px]').style(
                        'color:#94A3B8'
                    )

    for index, example in enumerate(formula.get('examples') or [], start=1):
        with ui.element('div').classes('ch-card mt-4 p-4 w-full min-w-0'):
            ui.label(f'VÍ DỤ {index}').classes(
                'text-[10px] font-semibold uppercase tracking-[0.14em]'
            ).style('color:#64748B')
            with ui.element('div').classes('mt-1.5 text-[13px] leading-relaxed w-full min-w-0'):
                render_rich_math(example.get('problemLatex', ''))

            steps = example.get('stepsLatex') or []
            if steps:
                ui.label('LỜI GIẢI').classes(
                    'mt-3 text-[10px] font-semibold uppercase tracking-[0.14em]'
                ).style('color:#64748B')
                with ui.element('div').classes('mt-1 flex flex-col gap-1'):
                    for step_index, step in enumerate(steps, start=1):
                        with ui.element('div').classes('flex gap-2 text-[12.5px] leading-relaxed'):
                            ui.label(f'{step_index}.').style('color:rgba(34,211,238,.8)')
                            with ui.element('div').classes('flex-1 min-w-0'):
                                render_rich_math(step)

            ui.label('ĐÁP ÁN').classes(
                'mt-3 text-[10px] font-semibold uppercase tracking-[0.14em]'
            ).style('color:rgba(34,211,238,.85)')
            with ui.element('div').classes(
                'ch-answer mt-1 w-full min-w-0 text-left overflow-x-auto ch-scroll'
            ):
                answer = example.get('answerLatex', '')
                if _answer_is_rich(answer):
                    with ui.element('div').classes(
                        'text-[13px] leading-relaxed text-left w-full min-w-0'
                    ):
                        render_rich_math(answer)
                else:
                    render_latex(answer, display_mode=True)

    ui.label('TỰ ĐÁNH GIÁ').classes(
        'mt-5 text-[10px] font-semibold uppercase tracking-[0.14em]'
    ).style('color:#64748B')

    def rate(rating: str, label: str) -> None:
        storage.record_rating(formula['id'], rating)
        ui.notify(f'Đã ghi nhận: {label}', type='positive')
        progress_badge.refresh()
        if badge_refresh:
            badge_refresh()

    with ui.element('div').classes('mt-2 flex items-stretch gap-2 w-full'):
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




def query_params() -> dict[str, str]:
    try:
        request = context.client.request
        return {k: v for k, v in request.query_params.items()}
    except Exception:
        return {}

