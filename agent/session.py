"""Saved sessions: one SDK session per chat, private to its owner, resumed only while the data is unchanged."""

import json
from pathlib import Path

# chat_id (one browser chat window) -> user, loaded_at, session_id, spent; transcripts live in .home/
STORE = Path(__file__).resolve().parents[1] / ".sessions.json"
RELOADED = "The warehouse was reloaded since this chat began, so this answer starts fresh."


class NotOwner(Exception):
    """Raised when someone opens a chat that another user started."""


def load() -> dict[str, dict]:
    try:
        return json.loads(STORE.read_text())
    except (FileNotFoundError, json.JSONDecodeError):
        return {}


def lookup(chat_id: str, user: str, loaded_at: str) -> tuple[str | None, float, str | None]:
    """Return the session to resume and what it has cost so far, or a fresh start with a note on why."""
    saved = load().get(chat_id)
    if not saved:
        return None, 0.0, None
    if saved["user"] != user:
        raise NotOwner(chat_id)
    if "loaded_at" not in saved:  # saved before day 8, so its data can't be dated
        return None, 0.0, None
    if saved["loaded_at"] != loaded_at:
        return None, 0.0, RELOADED
    return saved["session_id"], saved["spent"], None


def save(chat_id: str, user: str, loaded_at: str, session_id: str, spent: float) -> None:
    """Record the chat's session, owner, the load it started on, and the session's running cost."""
    sessions = load()
    sessions[chat_id] = {"user": user, "loaded_at": loaded_at, "session_id": session_id, "spent": spent}
    tmp = STORE.with_suffix(".tmp")
    tmp.write_text(json.dumps(sessions, indent=1))
    tmp.replace(STORE)  # atomic swap: a crash never leaves half-written JSON
