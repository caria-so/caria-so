"""Thread registry and grouping for notes — no NLP here."""

import os

import yaml

THREADS_PATH = os.path.join(os.path.dirname(__file__), 'blog', 'threads.yaml')
INBOX_SLUG = 'inbox'


def _thread_sort_order(thread):
    """YAML `order:` with no value is null — treat as default."""
    order = thread.get('order')
    if order is None:
        return 50
    try:
        return int(order)
    except (TypeError, ValueError):
        return 50


def load_thread_registry():
    """Return ordered thread definitions from threads.yaml."""
    if not os.path.isfile(THREADS_PATH):
        return _default_registry()
    with open(THREADS_PATH, 'r', encoding='utf-8') as f:
        data = yaml.safe_load(f) or {}
    threads = data.get('threads') or []
    threads = [t for t in threads if t and str(t.get('slug') or '').strip()]
    return sorted(threads, key=_thread_sort_order)


def get_thread(registry, slug):
    """Lookup thread meta; unknown slugs map to inbox."""
    for thread in registry:
        if thread.get('slug') == slug:
            return thread
    return get_fallback_thread(registry)


def get_fallback_thread(registry):
    """Return the thread marked fallback, else inbox stub."""
    for thread in registry:
        if thread.get('fallback'):
            return thread
    return {'slug': INBOX_SLUG, 'title': 'Inbox', 'color': 'hatch-neutral', 'order': 99}


def parse_manual_thread(meta):
    """Explicit thread from frontmatter; None if absent or blank."""
    raw = meta.get('thread')
    if raw is None:
        return None
    value = str(raw).strip()
    return value or None


def _normalize_string_list(raw):
    """YAML list or comma-separated string → stripped strings."""
    if raw is None:
        return []
    if isinstance(raw, str):
        raw = [part.strip() for part in raw.split(',')]
    if not isinstance(raw, list):
        return []
    out = []
    for item in raw:
        if item is None:
            continue
        value = str(item).strip()
        if value and value not in out:
            out.append(value)
    return out


def parse_keywords(meta):
    """Topic keywords — shown on the post and used in sketchboard search."""
    keywords = []
    raw = meta.get('keywords') or []
    if isinstance(raw, str):
        raw = [part.strip() for part in raw.split(',')]
    for item in raw:
        if not item:
            continue
        word = str(item).strip().lower()
        if word and word not in keywords:
            keywords.append(word)
    return keywords


def parse_search_terms(meta):
    """
    Extra sketchboard search terms only (not shown on the page).
    Accepts `search_terms`; legacy `tags` is still read for older posts.
    """
    if meta.get('search_terms') is not None:
        return [s.lower() for s in _normalize_string_list(meta.get('search_terms'))]
    if meta.get('tags') is not None:
        return [s.lower() for s in _normalize_string_list(meta.get('tags'))]
    return []


def parse_related_post_slugs(meta):
    """
    Optional `related_posts` slugs for the footer block.
    Returns None when the key is absent (fall back to same-thread siblings).
    """
    if 'related_posts' not in meta:
        return None
    return _normalize_string_list(meta.get('related_posts') or [])


def normalize_thread_slug(slug, registry):
    """Map a manual/auto slug to a registered thread, else inbox."""
    if not slug:
        return get_fallback_thread(registry)['slug']

    for thread in registry:
        if thread.get('slug') == slug:
            return thread['slug']

    lowered = str(slug).strip().lower()
    slugish = lowered.replace(' ', '-').replace('_', '-')

    for thread in registry:
        if thread.get('slug', '').lower() == slugish:
            return thread['slug']

    for thread in registry:
        if str(thread.get('title', '')).strip().lower() == lowered:
            return thread['slug']

    return get_fallback_thread(registry)['slug']


def build_thread_counts(posts, registry):
    """Count notes per registered thread slug (unknown → inbox)."""
    inbox = get_fallback_thread(registry)['slug']
    counts = {t['slug']: 0 for t in registry}
    for post in posts:
        slug = normalize_thread_slug(post.get('thread'), registry)
        counts[slug] = counts.get(slug, 0) + 1
    return counts


def thread_sort_key(post):
    """Order notes inside a column: thread_order then date."""
    from app.routes import date_sort_key

    order = post.get('thread_order')
    if order is not None:
        try:
            return (0, int(order))
        except (TypeError, ValueError):
            pass
    ts = date_sort_key(post.get('parsed_date'))
    if ts:
        return (1, -ts)
    return (2, post.get('title', ''))


def sort_thread_posts(posts):
    return sorted(posts, key=thread_sort_key)


def group_posts_by_thread(posts, registry):
    """Build column payloads for the board — every registered thread appears."""
    buckets = {t['slug']: [] for t in registry}
    inbox = get_fallback_thread(registry)['slug']

    for post in posts:
        slug = normalize_thread_slug(post.get('thread'), registry)
        buckets.get(slug, buckets[inbox]).append(post)

    columns = []
    for thread in registry:
        slug = thread['slug']
        thread_posts = sort_thread_posts(buckets.get(slug, []))
        columns.append({
            **thread,
            'posts': thread_posts,
            'count': len(thread_posts),
            'suggested_count': 0,
        })
    return columns


def _default_registry():
    return [
        {'slug': INBOX_SLUG, 'title': 'Inbox', 'color': 'hatch-neutral', 'order': 99, 'fallback': True},
    ]
