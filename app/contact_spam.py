"""Lightweight contact-form spam checks (no external APIs)."""

import hashlib
import re
import time
from collections import defaultdict, deque
from typing import Optional

# Per-process stores (one window per gunicorn worker).
_CONTACT_HITS: dict[str, deque] = defaultdict(deque)
_RECENT_MESSAGES: dict[str, float] = {}

RATE_LIMIT = 5
RATE_WINDOW_SEC = 3600
DEDUP_WINDOW_SEC = 3600
MIN_SUBMISSION_TIME = 3
MAX_MESSAGE_LENGTH = 10000
MAX_LINKS_IN_MESSAGE = 12

_LINK_RE = re.compile(
    r'(https?://|www\.|[a-z0-9-]+\.(?:com|net|org|io|co|biz)\b)',
    re.I,
)


def client_ip(request):
    """Client IP; use X-Forwarded-For when behind ProxyFix (e.g. Render)."""
    forwarded = request.headers.get('X-Forwarded-For', '')
    if forwarded:
        return forwarded.split(',')[0].strip()
    return request.remote_addr or 'unknown'


def rate_limit_ok(ip: str) -> bool:
    now = time.time()
    hits = _CONTACT_HITS[ip]
    while hits and hits[0] < now - RATE_WINDOW_SEC:
        hits.popleft()
    if len(hits) >= RATE_LIMIT:
        return False
    hits.append(now)
    return True


def honeypot_triggered(form) -> bool:
    return bool((form.get('website') or '').strip())


def submitted_too_fast(form) -> bool:
    """True if _form_time proves the form was submitted too quickly."""
    raw = (form.get('_form_time') or '').strip()
    if not raw:
        return False
    try:
        started = float(raw)
    except (ValueError, TypeError):
        return False
    if started <= 0:
        return False
    return time.time() - started < MIN_SUBMISSION_TIME


def message_looks_spammy(message: str) -> bool:
    if len(message) > MAX_MESSAGE_LENGTH:
        return True
    if len(_LINK_RE.findall(message)) > MAX_LINKS_IN_MESSAGE:
        return True
    return False


def _message_digest(email: str, message: str) -> str:
    normalized = f"{email.strip().lower()}|{message.strip().lower()}"
    return hashlib.sha256(normalized.encode()).hexdigest()


def _prune_recent_messages(now: Optional[float] = None) -> None:
    now = now if now is not None else time.time()
    expired = [
        key for key, timestamp in _RECENT_MESSAGES.items()
        if now - timestamp > DEDUP_WINDOW_SEC
    ]
    for key in expired:
        del _RECENT_MESSAGES[key]


def is_duplicate_submission(email: str, message: str) -> bool:
    now = time.time()
    _prune_recent_messages(now)
    digest = _message_digest(email, message)
    return digest in _RECENT_MESSAGES


def remember_submission(email: str, message: str) -> None:
    now = time.time()
    _prune_recent_messages(now)
    _RECENT_MESSAGES[_message_digest(email, message)] = now


def reset_contact_spam_state_for_tests() -> None:
    """Clear in-memory counters (tests only)."""
    _CONTACT_HITS.clear()
    _RECENT_MESSAGES.clear()