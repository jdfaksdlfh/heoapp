# -*- coding: utf-8 -*-
"""Tìm kiếm không dấu, gợi ý trực tiếp và gộp dữ liệu seed + custom."""
from __future__ import annotations

import re
import unicodedata
from typing import Any

try:
    from data.chapters import CHAPTER_BY_ID, SECTION_BY_ID
except ModuleNotFoundError:
    from chapters import CHAPTER_BY_ID, SECTION_BY_ID

def normalize_ascii(value: str) -> str:
    """Lowercase, strip Vietnamese diacritics and punctuation, collapse spaces."""
    if not value:
        return ''
    try:
        decomposed = unicodedata.normalize('NFD', value)
        stripped = ''.join(
            ch for ch in decomposed if unicodedata.category(ch) != 'Mn'
        )
        stripped = stripped.replace('đ', 'd').replace('Đ', 'D')
        stripped = stripped.replace("'", '').replace('’', '')
        stripped = re.sub(r"[^a-z0-9]+", ' ', stripped.casefold())
        return ' '.join(stripped.split())
    except Exception:  # pragma: no cover - extremely defensive
        return ' '.join(value.casefold().split())



def topic_name(topic_id: str) -> str:
    chapter = CHAPTER_BY_ID.get(topic_id)
    return chapter['name'] if chapter else '—'


def section_name(section_id: str) -> str:
    hit = SECTION_BY_ID.get(section_id)
    return hit[1]['name'] if hit else '—'


def chapter_short_name(topic_id: str) -> str:
    name = topic_name(topic_id)
    return name.split('·', 1)[1].strip() if '·' in name else name


def build_haystack(formula: dict[str, Any]) -> str:
    parts = [
        formula.get('name', ''),
        formula.get('nameAscii', ''),
        formula.get('statementText', ''),
        topic_name(formula.get('topicId', '')),
        section_name(formula.get('chapterId', '')),
        formula.get('topicId', '').replace('-', ' '),
        formula.get('chapterId', '').replace('-', ' '),
        ' '.join(formula.get('tags') or []),
    ]
    return normalize_ascii(' '.join(parts))


def matches(formula: dict[str, Any], query: str) -> bool:
    normalized = normalize_ascii(query)
    if not normalized:
        return True
    haystack = build_haystack(formula)
    return all(token in haystack for token in normalized.split())


def search_formulas(
    formulas: list[dict[str, Any]],
    query: str = '',
    *,
    topic_id: str | None = None,
    chapter_id: str | None = None,
    favorite_ids: set[str] | None = None,
    weak_ids: set[str] | None = None,
    mastered_ids: set[str] | None = None,
) -> list[dict[str, Any]]:
    result: list[dict[str, Any]] = []
    for formula in formulas:
        if topic_id and formula['topicId'] != topic_id:
            continue
        if chapter_id and formula['chapterId'] != chapter_id:
            continue
        if favorite_ids is not None and formula['id'] not in favorite_ids:
            continue
        if weak_ids is not None and formula['id'] not in weak_ids:
            continue
        if mastered_ids is not None and formula['id'] not in mastered_ids:
            continue
        if not matches(formula, query):
            continue
        result.append(formula)
    return result


def sort_formulas(formulas: list[dict[str, Any]]) -> list[dict[str, Any]]:
    return sorted(formulas, key=lambda f: normalize_ascii(f.get('name', '')))


def suggest_formulas(
    formulas: list[dict[str, Any]], query: str, limit: int = 7
) -> list[dict[str, Any]]:
    """Live suggestions while typing: prefix matches rank first."""
    normalized = normalize_ascii(query)
    if not normalized:
        return []
    tokens = normalized.split()
    scored: list[tuple[int, dict[str, Any]]] = []
    for formula in formulas:
        name = normalize_ascii(formula.get('name', ''))
        haystack = build_haystack(formula)
        if not all(token in haystack for token in tokens):
            continue
        score = 0
        if name.startswith(normalized):
            score += 100
        elif normalized in name:
            score += 60
        if any(normalize_ascii(tag).startswith(normalized) for tag in formula.get('tags') or []):
            score += 40
        if normalized in haystack:
            score += 10
        scored.append((score, formula))
    scored.sort(key=lambda item: (-item[0], normalize_ascii(item[1].get('name', ''))))
    return [formula for _, formula in scored[:limit]]


def normalize_formula(raw: Any) -> dict[str, Any] | None:
    """Coerce a dict from JSON/storage into the canonical formula shape."""
    if not isinstance(raw, dict):
        return None
    for key in ('id', 'topicId', 'chapterId', 'name', 'latex'):
        if not isinstance(raw.get(key), str) or not raw[key].strip():
            return None
    symbols = []
    for item in raw.get('symbols') or []:
        if isinstance(item, dict) and isinstance(item.get('symbol'), str):
            symbols.append({
                'symbol': item['symbol'],
                'meaning': str(item.get('meaning') or ''),
            })
    examples = []
    for item in raw.get('examples') or []:
        if not isinstance(item, dict):
            continue
        examples.append({
            'problemLatex': str(item.get('problemLatex') or ''),
            'stepsLatex': [str(s) for s in (item.get('stepsLatex') or []) if isinstance(s, str)],
            'answerLatex': str(item.get('answerLatex') or ''),
        })
    name = raw['name']
    return {
        'id': raw['id'],
        'topicId': raw['topicId'],
        'chapterId': raw['chapterId'],
        'name': name,
        'nameAscii': normalize_ascii(str(raw.get('nameAscii') or name)),
        'latex': raw['latex'],
        'statementText': str(raw.get('statementText') or ''),
        'symbols': symbols,
        'conditions': [str(c) for c in (raw.get('conditions') or []) if isinstance(c, str)],
        'examples': examples,
        'tags': [str(t) for t in (raw.get('tags') or []) if isinstance(t, str)],
        'source': 'seed' if raw.get('source') == 'seed' else 'user',
        'quizAnswerLatex': raw.get('quizAnswerLatex') if isinstance(raw.get('quizAnswerLatex'), str) else None,
    }




def seed_formulas() -> list[dict[str, Any]]:
    try:
        from data.seed_formulas import SEED_FORMULAS
    except ModuleNotFoundError:
        from seed_formulas import SEED_FORMULAS
    return list(SEED_FORMULAS)


def get_catalog(storage=None) -> list[dict[str, Any]]:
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
        from data.seed_formulas import SEED_FORMULAS
    except ModuleNotFoundError:
        try:
            from src.data.seed_formulas import SEED_FORMULAS
        except ModuleNotFoundError:
            SEED_FORMULAS = []

    storage = storage or get_storage()
    deleted = storage.deleted_ids()
    custom_list = storage.custom_formulas()
    custom = {formula['id']: formula for formula in custom_list}
    merged: list[dict[str, Any]] = []
    used: set[str] = set()
    for seed in SEED_FORMULAS:
        if seed['id'] in deleted:
            continue
        merged.append(custom.get(seed['id']) or seed)
        used.add(seed['id'])
    for formula in custom_list:
        if formula['id'] in used or formula['id'] in deleted:
            continue
        merged.append(formula)
    return merged
