"""Load and enrich blog notes with thread placement."""

import os
import re

import yaml

from app.content_blocks import normalize_sections_document
from app.markdown_utils import (
    convert_markdown,
    create_markdown_parser,
    extract_footnote_defs,
    strip_footnote_block,
)
from app.media import normalize_static_url

POST_SECTION_MARKER = re.compile(r'<!--\s*post-section:\s*([\w-]+)\s*-->', re.IGNORECASE)
from app.notes_threads import (
    THREADS_PATH,
    get_fallback_thread,
    get_thread,
    group_posts_by_thread,
    load_thread_registry,
    normalize_thread_slug,
    parse_keywords,
    parse_manual_thread,
    parse_related_post_slugs,
    parse_search_terms,
    sort_thread_posts,
)

POSTS_DIR = os.path.join(os.path.dirname(__file__), 'blog', 'posts')

_NOTES_CACHE = {
    'posts_mtime': None,
    'threads_mtime': None,
    'notes': None,
    'registry': None,
}


def _file_mtime(path):
    try:
        return os.path.getmtime(path)
    except OSError:
        return 0


def _posts_dir_mtime(posts_dir):
    if not os.path.isdir(posts_dir):
        return 0
    mtimes = []
    for name in os.listdir(posts_dir):
        if name.endswith('.md'):
            mtimes.append(_file_mtime(os.path.join(posts_dir, name)))
    return max(mtimes) if mtimes else 0


def _cache_valid(posts_dir):
    posts_mtime = _posts_dir_mtime(posts_dir)
    threads_mtime = _file_mtime(THREADS_PATH)
    return (
        _NOTES_CACHE['notes'] is not None
        and _NOTES_CACHE['posts_mtime'] == posts_mtime
        and _NOTES_CACHE['threads_mtime'] == threads_mtime
    )


def _store_cache(posts_dir, notes, registry):
    _NOTES_CACHE['posts_mtime'] = _posts_dir_mtime(posts_dir)
    _NOTES_CACHE['threads_mtime'] = _file_mtime(THREADS_PATH)
    _NOTES_CACHE['notes'] = notes
    _NOTES_CACHE['registry'] = registry


def resolve_note_filepath(posts_dir, slug):
    direct = os.path.join(posts_dir, f'{slug}.md')
    if os.path.isfile(direct):
        return direct
    if not os.path.isdir(posts_dir):
        return None
    target = f'{slug}.md'.lower()
    for name in os.listdir(posts_dir):
        if name.lower() == target:
            return os.path.join(posts_dir, name)
    return None


def parse_note_file(filepath):
    """Read a note once — frontmatter meta + raw markdown body."""
    if not filepath or not os.path.isfile(filepath):
        return {}, ''

    try:
        with open(filepath, 'r', encoding='utf-8') as handle:
            content = handle.read()
    except OSError:
        return {}, ''

    if not content.startswith('---'):
        return {}, content

    try:
        _, front_matter, body = content.split('---', 2)
        meta = yaml.safe_load(front_matter) or {}
        return meta, body
    except (ValueError, yaml.YAMLError):
        return {}, content


def _summary_from_meta(meta, filepath, raw_text):
    filename = os.path.basename(filepath)
    return {
        'slug': meta.get('slug') or filename[:-3],
        'title': meta.get('title', 'Untitled'),
        'author': meta.get('author', 'Unknown'),
        'date': meta.get('date', ''),
        'summary': meta.get('summary', ''),
        'image': meta.get('image', ''),
        'content': '',
        'raw_text': raw_text,
        'last_modified': _file_mtime(filepath),
        'keywords': parse_keywords(meta),
        'search_terms': parse_search_terms(meta),
        'related_post_slugs': parse_related_post_slugs(meta),
    }


def attach_thread_fields(post, meta, registry):
    post = dict(post)
    post['thread_order'] = meta.get('thread_order')
    manual = parse_manual_thread(meta)
    inbox = get_fallback_thread(registry)['slug']
    thread_slug = normalize_thread_slug(manual or inbox, registry)
    thread_meta = get_thread(registry, thread_slug)
    post['thread'] = thread_slug
    post['thread_source'] = 'manual' if manual else 'inbox'
    post['thread_title'] = thread_meta.get('title', thread_slug)
    post['thread_color'] = thread_meta.get('color', 'hatch-neutral')
    return post


def _iter_note_files(posts_dir):
    if not os.path.isdir(posts_dir):
        return
    for name in sorted(os.listdir(posts_dir)):
        if name.endswith('.md'):
            yield os.path.join(posts_dir, name)


def _build_notes_index(posts_dir, parse_date_fn=None):
    registry = load_thread_registry()

    notes = []
    for filepath in _iter_note_files(posts_dir):
        meta, raw_text = parse_note_file(filepath)
        note = attach_thread_fields(_summary_from_meta(meta, filepath, raw_text), meta, registry)
        if parse_date_fn and note.get('date'):
            note['parsed_date'] = parse_date_fn(note['date'])
        notes.append(note)

    return notes, registry


def load_notes(posts_dir=POSTS_DIR, parse_date_fn=None):
    """Load note summaries for archive/listing. Cached until posts or threads change."""
    if _cache_valid(posts_dir):
        return _NOTES_CACHE['notes'], _NOTES_CACHE['registry']

    notes, registry = _build_notes_index(posts_dir, parse_date_fn)
    _store_cache(posts_dir, notes, registry)
    return notes, registry


def _sections_include_methodology(sections):
    return any(s.get('type') == 'methodology' for s in (sections or []))


def _html_with_footnotes(segment, defs, md):
    source = segment if not defs else f"{segment.rstrip()}\n\n{defs}"
    return convert_markdown(source, md)


def _build_content_chunks(raw_text, sections_by_id):
    """Split markdown on <!-- post-section: id --> and interleave structured blocks."""
    body, defs = extract_footnote_defs(raw_text)
    md = create_markdown_parser()
    chunks = []
    last = 0
    for match in POST_SECTION_MARKER.finditer(body):
        if match.start() > last:
            segment = body[last:match.start()]
            if segment.strip():
                chunks.append({
                    'type': 'html',
                    'html': _html_with_footnotes(segment, defs, md),
                })
        section_id = match.group(1)
        section = sections_by_id.get(section_id)
        if section:
            chunks.append({'type': 'section', 'section': section})
        last = match.end()
    if last < len(body):
        segment = body[last:]
        if segment.strip():
            chunks.append({
                'type': 'html',
                'html': _html_with_footnotes(segment, defs, md),
            })

    if defs:
        html_indexes = [i for i, chunk in enumerate(chunks) if chunk['type'] == 'html']
        if not chunks or chunks[-1]['type'] != 'html':
            chunks.append({'type': 'html', 'html': convert_markdown(defs, md)})
            html_indexes.append(len(chunks) - 1)
        for i in html_indexes[:-1]:
            chunks[i]['html'] = strip_footnote_block(chunks[i]['html'])
    return chunks


def hydrate_note_content(note, posts_dir=POSTS_DIR):
    """Attach rendered HTML and optional structured sections (post detail only)."""
    if not note:
        return note

    filepath = resolve_note_filepath(posts_dir, note.get('slug', ''))
    if not filepath:
        return note

    meta, raw_text = parse_note_file(filepath)
    note = dict(note)

    note['related_post_slugs'] = parse_related_post_slugs(meta)
    note['keywords'] = parse_keywords(meta)
    note['search_terms'] = parse_search_terms(meta)

    sections = meta.get('sections') or []
    if sections:
        normalize_sections_document({'sections': sections})
    sections_by_id = {s['id']: s for s in sections if s.get('id')}
    leading_sections = [s for s in sections if not s.get('id')]
    use_inline = bool(sections_by_id and POST_SECTION_MARKER.search(raw_text))

    if raw_text.strip() and not note.get('content'):
        md = create_markdown_parser()
        if use_inline:
            note['content_chunks'] = _build_content_chunks(raw_text, sections_by_id)
            body_for_toc = POST_SECTION_MARKER.sub('\n\n', raw_text)
            convert_markdown(body_for_toc, md)
            note['toc'] = getattr(md, 'toc', '')
        else:
            note['content'] = convert_markdown(raw_text, md)
            note['toc'] = getattr(md, 'toc', '')

    if sections:
        note['sections'] = leading_sections if use_inline else sections
        if meta.get('technologies'):
            note['technologies'] = meta.get('technologies')
        if meta.get('accent'):
            note['accent'] = meta.get('accent')
        note['has_methodology'] = (
            _sections_include_methodology(leading_sections)
            or _sections_include_methodology(sections_by_id.values())
        )

    if meta.get('image'):
        note['image'] = normalize_static_url(meta.get('image'))

    return note


def filter_notes_by_query(notes, query):
    if not query:
        return notes
    q = query.lower()
    return [
        n for n in notes
        if q in n.get('title', '').lower()
        or q in n.get('summary', '').lower()
        or q in n.get('content', '').lower()
        or q in n.get('raw_text', '').lower()
        or any(q in kw for kw in n.get('keywords', []))
        or any(q in term for term in n.get('search_terms', []))
    ]


def filter_notes_by_thread(notes, thread_slug):
    if not thread_slug:
        return notes
    key = thread_slug.lower()
    return [n for n in notes if n.get('thread', '').lower() == key]


def select_home_register_notes(notes_sorted, limit=8):
    """Homepage sketchboard preview: newest notes, with at least one row per active thread when possible."""
    if len(notes_sorted) <= limit:
        return list(notes_sorted)

    chosen = []
    seen_slugs = set()
    threads_seen = set()

    for note in notes_sorted:
        if len(chosen) >= limit:
            break
        thread = note.get('thread')
        if thread and thread not in threads_seen:
            chosen.append(note)
            seen_slugs.add(note['slug'])
            threads_seen.add(thread)

    for note in notes_sorted:
        if len(chosen) >= limit:
            break
        if note['slug'] not in seen_slugs:
            chosen.append(note)
            seen_slugs.add(note['slug'])

    rank = {n['slug']: i for i, n in enumerate(notes_sorted)}
    chosen.sort(key=lambda n: rank[n['slug']])
    return chosen


def get_thread_columns(notes, registry):
    return group_posts_by_thread(notes, registry)


def related_notes_in_thread(note, all_notes, limit=3):
    thread = note.get('thread')
    if not thread:
        return []
    siblings = [
        n for n in all_notes
        if n.get('slug') != note.get('slug') and n.get('thread') == thread
    ]
    return sort_thread_posts(siblings)[:limit]


def resolve_related_posts(note, all_notes, limit=3):
    """Manual `related_posts` slugs, else recent siblings in the same thread."""
    slugs = note.get('related_post_slugs')
    if slugs is not None:
        by_slug = {n['slug']: n for n in all_notes}
        return [by_slug[s] for s in slugs if s in by_slug]
    return related_notes_in_thread(note, all_notes, limit=limit)