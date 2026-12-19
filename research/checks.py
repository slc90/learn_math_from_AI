"""Offline checks for this collection's Markdown conventions. See checks.md."""

import argparse
from collections import Counter, defaultdict
from pathlib import Path
import posixpath
import re
import subprocess
import sys
from urllib.parse import unquote, urlsplit
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]
RESEARCH = ROOT / 'research'
ROUTES = {p.stem for p in (ROOT / 'routes').glob('*.md')}
CASES = {p.stem for p in (RESEARCH / 'cases').glob('*.md')}
ALIASES = {'analysis': 'quadrature', 'formalization': 'revisions'}
ARCHIVES = {'archive', 'archive-algebra', 'archive-cords', 'archive-field'}
SCRIPTS = sorted((RESEARCH / 'evidence').glob('*.py'))
CONTROL = RESEARCH / 'evidence' / 'control-certificate.py'
FILES = {p.relative_to(ROOT).as_posix() for folder in (ROOT, ROOT / 'routes', RESEARCH)
         for p in (folder.rglob('*') if folder == RESEARCH else folder.glob('*'))
         if p.is_file() and p.suffix in {'.md', '.svg', '.py', '.pdf', '.typ'}}
DOCS = {f: (ROOT / f).read_text(encoding='utf-8') for f in FILES if f.endswith('.md')}


def require(test, message):
    if not test:
        raise ValueError(message)


def inspect_page(name, text):
    """Local links use ](relative/path#id). Ignore code examples, not their surrounding text."""
    explicit = re.findall(r'<a\s+(?:id|name)="([^"]+)"></a>', text)
    ids = set(explicit)
    require(len(explicit) == len(ids), f'{name} duplicate explicit anchor')
    headings = Counter()
    links = []
    stack = []
    fence = False
    math = None
    braces = 0
    width = 0
    for number, line in enumerate(text.splitlines(), 1):
        where = f'{name}:{number}'
        if line.startswith('```'):
            fence = not fence
            continue
        if fence:
            continue
        if re.match(r'^#+ ', line):
            # The links here only use simple heading slugs or explicit ASCII id tags.
            base = re.sub(r'[^\w -]', '', line.lstrip('# ').lower()).replace(' ', '-')
            ids.add(base + (f'-{headings[base]}' if headings[base] else ''))
            headings[base] += 1
        for tag in re.findall(r'</?(?:details|summary)>', line):
            if tag.startswith('</'):
                require(stack and stack.pop() == tag[2:-1], f'{where} {tag}')
            else:
                stack.append(tag[1:-1])
        if line.startswith('|'):
            count = len(re.findall(r'(?<!\\)\|', line))
            require(not width or width == count, f'{where} table width')
            width = count
        else:
            width = 0
        line = re.sub(r'`[^`\n]*`', '', line)
        require(not re.search(r'!\[\s*\]\(', line), f'{where} image needs a description')
        for raw in re.findall(r'\]\((?!https?://)([^)\n]+)\)', line):
            url = urlsplit(raw)
            require(not (url.scheme or url.netloc), f'{where} unexpected target {raw}')
            path = name
            if url.path:
                path = posixpath.normpath(posixpath.join(posixpath.dirname(name), unquote(url.path)))
            links.append((where, path, unquote(url.fragment)))
        line = re.sub(r'\]\(https?://[^)]*\)|\\\$', '', line)
        for mark in re.findall(r'\\[\\{}]|\$\$?|[{}]', line):
            if mark.startswith('$'):
                if math is None:
                    math = mark
                else:
                    require(mark == math and braces == 0, f'{where} math delimiter or brace')
                    math = None
            elif math and mark in ('{', '}'):
                braces += 1 if mark == '{' else -1
                require(braces >= 0, f'{where} stray closing brace')
        require(math != '$', f'{where} unmatched inline math')
    require(not (stack or math or fence), f'{name} unclosed section, display or code block')
    require(text.count('<details>') == text.count('<summary>'), f'{name} missing summary')
    return ids, links


def inspect_svg(name):
    tree = ET.parse(ROOT / name)
    ids = [el.attrib['id'] for el in tree.iter() if 'id' in el.attrib]
    require(len(ids) == len(set(ids)), f'{name} duplicate SVG id')
    for el in tree.iter():
        require(el.tag.split('}')[-1] not in {'script', 'foreignObject'}, f'{name} active element')
        for key, value in el.attrib.items():
            if key.split('}')[-1] in {'href', 'src'}:
                require(value.startswith('#') and value[1:] in ids, f'{name} {value}')
            for target in re.findall(r'url\(#([^)]+)\)', value):
                require(target in ids, f'{name} #{target}')


def route_groups(page, heading):
    """Return ordered sections, excluding introductions and notes without route entries."""
    groups = {}
    parts = re.split(heading, page)
    for section, block in zip(parts[1::2], parts[2::2]):
        entries = re.findall(r'\]\((?:\.\./)?routes/([\w-]+)\.md(?:#[^)]*)?\)', block)
        if entries:
            require(section not in groups, f'repeated group {section}')
            groups[section] = entries
    return groups


def check_collection():
    anchors, graph = {}, defaultdict(set)
    links = []
    for name in sorted(DOCS):
        anchors[name], refs = inspect_page(name, DOCS[name])
        links.extend(refs)
        graph[name].update(target for _, target, _ in refs)
    for where, target, fragment in links:
        require(target in FILES, f'{where} missing {target}')
        if fragment and target in DOCS:
            require(fragment in anchors[target], f'{where} missing {target}#{fragment}')
    reached = set()
    todo = ['README.md']
    while todo:
        here = todo.pop()
        if here not in reached:
            reached.add(here)
            todo.extend(graph[here] - reached)
    # PROGRESS belongs to the actual learning branch, not this reading path.
    missing = FILES - reached - {'PROGRESS.md'}
    require(not missing, f'no path from README: {sorted(missing)}')
    for name in sorted(f for f in FILES if f.endswith('.svg')):
        inspect_svg(name)
    require({ALIASES.get(s, s) for s in ROUTES} | ARCHIVES == CASES, 'route/case names differ')
    for name in ('fields', 'map', 'coverage', 'trials'):
        found = re.findall(r'\]\(\.\./routes/([\w-]+)\.md', DOCS[f'research/{name}.md'])
        actual, expected = Counter(found), Counter(ROUTES)
        require(actual == expected, f'{name}: missing {sorted((expected-actual).elements())}, '
                                    f'extra {sorted((actual-expected).elements())}')
    intro, marker, menu = DOCS['LEARNING.md'].partition('<a id="choose"></a>')
    require(intro and marker, 'no choice menu')
    require(Counter(re.findall(r'\]\(routes/([\w-]+)\.md', menu)) == Counter(ROUTES), 'choice menu')
    section = r'<a id="([\w-]+)"></a>'
    groups = route_groups(DOCS['research/map.md'], section)
    trials = route_groups(DOCS['research/trials.md'], section)
    topics = route_groups(menu, r'<details><summary>([^\n]+?)</summary>')
    require(list(groups.items()) == list(trials.items()), 'map and trial groups differ')
    require(list(groups.values()) == list(topics.values()), 'menu and map groups differ')
    for key, items in groups.items():
        for s in items:
            for back in ('LEARNING.md#choose', f'research/trials.md#{key}', f'research/map.md#{key}'):
                require(f'](../{back})' in DOCS[f'routes/{s}.md'], f'{s}: return to {back} missing')
    index = re.findall(r'\]\(cases/([\w-]+)\.md', DOCS['research/index.md'])
    require(Counter(index) == Counter(CASES), 'evidence index')
    require(f'**{len(ROUTES)} 个问题，{len(ARCHIVES)} 份档案。**' in DOCS['research/index.md'],
            'stale route/archive counts in evidence index')
    require(CONTROL in SCRIPTS, 'missing control certificate')
    require(f'第一条应报告 {len(SCRIPTS) - 1} 份通过' in DOCS['research/checks.md'],
            'stale offline replay count in checks.md')
    for s in ROUTES:
        card = f'research/cases/{ALIASES.get(s, s)}.md'
        route = f'routes/{s}.md'
        require(card in graph[route], f'{route}: link to {card} missing')
        require(route in graph[card], f'{card}: link to {route} missing')
    print(f'{len(ROUTES)} routes, {len(CASES)} cards, {len(DOCS)} Markdown pages; '
          f'{len(links)} local references, {sum(bool(l[2]) for l in links)} with fragments; '
          f'{sum(f.endswith(".svg") for f in FILES)} SVGs')


def replay(table):
    """Only on request. Read the project scripts before opting in; no Markdown is executed."""
    done = 0
    for path in SCRIPTS:
        args = [sys.executable, '-I', '-B', '-S', '-X', 'utf8', str(path)]
        if path == CONTROL:
            if table is None:
                print('Skipped control-certificate.py: requires --table (see checks.md)')
                continue
            args.append(str(table.resolve(strict=True)))
        result = subprocess.run(args, cwd=ROOT, stdin=subprocess.DEVNULL, capture_output=True,
                                encoding='utf-8', timeout=300)
        if result.returncode:
            raise RuntimeError(f'{path.name}\n{result.stdout}\n{result.stderr}')
        done += 1
    print(f'{done} evidence scripts passed')


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('--replay', action='store_true', help='also run local evidence/*.py')
    cli.add_argument('--table', type=Path, help='two integer tables from Appendix A for --replay')
    options = cli.parse_args()
    if options.table and not options.replay:
        cli.error('--table requires --replay')
    check_collection()
    if options.replay:
        replay(options.table)
