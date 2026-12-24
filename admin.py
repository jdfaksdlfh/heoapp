# -*- coding: utf-8 -*-
"""Trang quản trị (/admin): thêm/sửa/xoá, live preview & import/export JSON."""
from __future__ import annotations

import json
import re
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
    from data.chapters import CHAPTERS, SECTION_BY_ID
except ModuleNotFoundError:
    from chapters import CHAPTERS, SECTION_BY_ID

try:
    from ui.assets import inject_assets, set_body_scroll
except ModuleNotFoundError:
    from assets import inject_assets, set_body_scroll

try:
    from ui.components import add_button, navbar, render_latex_html
except ModuleNotFoundError:
    from components import add_button, navbar, render_latex_html

@ui.page('/admin')
def admin_page() -> None:
    inject_assets()
    set_body_scroll(False)
    navbar('admin')
    storage = get_storage()

    state: dict[str, Any] = {'query': '', 'editing_id': None}
    confirm_state: dict[str, Any] = {'action': None}

    topic_options = {c['id']: f"{c['icon']} {c['name']}".strip() for c in CHAPTERS}
    chapter_options = {
        sec['id']: f"{chapter['name']} · {sec['name']}"
        for chapter in CHAPTERS
        for sec in chapter['chapters']
    }

    def slug(text: str, fallback: str = 'cong-thuc-moi') -> str:
        value = re.sub(r'[^a-z0-9]+', '-', normalize_ascii(text)).strip('-')
        return value or fallback

    def unique_id(name: str) -> str:
        existing = {f['id'] for f in get_catalog(storage)} | storage.deleted_ids()
        base = slug(name)
        candidate = base
        counter = 2
        while candidate in existing:
            candidate = f'{base}-{counter}'
            counter += 1
        return candidate

    # ------------------------------------------------------------- dialogs
    form_dialog = ui.dialog()
    confirm_dialog = ui.dialog()
    confirm_label = None

    def ask_confirm(message: str, action) -> None:
        confirm_state['action'] = action
        if confirm_label is not None:
            confirm_label.set_text(message)
        confirm_dialog.open()

    with confirm_dialog, ui.card().classes('ch-card p-6').style(
        'width:440px;max-width:92vw;background:#151B26'
    ):
        ui.label('Xác nhận').classes('text-[16px] font-bold').style('color:#F1F5F9')
        confirm_label = ui.label('').classes('mt-2 text-[13px] leading-relaxed').style(
            'color:#94A3B8'
        )
        with ui.row().classes('mt-4 justify-end gap-2 w-full'):
            ui.button('Huỷ', on_click=confirm_dialog.close).props('flat no-caps').style(
                'color:#94A3B8'
            )

            def run_confirm() -> None:
                action = confirm_state.get('action')
                confirm_dialog.close()
                if callable(action):
                    action()

            ui.button('Đồng ý', on_click=run_confirm).props('unelevated no-caps').style(
                'background:#EF4444;color:white'
            )

    with form_dialog, ui.card().classes('ch-card p-6').style(
        'width:920px;max-width:94vw;max-height:88vh;overflow-y:auto;background:#151B26'
    ):
        form_title = ui.label('Thêm công thức').classes('text-lg font-bold').style(
            'color:#F1F5F9'
        )

        with ui.element('div').classes('grid grid-cols-2 gap-3 w-full mt-3'):
            name_input = ui.input(label='Tên công thức').props('outlined dense dark').classes('w-full')
            statement_input = ui.input(
                label='Mô tả / câu hỏi (statementText)'
            ).props('outlined dense dark').classes('w-full')
            topic_select = ui.select(
                topic_options, value='c2-dao-ham', label='Chương'
            ).props('outlined dense dark options-dense').classes('w-full')
            chapter_select = ui.select(
                chapter_options, value='c2-dinh-nghia', label='Mục'
            ).props('outlined dense dark options-dense').classes('w-full')

        latex_input = ui.textarea(label='LaTeX (không kèm dấu $)').props(
            'outlined dense dark autogrow'
        ).classes('w-full mt-2 ch-mono').style('font-size:12.5px')

        ui.label('XEM TRƯỚC').classes(
            'mt-3 text-[10px] font-semibold uppercase tracking-[0.14em]'
        ).style('color:#64748B')

        with ui.element('div').classes('ch-card mt-1 p-4 w-full min-w-0').style(
            'background:rgba(255,255,255,.02)'
        ):
            preview_name = ui.label('Công thức mới').classes(
                'text-[13px] font-semibold'
            ).style('color:#94A3B8')
            with ui.element('div').classes(
                'mt-2 w-full overflow-x-auto ch-scroll text-left'
            ):
                preview_math = ui.html('', sanitize=False, tag='span')
                preview_hint = ui.label('Nhập LaTeX để xem trước...').classes(
                    'text-[12px] italic'
                ).style('color:#475569')

        def update_preview() -> None:
            preview_name.set_text(name_input.value or 'Công thức mới')
            latex = (latex_input.value or '').strip()
            preview_math.set_content(render_latex_html(latex, display_mode=True))
            preview_math.set_visibility(bool(latex))
            preview_hint.set_visibility(not latex)

        latex_input.on_value_change(lambda _: update_preview())
        name_input.on_value_change(lambda _: update_preview())

        conditions_input = ui.textarea(
            label='Điều kiện áp dụng (mỗi dòng một điều kiện)'
        ).props('outlined dense dark autogrow').classes('w-full mt-2')
        symbols_input = ui.textarea(
            label='Ký hiệu (mỗi dòng: ký_hiệu = ý nghĩa)'
        ).props('outlined dense dark autogrow').classes('w-full mt-2')
        tags_input = ui.input(label='Tags (phân cách bằng dấu phẩy)').props(
            'outlined dense dark'
        ).classes('w-full mt-2')

        with ui.element('div').classes('grid grid-cols-2 gap-3 w-full mt-2'):
            example_problem = ui.textarea(
                label='Ví dụ — đề bài (rich text: $...$)'
            ).props('outlined dense dark autogrow').classes('w-full')
            example_answer = ui.textarea(
                label='Ví dụ — đáp án (LaTeX thuần hoặc rich text)'
            ).props('outlined dense dark autogrow').classes('w-full')
        example_steps = ui.textarea(
            label='Ví dụ — các bước giải (mỗi dòng một bước)'
        ).props('outlined dense dark autogrow').classes('w-full mt-2')

        with ui.row().classes('mt-4 justify-end gap-2 w-full'):
            ui.button('Huỷ', on_click=form_dialog.close).props('flat no-caps').style(
                'color:#94A3B8'
            )

            def save_form() -> None:
                name = (name_input.value or '').strip()
                latex = (latex_input.value or '').strip()
                topic_id = topic_select.value
                chapter_id = chapter_select.value
                if not name:
                    ui.notify('Tên công thức không được để trống.', type='negative')
                    return
                if not latex:
                    ui.notify('LaTeX không được để trống.', type='negative')
                    return
                hit = SECTION_BY_ID.get(chapter_id)
                if hit is None or hit[0]['id'] != topic_id:
                    ui.notify('Mục không thuộc chương đã chọn.', type='negative')
                    return

                conditions = [
                    line.strip() for line in (conditions_input.value or '').splitlines()
                    if line.strip()
                ]
                symbols = []
                for line in (symbols_input.value or '').splitlines():
                    if '=' in line:
                        symbol, meaning = line.split('=', 1)
                        if symbol.strip():
                            symbols.append({
                                'symbol': symbol.strip(),
                                'meaning': meaning.strip(),
                            })
                tags = [
                    tag.strip() for tag in (tags_input.value or '').split(',')
                    if tag.strip()
                ]
                examples = []
                problem = (example_problem.value or '').strip()
                answer = (example_answer.value or '').strip()
                steps = [
                    line.strip() for line in (example_steps.value or '').splitlines()
                    if line.strip()
                ]
                if problem or answer:
                    examples.append({
                        'problemLatex': problem,
                        'stepsLatex': steps,
                        'answerLatex': answer,
                    })

                formula_id = state['editing_id'] or unique_id(name)
                raw = {
                    'id': formula_id,
                    'topicId': topic_id,
                    'chapterId': chapter_id,
                    'name': name,
                    'nameAscii': normalize_ascii(name),
                    'latex': latex,
                    'statementText': (statement_input.value or '').strip()
                    or f'Chọn công thức đúng cho: {name}',
                    'symbols': symbols,
                    'conditions': conditions,
                    'examples': examples,
                    'tags': tags,
                    'source': 'user',
                    'quizAnswerLatex': None,
                }
                formula = normalize_formula(raw)
                if formula is None:
                    ui.notify('Dữ liệu chưa hợp lệ.', type='negative')
                    return
                if not storage.save_custom_formula(formula):
                    ui.notify('Không lưu được công thức.', type='negative')
                    return
                ui.notify('Đã lưu công thức.', type='positive')
                form_dialog.close()
                table.refresh()
                stats_row.refresh()

            ui.button('Lưu công thức', on_click=save_form).props('unelevated no-caps').style(
                'background:#22D3EE;color:#04121A'
            )

    def open_form(formula: dict[str, Any] | None = None) -> None:
        state['editing_id'] = formula['id'] if formula else None
        form_title.set_text('Sửa công thức' if formula else 'Thêm công thức')
        name_input.value = formula['name'] if formula else ''
        statement_input.value = formula.get('statementText', '') if formula else ''
        topic_select.value = formula['topicId'] if formula else 'c2-dao-ham'
        chapter_select.value = formula['chapterId'] if formula else 'c2-dinh-nghia'
        latex_input.value = formula['latex'] if formula else ''
        conditions_input.value = '\n'.join(formula.get('conditions') or []) if formula else ''
        symbols_input.value = (
            '\n'.join(
                f"{symbol['symbol']} = {symbol['meaning']}"
                for symbol in (formula.get('symbols') or [])
            ) if formula else ''
        )
        tags_input.value = ', '.join(formula.get('tags') or []) if formula else ''
        if formula and formula.get('examples'):
            example = formula['examples'][0]
            example_problem.value = example.get('problemLatex', '')
            example_answer.value = example.get('answerLatex', '')
            example_steps.value = '\n'.join(example.get('stepsLatex') or [])
        else:
            example_problem.value = ''
            example_answer.value = ''
            example_steps.value = ''
        update_preview()
        form_dialog.open()

    @ui.refreshable
    def stats_row() -> None:
        stats = storage.stats()
        with ui.element('div').classes('flex items-center gap-2 flex-wrap'):
            for value, label, color in [
                (len(get_catalog(storage)), 'tổng công thức', '#22D3EE'),
                (len(seed_formulas()), 'seed', '#94A3B8'),
                (stats['custom'], 'của bạn', '#FB923C'),
                (stats['favorites'], 'đã lưu', '#FBBF24'),
                (stats['progress'], 'đã ôn', '#A78BFA'),
            ]:
                with ui.element('div').classes('ch-card px-3 py-1.5 flex items-center gap-1.5'):
                    ui.label(str(value)).classes('text-[13px] font-bold').style(f'color:{color}')
                    ui.label(label).classes('text-[10px] uppercase tracking-wider').style(
                        'color:#64748B'
                    )

    def delete_formula(formula: dict[str, Any]) -> None:
        def do_delete() -> None:
            storage.delete_formula(formula['id'])
            table.refresh()
            stats_row.refresh()
            ui.notify('Đã xoá công thức.', type='positive')

        ask_confirm(
            f"Xoá \"{formula['name']}\"? Có thể khôi phục bằng nút Khôi phục mặc định.",
            do_delete,
        )

    @ui.refreshable
    def table() -> None:
        catalog = get_catalog(storage)
        query = normalize_ascii(state['query'])
        if query:
            catalog = [f for f in catalog if query in normalize_ascii(
                f"{f['name']} {f['nameAscii']} {f['topicId']} {f['chapterId']}"
            )]

        with ui.element('div').classes('ch-card w-full overflow-hidden'):
            with ui.element('div').classes(
                'flex items-center px-4 py-2.5 text-[10px] font-semibold uppercase tracking-wider'
            ).style('color:#64748B;border-bottom:1px solid rgba(255,255,255,.08)'):
                ui.label('Công thức').classes('flex-1')
                ui.label('Mục').classes('w-64 hidden lg:block')
                ui.label('Nguồn').classes('w-24')
                ui.label('Thao tác').classes('w-28 text-right')

            with ui.element('div').classes('ch-scroll').style(
                'max-height:56vh;overflow-y:auto'
            ):
                if not catalog:
                    ui.label('Không có công thức phù hợp.').classes(
                        'p-6 text-[13px] italic'
                    ).style('color:#64748B')
                for formula in catalog:
                    with ui.element('div').classes('flex items-center px-4 py-2.5 gap-3').style(
                        'border-bottom:1px solid rgba(255,255,255,.05)'
                    ):
                        with ui.element('div').classes('flex-1 min-w-0'):
                            ui.label(formula['name']).classes(
                                'text-[13px] font-medium truncate'
                            ).style('color:#E6EDF7')
                            ui.label(formula['id']).classes('text-[10px] truncate').style(
                                'color:#475569'
                            )
                        ui.label(section_name(formula['chapterId'])).classes(
                            'w-64 text-[11px] truncate hidden lg:block'
                        ).style('color:#94A3B8')
                        with ui.element('div').classes('w-24'):
                            is_user = formula.get('source') == 'user'
                            ui.label('của bạn' if is_user else 'seed').classes('ch-chip').style(
                                'color:#FB923C;border-color:rgba(251,146,60,.35)' if is_user
                                else 'color:#22D3EE;border-color:rgba(34,211,238,.28)'
                            )
                        with ui.element('div').classes(
                            'w-28 flex items-center justify-end gap-1'
                        ):
                            ui.button(
                                '✎', on_click=lambda _, f=formula: open_form(f)
                            ).props('flat dense no-caps').style('color:#22D3EE;font-size:15px')
                            ui.button(
                                '🗑', on_click=lambda _, f=formula: delete_formula(f)
                            ).props('flat dense no-caps').style('color:#EF4444;font-size:14px')

    def export_json() -> None:
        payload = json.dumps(storage.export_state(), ensure_ascii=False, indent=2)
        ui.download(payload.encode('utf-8'), 'calchub-export.json', 'application/json')
        ui.notify('Đã xuất JSON.', type='positive')

    async def import_json(event) -> None:
        try:
            content = await event.file.read()
            raw = content.decode('utf-8-sig') if isinstance(content, bytes) else str(content)
            storage.import_state(raw)
        except Exception as exc:
            ui.notify(f'Import thất bại: {exc}', type='negative')
            return
        ui.notify('Đã import dữ liệu.', type='positive')
        table.refresh()
        stats_row.refresh()

    def reset_defaults() -> None:
        storage.reset_all()
        table.refresh()
        stats_row.refresh()
        ui.notify('Đã khôi phục dữ liệu mặc định.', type='positive')

    with ui.element('div').classes('w-full px-6 py-7').style(
        'min-height:calc(100vh - 64px)'
    ):
        with ui.element('div').classes('w-full max-w-7xl mx-auto flex flex-col gap-4'):
            with ui.element('div').classes('flex items-end justify-between gap-4 flex-wrap'):
                with ui.element('div'):
                    ui.label('Quản lý công thức').classes(
                        'text-2xl font-bold tracking-tight'
                    ).style('color:#F1F5F9')
                    ui.label('Thêm, sửa, xoá và sao lưu thư viện của bạn.').classes(
                        'mt-1 text-[12px]'
                    ).style('color:#64748B')
                with ui.element('div').classes('flex items-center gap-2 flex-wrap'):
                    add_button(
                        '+ Thêm công thức', lambda: open_form(None),
                        style='background:#22D3EE;color:#04121A;border-radius:9px',
                    )
                    ui.button('Xuất JSON', on_click=export_json).props('outline no-caps').style(
                        'color:#E6EDF7;border-color:rgba(255,255,255,.18)'
                    )
                    ui.upload(
                        on_upload=import_json,
                        auto_upload=True,
                        max_file_size=5_000_000,
                        label='Import JSON',
                    ).props('accept=.json flat dense').classes('w-48').style('color:#94A3B8')
                    ui.button(
                        'Khôi phục mặc định',
                        on_click=lambda: ask_confirm(
                            'Khôi phục mặc định sẽ xoá toàn bộ tiến độ, yêu thích và công thức '
                            'tự thêm/sửa. Bạn có chắc không?',
                            reset_defaults,
                        ),
                    ).props('flat no-caps').style('color:#FB923C')

            with ui.element('div'):
                stats_row()

            ui.input(
                placeholder='🔍 Lọc theo tên / chương / mục...',
                on_change=lambda event: (
                    state.update({'query': event.value or ''}), table.refresh()
                ),
            ).props('outlined dense clearable dark').classes('w-full max-w-md').style(
                'background:#151B26;border-radius:10px'
            )

            with ui.element('div'):
                table()

            ui.label(
                'Công thức seed là dữ liệu gốc (chỉnh sửa sẽ tạo bản ghi "của bạn" đè lên). '
                'Import/Export dùng JSON chuẩn của CalcHub (tương thích bản React).'
            ).classes('text-[11px] leading-relaxed').style('color:#475569')

