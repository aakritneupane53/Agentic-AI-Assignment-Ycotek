"""Run Claude's SQL on the warehouse and hand back JSON-friendly rows."""

import os
from datetime import date, datetime, time
from decimal import Decimal

import psycopg
from psycopg.rows import dict_row

MAX_ROWS = 50  # Claude reads every row; more would swamp its context
TIMEOUT_MS = 10_000


def _plain(value: object) -> object:
    if isinstance(value, Decimal):
        return float(value)
    if isinstance(value, (date, datetime, time)):
        return value.isoformat()
    return value


def run(sql: str, params: tuple | None = None) -> tuple[list[dict], bool]:
    """Return at most MAX_ROWS rows as dicts and whether more were cut off; raises psycopg.Error on failure."""
    limit = f"-c statement_timeout={TIMEOUT_MS}"
    with psycopg.connect(os.environ["DATABASE_URL"], row_factory=dict_row, options=limit) as conn:
        conn.read_only = True
        cur = conn.execute(sql, params)
        rows = cur.fetchmany(MAX_ROWS + 1) if cur.description else []
    plain = [{k: _plain(v) for k, v in row.items()} for row in rows[:MAX_ROWS]]
    return plain, len(rows) > MAX_ROWS


def last_loaded_at() -> str:
    """Return when the warehouse last loaded successfully, from the ETL load log."""
    rows, _ = run("SELECT max(loaded_at) AS loaded_at FROM etl.load_runs WHERE status = 'success'")
    return str(rows[0]["loaded_at"])
