"""Local JSON persistence for independent chat conversations."""
import json
import uuid
from datetime import datetime
from pathlib import Path

CONVERSATIONS_DIR = Path(__file__).parent / "conversations"
CONVERSATIONS_DIR.mkdir(parents=True, exist_ok=True)


def _file_path(chat_id):
    # Only accept UUID-like IDs; prevents path traversal.
    try:
        safe_id = str(uuid.UUID(str(chat_id)))
    except (ValueError, TypeError, AttributeError):
        raise ValueError("Invalid conversation ID.")
    return CONVERSATIONS_DIR / f"{safe_id}.json"


def create_conversation():
    now = datetime.now().isoformat(timespec="seconds")
    chat = {
        "id": str(uuid.uuid4()),
        "title": "New conversation",
        "messages": [],
        "created_at": now,
        "updated_at": now,
    }
    save_conversation(chat)
    return chat


def save_conversation(chat):
    path = _file_path(chat["id"])
    path.write_text(
        json.dumps(chat, ensure_ascii=False, indent=2),
        encoding="utf-8",
    )


def load_conversation(chat_id):
    path = _file_path(chat_id)
    if not path.exists():
        return None
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError):
        return None


def list_conversations():
    chats = []
    for path in CONVERSATIONS_DIR.glob("*.json"):
        try:
            chat = json.loads(path.read_text(encoding="utf-8"))
            if "id" in chat and "messages" in chat:
                chats.append(chat)
        except (json.JSONDecodeError, OSError):
            continue
    return sorted(chats, key=lambda item: item.get("updated_at", ""), reverse=True)


def delete_conversation(chat_id):
    path = _file_path(chat_id)
    if path.exists():
        path.unlink()


def make_title(messages):
    for message in messages:
        if message.get("role") == "user":
            title = " ".join(message.get("content", "").split())
            return title[:40] + ("..." if len(title) > 40 else "")
    return "New conversation"
