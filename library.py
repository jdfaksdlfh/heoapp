# -*- coding: utf-8 -*-
"""Trang thư viện 3 cột (/library)."""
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
        search_formulas,
        section_name,
        sort_formulas,
        suggest_formulas,
        topic_name,
    )
except ModuleNotFoundError:
    from catalog import (
        chapter_short_name,
        get_catalog,
        normalize_ascii,
        search_formulas,
        section_name,
        sort_formulas,
        suggest_formulas,
        topic_name,
    )

try:
    from data.chapters import CHAPTERS, CHAPTER_BY_ID, KEYWORD_CHIPS, SECTION_BY_ID
except ModuleNotFoundError:
    from chapters import CHAPTERS, CHAPTER_BY_ID, KEYWORD_CHIPS, SECTION_BY_ID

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
        render_detail,
        render_formula_card,
    )
except ModuleNotFoundError:
    from components import (
        add_button,
        go,
        navbar,
        query_params,
        render_detail,
        render_formula_card,
    )

@ui.page('/library')
def library_page() -> None:
    inject_assets()
    set_body_scroll(True)
    navbar('library')
    storage = get_storage()
    all_formulas = sort_formulas(get_catalog(storage))
    params = query_params()
    by_id = {f['id']: f for f in all_formulas}

    init_formula = by_id.get(params.get('formula', ''))
    init_topic = params.get('topic') or (init_formula['topicId'] if init_formula else None)
    init_chapter = params.get('chapter') or (init_formula['chapterId'] if init_formula else None)
    init_query = params.get('q', '')
    if init_topic and init_topic not in CHAPTER_BY_ID:
        init_topic = None
    if init_chapter and init_chapter not in SECTION_BY_ID:
        init_chapter = None

    state: dict[str, Any] = {
        'query': init_query,
        'topic': init_topic,
        'chapter': init_chapter,
        'facet': 'all',
        'selected': init_formula['id'] if init_formula else None,
        'expanded': {init_topic} if init_topic else set(),
        'show_suggest': False,
    }

    def visible_formulas() -> list[dict[str, Any]]:
        facet = state['facet']
        favorite_ids = storage.favorites() if facet == 'favorites' else None
        weak_ids = storage.weak_ids() if facet == 'weak' else None
        mastered_ids = storage.mastered_ids() if facet == 'mastered' else None
        return sort_formulas(search_formulas(
            all_formulas,
            state['query'],
            topic_id=state['topic'],
            chapter_id=state['chapter'],
            favorite_ids=favorite_ids,
            weak_ids=weak_ids,
            mastered_ids=mastered_ids,
        ))

    def ensure_selection() -> None:
        formulas = visible_formulas()
        ids = {f['id'] for f in formulas}
        if state['selected'] not in ids:
            state['selected'] = formulas[0]['id'] if formulas else None

    def selected_formula() -> dict[str, Any] | None:
        if not state['selected']:
            return None
        return by_id.get(state['selected'])

    def refresh_results(reset_selection: bool = True) -> None:
        if reset_selection:
            state['selected'] = None
        ensure_selection()
        suggestions_box.refresh()
        middle.refresh()
        detail.refresh()

    def on_search_change(event) -> None:
        value = event.value or ''
        if value == state['query']:
            return
        state['query'] = value
        state['show_suggest'] = bool(value.strip())
        refresh_results()

    def apply_keyword(chip: str) -> None:
        state['query'] = chip
        state['show_suggest'] = False
        if search_input.value != chip:
            search_input.value = chip  # triggers on_search_change; state already matches
        refresh_results()

    def pick_suggestion(formula_id: str) -> None:
        formula = by_id.get(formula_id)
        if not formula:
            return
        state['query'] = ''
        state['show_suggest'] = False
        state['topic'] = None
        state['chapter'] = None
        state['facet'] = 'all'
        state['selected'] = formula_id
        if search_input.value != '':
            search_input.value = ''
        tree.refresh()
        facets.refresh()
        refresh_results(reset_selection=False)

    def select_formula(formula_id: str) -> None:
        state['selected'] = formula_id
        middle.refresh()
        detail.refresh()

    def set_facet(value: str) -> None:
        state['facet'] = value
        facets.refresh()
        refresh_results()

    def select_topic(topic_id: str | None) -> None:
        if topic_id is None:
            state['topic'] = None
            state['chapter'] = None
        elif state['topic'] == topic_id:
            if topic_id in state['expanded']:
                state['expanded'].discard(topic_id)
            else:
                state['expanded'].add(topic_id)
            state['topic'] = topic_id
            state['chapter'] = None
        else:
            state['topic'] = topic_id
            state['chapter'] = None
            state['expanded'].add(topic_id)
        tree.refresh()
        refresh_results()

    def select_chapter(topic_id: str, chapter_id: str) -> None:
        state['topic'] = topic_id
        state['chapter'] = chapter_id
        state['expanded'].add(topic_id)
        tree.refresh()
        refresh_results()

    with ui.element('div').style(
        'display:grid;grid-template-columns:256px minmax(0,1fr) 440px;'
        'height:calc(100vh - 64px);min-width:1120px;overflow:hidden;background:#0B0F17;'
    ):
        # left -------------------------------------------------------------
        with ui.element('div').classes('flex flex-col ch-scroll').style(
            'min-height:0;border-right:1px solid rgba(255,255,255,.10);overflow-y:auto;'
        ):
            with ui.element('div').classes('p-3 flex flex-col gap-2'):
                search_input = ui.input(
                    placeholder='🔍 Tìm công thức, từ khoá...',
                    value=state['query'],
                    on_change=on_search_change,
                ).props('outlined dense clearable dark debounce=150').classes('w-full').style(
                    'background:#151B26;border-radius:10px'
                )

                @ui.refreshable
                def suggestions_box() -> None:
                    if not state['show_suggest'] or not (state['query'] or '').strip():
                        return
                    items = suggest_formulas(all_formulas, state['query'])
                    if not items:
                        return
                    with ui.element('div').classes('ch-suggest w-full'):
                        for item in items:
                            with ui.element('div').classes('ch-suggest-item').on(
                                'click', lambda _, fid=item['id']: pick_suggestion(fid)
                            ):
                                ui.label(item['name']).classes(
                                    'text-[12px] font-medium leading-snug'
                                ).style('color:#E6EDF7')
                                ui.label(
                                    f"{chapter_short_name(item['topicId'])} · "
                                    f"{section_name(item['chapterId'])}"
                                ).classes('text-[10px]').style('color:#64748B')

                suggestions_box()

                @ui.refreshable
                def facets() -> None:
                    with ui.element('div').classes('grid grid-cols-2 gap-1.5 w-full'):
                        for key, label, color in [
                            ('all', 'Tất cả', '#22D3EE'),
                            ('favorites', '★ Đã lưu', '#FBBF24'),
                            ('weak', '⚠ Cần ôn', '#FB923C'),
                            ('mastered', '✓ Đã thuộc', '#4ADE80'),
                        ]:
                            active = state['facet'] == key
                            add_button(
                                label,
                                lambda _, k=key: set_facet(k),
                                style=(
                                    f"color:{color if active else '#94A3B8'};"
                                    f"border:1px solid {('rgba(34,211,238,.45)' if active else 'rgba(255,255,255,.10)')};"
                                    f"background:{('rgba(34,211,238,.10)' if active else 'rgba(255,255,255,.02)')};"
                                    'border-radius:8px'
                                ),
                                props='flat no-caps dense',
                                classes='text-[11px] h-8 w-full',
                            )

                facets()

            tree_container = ui.element('div').classes('flex-1 px-2 pb-3')

            @ui.refreshable
            def tree() -> None:
                with ui.element('div'):
                    with ui.element('div').classes('ch-row px-2.5 py-2 mb-1 rounded').on(
                        'click', lambda: select_topic(None)
                    ):
                        ui.label('Tất cả công thức').classes('text-[12px]').style(
                            'color:#22D3EE' if state['topic'] is None else 'color:#94A3B8'
                        )
                    for chapter in CHAPTERS:
                        topic_id = chapter['id']
                        count = sum(1 for f in all_formulas if f['topicId'] == topic_id)
                        is_open = topic_id in state['expanded']
                        is_active = state['topic'] == topic_id and state['chapter'] is None
                        with ui.element('div').classes(
                            'ch-row px-2 py-1.5 flex items-start gap-2 rounded'
                        ).on('click', lambda _, tid=topic_id: select_topic(tid)):
                            ui.label(chapter['icon']).classes('text-[13px] opacity-80 mt-0.5')
                            ui.label(chapter['name']).classes(
                                'flex-1 text-[11.5px] leading-snug'
                            ).style('color:#22D3EE' if is_active else 'color:#CBD5E1')
                            ui.label(str(count)).classes('text-[10px] mt-0.5').style(
                                'color:#475569'
                            )
                            ui.label('›').classes('text-[12px] mt-0.5').style(
                                'color:#64748B;transform:rotate(90deg)' if is_open else 'color:#64748B'
                            )
                        if is_open:
                            with ui.element('div').classes('ml-3 pl-2').style(
                                'border-left:1px solid rgba(255,255,255,.10)'
                            ):
                                for section in chapter['chapters']:
                                    section_count = sum(
                                        1 for f in all_formulas if f['chapterId'] == section['id']
                                    )
                                    active_chapter = state['chapter'] == section['id']
                                    with ui.element('div').classes(
                                        'ch-row px-2 py-1 flex items-center gap-2 rounded'
                                    ).on(
                                        'click',
                                        lambda _, tid=topic_id, cid=section['id']: select_chapter(tid, cid),
                                    ):
                                        ui.label('·').style('color:#475569')
                                        ui.label(section['name']).classes(
                                            'flex-1 text-[11px] leading-snug'
                                        ).style('color:#22D3EE' if active_chapter else 'color:#94A3B8')
                                        ui.label(str(section_count)).classes('text-[9px]').style(
                                            'color:#475569'
                                        )

            with tree_container:
                tree()

            with ui.element('div').classes('p-3 flex flex-col gap-1.5').style(
                'border-top:1px solid rgba(255,255,255,.10)'
            ):
                for label, path, color in [
                    ('🃏 Flashcard', '/review/flashcard', '#22D3EE'),
                    ('🎯 Quiz 4 đáp án', '/review/quiz', '#FB923C'),
                    ('★ Kho lưu trữ', '/saved', '#FBBF24'),
                    ('⚙️ Quản trị', '/admin', '#94A3B8'),
                ]:
                    add_button(
                        label, lambda _, target=path: go(target),
                        style=f'color:{color}', props='flat no-caps dense align=left',
                        classes='w-full justify-start text-[12px]',
                    )

        # middle -----------------------------------------------------------
        with ui.element('div').classes('min-w-0 ch-scroll').style(
            'min-height:0;overflow-y:auto;padding:22px 24px 48px;'
        ):
            @ui.refreshable
            def middle() -> None:
                formulas = visible_formulas()

                if state['chapter']:
                    title = section_name(state['chapter'])
                elif state['topic']:
                    title = topic_name(state['topic'])
                elif state['facet'] == 'favorites':
                    title = 'Công thức đã lưu ★'
                elif state['facet'] == 'weak':
                    title = 'Công thức cần ôn lại'
                elif state['facet'] == 'mastered':
                    title = 'Công thức đã thuộc vững'
                else:
                    title = 'Tất cả công thức Giải tích'

                with ui.element('div').classes('flex items-end justify-between gap-4'):
                    with ui.element('div'):
                        ui.label(title).classes('text-2xl font-bold tracking-tight').style(
                            'color:#F1F5F9'
                        )
                        ui.label(f'{len(formulas)} công thức').classes('mt-1 text-[12px]').style(
                            'color:#64748B'
                        )
                    ui.label('Sắp xếp: A→Z').classes('ch-chip')

                # Keyword chips -------------------------------------------------
                with ui.element('div').classes('flex flex-wrap gap-1.5 mt-3'):
                    for chip in KEYWORD_CHIPS:
                        active_chip = normalize_ascii(state['query']) == normalize_ascii(chip)
                        ui.label(chip).classes('ch-kw').style(
                            'border-color:rgba(34,211,238,.6);background:rgba(34,211,238,.18)'
                            if active_chip else ''
                        ).on('click', lambda _, c=chip: apply_keyword(c))

                ui.element('div').classes('w-full my-4').style(
                    'height:1px;background:rgba(255,255,255,.08)'
                )

                if not formulas:
                    with ui.element('div').classes('ch-card p-6 mt-2'):
                        ui.label(
                            'Không có công thức nào. Thử bỏ bộ lọc hoặc từ khoá khác.'
                        ).classes('text-[13px] italic').style('color:#64748B')
                    return

                with ui.element('div').classes('grid grid-cols-2 gap-3 w-full'):
                    for formula in formulas:
                        card = render_formula_card(
                            formula, selected=formula['id'] == state['selected']
                        )
                        card.on('click', lambda _, fid=formula['id']: select_formula(fid))

            with ui.element('div'):
                middle()

        # right ------------------------------------------------------------
        with ui.element('div').classes('min-w-0 ch-scroll').style(
            'min-height:0;border-left:1px solid rgba(255,255,255,.10);'
            'overflow-y:auto;padding:20px 20px 48px;'
        ):
            @ui.refreshable
            def detail() -> None:
                render_detail(selected_formula(), storage)

            with ui.element('div'):
                detail()

