# -*- coding: utf-8 -*-
"""SQLite storage: tiến độ, bookmark ★, cần ôn lại, đã thuộc vững, công thức tự thêm."""
from __future__ import annotations

import json
import logging
import sqlite3
import time
from contextlib import contextmanager
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterator

from config import DEFAULT_DB_PATH
try:
    from data.catalog import normalize_formula
except ModuleNotFoundError:
    from catalog import normalize_formula
from data.catalog import normalize_formula

log = logging.getLogger(__name__)

_SCHEMA = """
CREATE TABLE IF NOT EXISTS progress (
    formula_id TEXT PRIMARY KEY,
    seen       INTEGER NOT NULL DEFAULT 0,
    correct    INTEGER NOT NULL DEFAULT 0,
    weak       INTEGER NOT NULL DEFAULT 0,
    mastered   INTEGER NOT NULL DEFAULT 0,
    last_seen  REAL    NOT NULL DEFAULT 0
);
CREATE TABLE IF NOT EXISTS favorites (
    formula_id TEXT PRIMARY KEY
);
CREATE TABLE IF NOT EXISTS custom_formulas (
    id         TEXT PRIMARY KEY,
    data_json  TEXT,
    is_deleted INTEGER NOT NULL DEFAULT 0
);
"""


class Storage:
    """Small synchronous SQLite gateway; every method is defensive."""

    def __init__(self, db_path: str | Path | None = None) -> None:
        self.db_path = str(db_path if db_path is not None else DEFAULT_DB_PATH)
        self._memory_conn: sqlite3.Connection | None = None
        self.init()

    @contextmanager
    def _connect(self) -> Iterator[sqlite3.Connection]:
        if self.db_path == ':memory:':
            if self._memory_conn is None:
                self._memory_conn = sqlite3.connect(':memory:', timeout=15)
                self._memory_conn.row_factory = sqlite3.Row
            conn = self._memory_conn
            try:
                yield conn
                conn.commit()
            except Exception:
                conn.rollback()
                raise
            return
        Path(self.db_path).parent.mkdir(parents=True, exist_ok=True)
        conn = sqlite3.connect(self.db_path, timeout=15)
        conn.row_factory = sqlite3.Row
        try:
            yield conn
            conn.commit()
        except Exception:
            conn.rollback()
            raise
        finally:
            conn.close()

    def init(self) -> None:
        try:
            with self._connect() as conn:
                conn.executescript(_SCHEMA)
                columns = {row['name'] for row in conn.execute('PRAGMA table_info(progress)')}
                if 'mastered' not in columns:
                    conn.execute(
                        'ALTER TABLE progress ADD COLUMN mastered INTEGER NOT NULL DEFAULT 0'
                    )
                if self.db_path != ':memory:':
                    conn.execute('PRAGMA journal_mode=WAL')
        except sqlite3.Error as exc:  # pragma: no cover
            log.error('Could not initialise database %s: %s', self.db_path, exc)

    def _now(self) -> float:
        return time.time()

    @staticmethod
    def _row_to_progress(row: sqlite3.Row) -> dict[str, Any]:
        keys = row.keys()
        return {
            'formula_id': row['formula_id'],
            'seen': int(row['seen'] or 0),
            'correct': int(row['correct'] or 0),
            'weak': bool(row['weak']),
            'mastered': bool(row['mastered']) if 'mastered' in keys else False,
            'last_seen': float(row['last_seen'] or 0.0),
        }

    def get_progress(self, formula_id: str) -> dict[str, Any] | None:
        try:
            with self._connect() as conn:
                row = conn.execute(
                    'SELECT * FROM progress WHERE formula_id = ?', (formula_id,)
                ).fetchone()
        except sqlite3.Error as exc:
            log.error('get_progress(%s) failed: %s', formula_id, exc)
            return None
        return self._row_to_progress(row) if row else None

    def all_progress(self) -> dict[str, dict[str, Any]]:
        result: dict[str, dict[str, Any]] = {}
        try:
            with self._connect() as conn:
                rows = conn.execute('SELECT * FROM progress').fetchall()
        except sqlite3.Error as exc:
            log.error('all_progress failed: %s', exc)
            return result
        for row in rows:
            item = self._row_to_progress(row)
            result[item['formula_id']] = item
        return result

    def _upsert_progress(
        self, conn: sqlite3.Connection, formula_id: str, *,
        seen_delta: int = 0, correct_delta: int = 0,
        weak: bool | None = None, mastered: bool | None = None,
    ) -> None:
        row = conn.execute(
            'SELECT seen, correct, weak, mastered FROM progress WHERE formula_id = ?',
            (formula_id,),
        ).fetchone()
        seen = (int(row['seen'] or 0) if row else 0) + seen_delta
        correct = (int(row['correct'] or 0) if row else 0) + correct_delta
        weak_value = int(weak) if weak is not None else (int(row['weak']) if row else 0)
        mastered_value = (
            int(mastered) if mastered is not None else (int(row['mastered']) if row else 0)
        )
        conn.execute(
            """
            INSERT INTO progress (formula_id, seen, correct, weak, mastered, last_seen)
            VALUES (?, ?, ?, ?, ?, ?)
            ON CONFLICT(formula_id) DO UPDATE SET
                seen = excluded.seen,
                correct = excluded.correct,
                weak = excluded.weak,
                mastered = excluded.mastered,
                last_seen = excluded.last_seen
            """,
            (formula_id, seen, correct, weak_value, mastered_value, self._now()),
        )

    def record_rating(self, formula_id: str, rating: str) -> dict[str, Any] | None:
        """Self-rating: 'know' → mastered; 'unsure'/'forgot' → need review."""
        try:
            with self._connect() as conn:
                self._upsert_progress(
                    conn, formula_id, seen_delta=1,
                    weak=rating != 'know', mastered=rating == 'know',
                )
        except sqlite3.Error as exc:
            log.error('record_rating(%s) failed: %s', formula_id, exc)
            return None
        return self.get_progress(formula_id)

    def record_quiz(self, formula_id: str, correct: bool) -> dict[str, Any] | None:
        try:
            with self._connect() as conn:
                self._upsert_progress(
                    conn, formula_id, seen_delta=1,
                    correct_delta=1 if correct else 0,
                    weak=not correct, mastered=correct,
                )
        except sqlite3.Error as exc:
            log.error('record_quiz(%s) failed: %s', formula_id, exc)
            return None
        return self.get_progress(formula_id)

    def weak_ids(self) -> set[str]:
        try:
            with self._connect() as conn:
                rows = conn.execute('SELECT formula_id FROM progress WHERE weak = 1').fetchall()
        except sqlite3.Error as exc:
            log.error('weak_ids failed: %s', exc)
            return set()
        return {row['formula_id'] for row in rows}

    def mastered_ids(self) -> set[str]:
        try:
            with self._connect() as conn:
                rows = conn.execute('SELECT formula_id FROM progress WHERE mastered = 1').fetchall()
        except sqlite3.Error as exc:
            log.error('mastered_ids failed: %s', exc)
            return set()
        return {row['formula_id'] for row in rows}

    def favorites(self) -> list[str]:
        try:
            with self._connect() as conn:
                rows = conn.execute('SELECT formula_id FROM favorites ORDER BY rowid').fetchall()
        except sqlite3.Error as exc:
            log.error('favorites failed: %s', exc)
            return []
        return [row['formula_id'] for row in rows]

    def is_favorite(self, formula_id: str) -> bool:
        try:
            with self._connect() as conn:
                row = conn.execute(
                    'SELECT 1 FROM favorites WHERE formula_id = ?', (formula_id,)
                ).fetchone()
        except sqlite3.Error as exc:
            log.error('is_favorite(%s) failed: %s', formula_id, exc)
            return False
        return row is not None

    def toggle_favorite(self, formula_id: str) -> bool:
        try:
            with self._connect() as conn:
                row = conn.execute(
                    'SELECT 1 FROM favorites WHERE formula_id = ?', (formula_id,)
                ).fetchone()
                if row:
                    conn.execute('DELETE FROM favorites WHERE formula_id = ?', (formula_id,))
                    return False
                conn.execute('INSERT INTO favorites (formula_id) VALUES (?)', (formula_id,))
                return True
        except sqlite3.Error as exc:
            log.error('toggle_favorite(%s) failed: %s', formula_id, exc)
            return False

    def set_favorite(self, formula_id: str, saved: bool) -> None:
        if self.is_favorite(formula_id) != saved:
            self.toggle_favorite(formula_id)

    def save_custom_formula(self, formula: dict[str, Any]) -> bool:
        payload = dict(formula)
        payload['source'] = 'user'
        try:
            with self._connect() as conn:
                conn.execute(
                    """
                    INSERT INTO custom_formulas (id, data_json, is_deleted)
                    VALUES (?, ?, 0)
                    ON CONFLICT(id) DO UPDATE SET
                        data_json = excluded.data_json,
                        is_deleted = 0
                    """,
                    (formula['id'], json.dumps(payload, ensure_ascii=False)),
                )
            return True
        except sqlite3.Error as exc:
            log.error('save_custom_formula(%s) failed: %s', formula.get('id'), exc)
            return False

    def delete_formula(self, formula_id: str) -> bool:
        try:
            with self._connect() as conn:
                row = conn.execute(
                    'SELECT id FROM custom_formulas WHERE id = ?', (formula_id,)
                ).fetchone()
                if row:
                    conn.execute(
                        'UPDATE custom_formulas SET is_deleted = 1 WHERE id = ?',
                        (formula_id,),
                    )
                else:
                    conn.execute(
                        'INSERT INTO custom_formulas (id, data_json, is_deleted) '
                        'VALUES (?, NULL, 1)',
                        (formula_id,),
                    )
            return True
        except sqlite3.Error as exc:
            log.error('delete_formula(%s) failed: %s', formula_id, exc)
            return False

    def custom_formulas(self) -> list[dict[str, Any]]:
        result: list[dict[str, Any]] = []
        try:
            with self._connect() as conn:
                rows = conn.execute(
                    'SELECT data_json FROM custom_formulas '
                    'WHERE is_deleted = 0 AND data_json IS NOT NULL ORDER BY rowid'
                ).fetchall()
        except sqlite3.Error as exc:
            log.error('custom_formulas failed: %s', exc)
            return result
        for row in rows:
            try:
                formula = normalize_formula(json.loads(row['data_json']))
                if formula:
                    result.append(formula)
            except Exception as exc:
                log.warning('Skipping invalid custom formula: %s', exc)
        return result

    def deleted_ids(self) -> set[str]:
        try:
            with self._connect() as conn:
                rows = conn.execute(
                    'SELECT id FROM custom_formulas WHERE is_deleted = 1'
                ).fetchall()
        except sqlite3.Error as exc:
            log.error('deleted_ids failed: %s', exc)
            return set()
        return {row['id'] for row in rows}

    def export_state(self) -> dict[str, Any]:
        return {
            'schemaVersion': 1,
            'exportedAt': datetime.now(timezone.utc).isoformat(timespec='seconds'),
            'progress': self.all_progress(),
            'favorites': self.favorites(),
            'customFormulas': self.custom_formulas(),
            'deletedIds': sorted(self.deleted_ids()),
        }

    def import_state(self, data: dict[str, Any] | str) -> dict[str, Any]:
        try:
            raw = json.loads(data) if isinstance(data, str) else data
            if not isinstance(raw, dict):
                raise ValueError('dữ liệu gốc không phải object')
        except Exception as exc:
            raise ValueError(f'Tệp JSON không hợp lệ: {exc}') from exc

        progress_raw = raw.get('progress') or {}
        if not isinstance(progress_raw, dict):
            raise ValueError('Tệp JSON không hợp lệ: progress phải là object')
        progress: dict[str, dict[str, Any]] = {}
        for key, value in progress_raw.items():
            if not isinstance(value, dict):
                raise ValueError(f'Tệp JSON không hợp lệ: progress[{key}]')
            progress[str(key)] = {
                'formula_id': str(value.get('formula_id') or key),
                'seen': int(value.get('seen') or 0),
                'correct': int(value.get('correct') or 0),
                'weak': bool(value.get('weak')),
                'mastered': bool(value.get('mastered')),
                'last_seen': float(value.get('last_seen') or 0),
            }

        favorites = raw.get('favorites') or []
        if not isinstance(favorites, list):
            raise ValueError('Tệp JSON không hợp lệ: favorites phải là mảng')
        deleted = raw.get('deletedIds') or []
        if not isinstance(deleted, list):
            raise ValueError('Tệp JSON không hợp lệ: deletedIds phải là mảng')
        custom_raw = raw.get('customFormulas') or []
        if not isinstance(custom_raw, list):
            raise ValueError('Tệp JSON không hợp lệ: customFormulas phải là mảng')
        custom: list[dict[str, Any]] = []
        for item in custom_raw:
            formula = normalize_formula(item)
            if not formula:
                raise ValueError('Tệp JSON không hợp lệ: công thức tuỳ chỉnh thiếu trường')
            formula['source'] = 'user'
            custom.append(formula)

        deleted_set = {str(x) for x in deleted if isinstance(x, str)}
        custom = [f for f in custom if f['id'] not in deleted_set]

        with self._connect() as conn:
            conn.execute('DELETE FROM progress')
            conn.execute('DELETE FROM favorites')
            conn.execute('DELETE FROM custom_formulas')
            for formula_id, item in progress.items():
                conn.execute(
                    'INSERT OR REPLACE INTO progress '
                    '(formula_id, seen, correct, weak, mastered, last_seen) '
                    'VALUES (?, ?, ?, ?, ?, ?)',
                    (formula_id, item['seen'], item['correct'], int(item['weak']),
                     int(item['mastered']), item['last_seen']),
                )
            for formula_id in favorites:
                if isinstance(formula_id, str):
                    conn.execute(
                        'INSERT OR IGNORE INTO favorites (formula_id) VALUES (?)',
                        (formula_id,),
                    )
            for formula in custom:
                conn.execute(
                    'INSERT OR REPLACE INTO custom_formulas (id, data_json, is_deleted) '
                    'VALUES (?, ?, 0)',
                    (formula['id'], json.dumps(formula, ensure_ascii=False)),
                )
            for formula_id in deleted_set:
                conn.execute(
                    'INSERT INTO custom_formulas (id, data_json, is_deleted) '
                    'VALUES (?, NULL, 1) ON CONFLICT(id) DO UPDATE SET '
                    'is_deleted = 1, data_json = NULL',
                    (formula_id,),
                )
        return raw

    def reset_all(self) -> None:
        try:
            with self._connect() as conn:
                conn.execute('DELETE FROM progress')
                conn.execute('DELETE FROM favorites')
                conn.execute('DELETE FROM custom_formulas')
        except sqlite3.Error as exc:
            log.error('reset_all failed: %s', exc)

    def stats(self) -> dict[str, int]:
        try:
            with self._connect() as conn:
                progress_rows = conn.execute('SELECT COUNT(*) FROM progress').fetchone()[0]
                favorites_rows = conn.execute('SELECT COUNT(*) FROM favorites').fetchone()[0]
                custom_rows = conn.execute(
                    'SELECT COUNT(*) FROM custom_formulas WHERE is_deleted = 0'
                ).fetchone()[0]
        except sqlite3.Error as exc:
            log.error('stats failed: %s', exc)
            return {'progress': 0, 'favorites': 0, 'custom': 0}
        return {
            'progress': int(progress_rows),
            'favorites': int(favorites_rows),
            'custom': int(custom_rows),
        }


_storage: Storage | None = None


def get_storage() -> Storage:
    global _storage
    if _storage is None:
        _storage = Storage()
    return _storage


def set_storage(storage: Storage | None) -> None:
    global _storage
    _storage = storage

