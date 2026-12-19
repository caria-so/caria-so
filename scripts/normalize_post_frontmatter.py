#!/usr/bin/env python3
"""Rewrite blog post frontmatter to the artifact__agentic_commerce_II pattern."""

from __future__ import annotations

import os
import re
import subprocess
import sys

import yaml

POSTS_DIR = os.path.join(os.path.dirname(__file__), '..', 'app', 'blog', 'posts')

RELATED = {
    'artifact__agentic_commerce_I': [
        'axiom__agentic_commerce_method',
        'artifact__agentic_commerce_II',
        'atlas__agentic_commerce_market',
    ],
    'artifact__agentic_commerce_II': [
        'artifact__agentic_commerce_I',
        'axiom__agentic_commerce_method',
        'atlas__agentic_commerce_market',
    ],
    'atlas__agentic_commerce_market': [
        'artifact__agentic_commerce_I',
        'artifact__agentic_commerce_II',
        'axiom__agentic_commerce_method',
    ],
    'axiom__agentic_commerce_method': [
        'artifact__agentic_commerce_I',
        'artifact__agentic_commerce_II',
        'atlas__agentic_commerce_market',
    ],
    'axiom__what_breaks_heuristic_eval': [
        'sandbox__usability_on_steroids',
        'axiom__agentic_commerce_method',
    ],
    'eureka__scidata-hub': [
        'sandbox__ipβ-funtion_model_1',
        'eureka__biology_can_rna_build_code',
        'eureka_astrophys_TDG_Superfluid_DM_Accretion_Timescale_some_numbers',
    ],
    'eureka__biology_can_rna_build_code': [
        'eureka__scidata-hub',
        'sandbox__ipβ-funtion_model_1',
        'eureka_astrophys_TDG_Superfluid_DM_Accretion_Timescale_some_numbers',
    ],
    'eureka_astrophys_TDG_Superfluid_DM_Accretion_Timescale_some_numbers': [
        'sandbox__ipβ-funtion_model_1',
        'eureka__scidata-hub',
        'eureka__biology_can_rna_build_code',
    ],
    'ignite__frontend-as-backend-specs': [
        'ignite_generalist_researcher_reads_code',
        'ignite__stanford_brief',
    ],
    'ignite__stanford_brief': [
        'sandbox__anti-syncophancy',
        'ignite_generalist_researcher_reads_code',
        'sandbox__usability_on_steroids',
    ],
    'ignite_generalist_researcher_reads_code': [
        'ignite__stanford_brief',
        'sandbox__usability_on_steroids',
        'ignite__frontend-as-backend-specs',
    ],
    'sandbox__anti-syncophancy': [
        'ignite__stanford_brief',
        'ignite_generalist_researcher_reads_code',
    ],
    'sandbox__ipβ-funtion_model_1': [
        'eureka__scidata-hub',
        'eureka__biology_can_rna_build_code',
        'eureka_astrophys_TDG_Superfluid_DM_Accretion_Timescale_some_numbers',
    ],
    'sandbox__usability_on_steroids': [
        'axiom__what_breaks_heuristic_eval',
        'ignite_generalist_researcher_reads_code',
        'sandbox__anti-syncophancy',
    ],
}

LINK_REPLACEMENTS = {
    '/post/ecommerce__ecommerce_readiness_method': '/post/axiom__agentic_commerce_method',
    '/post/ecommerce__ecommerce_readiness_preliminary': '/post/artifact__agentic_commerce_I',
    '/post/ecommerce__ecommerce_readiness_full-run': '/post/artifact__agentic_commerce_II',
}


def _esc(value: str) -> str:
    return value.replace('\\', '\\\\').replace('"', '\\"')


def _keywords_line(keywords: list) -> str:
    return 'keywords: [' + ', '.join(str(k) for k in keywords) + ']'


def emit_frontmatter(meta: dict) -> str:
    lines = ['---']
    lines.append(f'title: "{_esc(meta["title"])}"')
    lines.append(f'thread: {meta["thread"]}')
    lines.append(_keywords_line(meta['keywords']))
    lines.append(f'author: "{_esc(meta["author"])}"')
    lines.append(f'date: "{meta["date"]}"')
    lines.append(f'summary: "{_esc(meta["summary"])}"')
    image = meta.get('image')
    if image:
        lines.append(f'image: "{_esc(str(image))}"')
    else:
        lines.append('image:')
    related = meta.get('related_posts')
    if related:
        lines.append('related_posts:')
        for slug in related:
            lines.append(f'  - {slug}')
    sections = meta.get('sections')
    if sections:
        block = yaml.dump(
            {'sections': sections},
            default_flow_style=False,
            allow_unicode=True,
            sort_keys=False,
        ).rstrip()
        lines.append(block)
    lines.append('---')
    return '\n'.join(lines) + '\n'


def _split_post(text: str) -> tuple[str, str]:
    if not text.startswith('---'):
        raise ValueError('missing frontmatter')
    _, fm, body = text.split('---', 2)
    return fm, body


def _load_from_git(rel_path: str) -> str | None:
    try:
        return subprocess.check_output(
            ['git', 'show', f'HEAD:{rel_path}'],
            stderr=subprocess.DEVNULL,
            text=True,
        )
    except subprocess.CalledProcessError:
        return None


def parse_meta(fm: str) -> dict:
    fm_clean = re.sub(r'^tags:\s*(\[\]|[\w\-,\s"]*)?\s*$', '', fm, flags=re.M)
    fm_clean = re.sub(r'^search_terms:\s*(\[\]|[\w\-,\s"]*)?\s*$', '', fm_clean, flags=re.M)
    return yaml.safe_load(fm_clean) or {}


def normalize_body(body: str) -> str:
    for old, new in LINK_REPLACEMENTS.items():
        body = body.replace(old, new)
    body = body.replace(
        '[Part three](/post/artifact__agentic_commerce_I) reports a first pilot',
        '[Part three](/post/artifact__agentic_commerce_II) reports the agent findings',
    )
    return body


def process_file(path: str, slug: str) -> None:
    rel = os.path.relpath(path, os.path.join(os.path.dirname(__file__), '..'))
    text = open(path, encoding='utf-8').read()
    meta = None
    body = ''
    for source in (text, _load_from_git(rel)):
        if not source:
            continue
        try:
            fm, body = _split_post(source)
            meta = parse_meta(fm)
            break
        except Exception:
            continue
    if meta is None:
        raise RuntimeError(f'could not parse frontmatter: {path}')

    for drop in ('tags', 'search_terms'):
        meta.pop(drop, None)

    meta.setdefault('author', 'Federico Caria')
    meta.setdefault('keywords', [])
    meta.setdefault('summary', '')
    meta.setdefault('date', '')
    if slug in RELATED:
        meta['related_posts'] = RELATED[slug]

    new_text = emit_frontmatter(meta) + normalize_body(body).lstrip('\n')
    with open(path, 'w', encoding='utf-8') as handle:
        handle.write(new_text)


def main() -> int:
    root = os.path.abspath(POSTS_DIR)
    for name in sorted(os.listdir(root)):
        if not name.endswith('.md'):
            continue
        slug = name[:-3]
        process_file(os.path.join(root, name), slug)
        print(slug)
    return 0


if __name__ == '__main__':
    sys.exit(main())