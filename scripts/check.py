"""Check the Markdown index without contacting GitHub. Run with python3 scripts/check.py."""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILTINS = 'catalog/built-in-plugins.md'
LEGACY = 'catalog/earlier-p4-api.md'
HEADER = '| Plugin | What it does | Source |\n| --- | --- | --- |\n'
CATEGORY = re.compile(r'\| \[([^\]|]+)\]\((catalog/[a-z0-9-]+\.md)\) \| (\d+) \| [^|]+ \|')
ROW = re.compile(
    r'\| \*\*(?P<title>[^|*]+)\*\*<br>`(?P<name>[a-z][a-z0-9-]*(?:\.[a-z][a-z0-9-]*)*)` '
    r'\| (?P<summary>[^|]+) \| \[(?P<repo>[\w.-]+/[\w.-]+)\]'
    r'\((?P<url>https://github\.com/(?P=repo)/tree/[0-9a-f]{40}(?:[0-9a-f]{24})?(?P<folder>(?:/[\w.-]+)*))\) \|'
)


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def plugin_key(row):
    return row['title'].casefold(), row['name']


def repository_list(groups):
    lines = []
    for rows in groups:
        label = f"- **{rows[0]['repo']}** · "
        plugins = [f"[{r['title']}]({r['url']}) `{r['name']}`"
                   for r in sorted(rows, key=plugin_key)]
        if len(plugins) == 1:
            lines.append(label + plugins[0])
        else:
            lines.append(f'{label}{len(plugins)} plugins')
            lines.extend('  - ' + plugin for plugin in plugins)
    return '\n'.join(lines)


def repository_page(community, builtins, legacy):
    initials = {}
    for repo, rows in sorted(community.items()):
        letter = '0-9' if repo[0].isdigit() else repo[0].upper()
        initials.setdefault(letter, []).append(rows)

    parts = [
        '<!-- Generated from catalog/ by python3 scripts/check.py --write-repositories -->',
        '[← All categories](README.md)',
        '# Browse by repository',
        'Find a GitHub owner by initial or search this page for `owner/repo`. '
        'Select a plugin title to open its source folder at the commit checked.',
        '[Community plugins](#community-plugins) · [Built-in plugins](#built-in-plugins) · '
        '[Earlier P4 API](#earlier-p4-api)',
        '## Community plugins',
        ' · '.join(f'[{letter}](#{letter.lower()})' for letter in initials),
    ]
    for letter, groups in initials.items():
        parts.extend([f'### {letter}', repository_list(groups)])
    parts.extend([
        '## Built-in plugins',
        f'These plugins ship with Pi Roam. [Built-in plugin descriptions]({BUILTINS})',
        repository_list(builtins.values()),
        '## Earlier P4 API',
        'These projects target `@earendil-works/p4`, not the current Pi Roam package. '
        f'[P4 plugin descriptions]({LEGACY})',
        repository_list(legacy[repo] for repo in sorted(legacy)),
        '[Back to top](#browse-by-repository) · [All categories](README.md)',
    ])
    return '\n\n'.join(parts) + '\n'


def read_categories(readme):
    require('[Browse by repository](repositories.md)' in readme, 'README.md: missing repository index link')
    pages = {}
    for number, line in enumerate(readme.splitlines(), 1):
        if re.match(r'\s*\|\s*\[', line):
            match = CATEGORY.fullmatch(line)
            require(match, f'README.md:{number}: invalid category: {line}')
            title, path, count = match.groups()
            require(path not in pages, f'README.md:{number}: repeated category: {path}')
            pages[path] = (title, int(count))

    files = {'catalog/' + p.name for p in (ROOT / 'catalog').glob('*.md')}
    require(files == pages.keys(), f'Unlinked or missing pages: {files ^ pages.keys()}')
    require({BUILTINS, LEGACY} <= files, 'Missing built-in or legacy collection')
    return pages


def read_page(path, title, expected):
    text = (ROOT / path).read_text(encoding='utf-8')
    intro, header, body = text.partition(HEADER)
    require(header and intro.endswith('\n'), f'{path}: missing table header')
    table, _, footer = body.partition('\n\n')
    require(f'\n# {title}\n' in intro and re.search(r'\[[^\]\n]+\]\(\.\./README\.md\)', text),
            f'{path}: check heading and back link')
    for section in (intro, footer):
        for line in section.splitlines():
            require(not line.lstrip().startswith('|'), f'{path}: unexpected row outside the table: {line}')

    lines = table.splitlines()
    require(lines and len(lines) == expected, f'{path}: counted {len(lines)}, README says {expected}')
    previous = ()
    for number, line in enumerate(lines, intro.count('\n') + header.count('\n') + 1):
        where = f'{path}:{number}'
        row = ROW.fullmatch(line)
        require(row, f'{where}: malformed row or unpinned GitHub link')
        require(row['summary'].strip() and row['title'].strip(), f'{where}: empty title or summary')
        name = row['name']
        if path == BUILTINS:
            require(name.startswith('pi.') and row['repo'] == 'earendil-works/pi'
                    and row['folder'] == '/apps/roam/plugins/' + name[3:],
                    f'{where}: unexpected built-in source')
        else:
            require(not name.startswith(('pi.', 'earendil.')), f'{where}: reserved name {name}')
        key = plugin_key(row)
        require(previous <= key, f'{where}: sort by title, then name')
        previous = key
        yield where, row


def check(write_repositories=False):
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    pages = read_categories(readme)
    names, sources = set(), set()
    repos, builtins, legacy = {}, {}, {}
    separate = {BUILTINS: builtins, LEGACY: legacy}
    for path, (title, expected) in pages.items():
        collection = separate.get(path, repos)
        for where, row in read_page(path, title, expected):
            name, repo = row['name'], row['repo'].lower()
            source = repo + row['folder']
            require(not {'.', '..'} & set(source.split('/')), f'{where}: invalid path')
            require(name not in names, f'{where}: duplicate name {name}')
            require(source not in sources, f'{where}: duplicate source {source}')
            names.add(name)
            sources.add(source)
            collection.setdefault(repo, []).append(row)

    community = sum(map(len, repos.values()))
    total = f'{community} community plugins from {len(repos)} public GitHub repositories'
    heading, _, lead = readme.partition('\n')
    require(heading.startswith('# ') and lead.lstrip().startswith(f'**{total}**'), f'README.md should say: {total}')

    index = ROOT / 'repositories.md'
    rendered = repository_page(repos, builtins, legacy)
    if write_repositories:
        index.write_text(rendered, encoding='utf-8')
    else:
        require(index.is_file() and index.read_text(encoding='utf-8') == rendered,
                'Missing or stale repositories.md: run python3 scripts/check.py --write-repositories')
    print(f'OK: {total}; {pages[BUILTINS][1]} built-ins; {pages[LEGACY][1]} earlier API; {len(names)} unique names.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-repositories', action='store_true', help='refresh repositories.md from the catalog')
    check(parser.parse_args().write_repositories)
