# -*- coding: utf-8 -*-
"""Engine ôn tập: Flashcard deck & Quiz 4 đáp án."""
from __future__ import annotations

import random
from typing import Any

ALL = 'all'
WEAK = 'weak'
FAVORITES = 'favorites'
MASTERED = 'mastered'


def build_deck(
    formulas: list[dict[str, Any]],
    scope: str = ALL,
    *,
    progress: dict[str, dict[str, Any]] | None = None,
    favorites: list[str] | None = None,
    max_cards: int | None = None,
    do_shuffle: bool = True,
    seed: int | None = None,
) -> list[dict[str, Any]]:
    progress = progress or {}
    favorite_ids = set(favorites or [])
    if scope == ALL:
        deck = list(formulas)
    elif scope == WEAK:
        deck = [f for f in formulas if (progress.get(f['id']) or {}).get('weak')]
    elif scope == FAVORITES:
        deck = [f for f in formulas if f['id'] in favorite_ids]
    elif scope == MASTERED:
        deck = [f for f in formulas if (progress.get(f['id']) or {}).get('mastered')]
    else:
        deck = [f for f in formulas if f['topicId'] == scope]
    if do_shuffle:
        random.Random(seed).shuffle(deck)
    if max_cards is not None and max_cards > 0:
        deck = deck[:max_cards]
    return deck


def _pick_distractors(
    formula: dict[str, Any], pool: list[dict[str, Any]], rng: random.Random, count: int = 3
) -> list[dict[str, Any]]:
    seen_latex = {formula['latex'].strip()}
    same_topic = [
        c for c in pool
        if c['id'] != formula['id']
        and c['topicId'] == formula['topicId']
        and c['latex'].strip() not in seen_latex
    ]
    others = [
        c for c in pool
        if c['id'] != formula['id'] and c['latex'].strip() not in seen_latex
    ]
    rng.shuffle(same_topic)
    rng.shuffle(others)
    picked: list[dict[str, Any]] = []
    for candidate in same_topic + others:
        key = candidate['latex'].strip()
        if key in seen_latex:
            continue
        seen_latex.add(key)
        picked.append(candidate)
        if len(picked) == count:
            break
    return picked


def _quiz_prompt(formula: dict[str, Any]) -> str:
    statement = (formula.get('statementText') or '').strip()
    return statement or f'Chọn công thức đúng cho: {formula["name"]}'


def build_quiz_questions(
    deck: list[dict[str, Any]], seed: int | None = None
) -> list[dict[str, Any]]:
    if len(deck) < 4:
        raise ValueError('Quiz cần ít nhất 4 công thức trong bộ ôn tập.')
    questions: list[dict[str, Any]] = []
    for index, formula in enumerate(deck):
        rng = random.Random(seed + index * 7) if seed is not None else random.Random()
        distractors = _pick_distractors(formula, deck, rng)
        options = [{'latex': formula['latex'], 'correct': True}] + [
            {'latex': c['latex'], 'correct': False} for c in distractors
        ]
        option_rng = random.Random(seed + index * 13) if seed is not None else random.Random()
        option_rng.shuffle(options)
        questions.append({
            'formula_id': formula['id'],
            'prompt': _quiz_prompt(formula),
            'options': options,
            'correct_index': next(i for i, o in enumerate(options) if o['correct']),
            'topic_id': formula['topicId'],
            'name': formula['name'],
            'answer_latex': formula['latex'],
            'chapter_id': formula['chapterId'],
        })
    return questions


class QuizSession:
    def __init__(self, questions: list[dict[str, Any]]) -> None:
        self.questions = questions
        self.index = 0
        self.selected: int | None = None
        self.confirmed = False
        self.score = 0
        self.answered = 0
        self.results: list[bool] = []
        self.history: list[dict[str, Any]] = []

    @property
    def current(self) -> dict[str, Any] | None:
        if 0 <= self.index < len(self.questions):
            return self.questions[self.index]
        return None

    @property
    def finished(self) -> bool:
        return not (0 <= self.index < len(self.questions))

    @property
    def is_correct(self) -> bool:
        q = self.current
        return bool(
            q is not None and self.confirmed and self.selected is not None
            and self.selected == q['correct_index']
        )

    def select(self, option_index: int) -> None:
        q = self.current
        if self.confirmed or q is None:
            return
        if 0 <= option_index < len(q['options']):
            self.selected = option_index

    def confirm(self) -> bool | None:
        q = self.current
        if q is None or self.confirmed or self.selected is None:
            return None
        correct = self.selected == q['correct_index']
        self.confirmed = True
        self.answered += 1
        self.results.append(correct)
        if correct:
            self.score += 1
        self.history.append({
            'question': q,
            'selected': self.selected,
            'correct': correct,
        })
        return correct

    def next_question(self) -> None:
        if not self.confirmed:
            return
        self.index += 1
        self.selected = None
        self.confirmed = False

    def percent(self) -> int:
        if self.answered == 0:
            return 0
        return round(100 * self.score / self.answered)


