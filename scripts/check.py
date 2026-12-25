"""Check the Markdown index without contacting GitHub. Run with python3 scripts/check.py."""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
BUILTINS = 'catalog/built-in-plugins.md'
LEGACY = 'catalog/earlier-p4-api.md'
HEADER = '| Plugin | What it does | Source |\n| --- | --- | --- |'
CATEGORY = re.compile(r'\| \[([^]]+)\]\((catalog/[a-z0-9-]+\.md)\) \| (\d+) \| [^|]+ \|')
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
    for repo in sorted(community):
        letter = '0-9' if repo[0].isdigit() else repo[0].upper()
        initials.setdefault(letter, []).append(community[repo])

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


def check(write_repositories=False):
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
    require('[Browse by repository](repositories.md)' in readme, 'README.md: missing repository index link')
    pages = {}
    for line in readme.splitlines():
        if line.startswith('| ['):
            match = CATEGORY.fullmatch(line)
            require(match, f'README.md: invalid category: {line}')
            title, path, count = match.groups()
            require(path not in pages, f'Repeated category: {path}')
            pages[path] = (title, int(count))

    files = {'catalog/' + p.name for p in (ROOT / 'catalog').glob('*.md')}
    require(files == pages.keys(), f'Unlinked or missing pages: {files ^ pages.keys()}')
    require({BUILTINS, LEGACY} <= files, 'Missing built-in or legacy collection')
    names, sources = set(), set()
    repos, builtins, legacy = {}, {}, {}
    community = 0
    for path, (title, expected) in pages.items():
        collection = {BUILTINS: builtins, LEGACY: legacy}.get(path, repos)
        text = (ROOT / path).read_text(encoding='utf-8')
        require(f'\n# {title}\n' in text and '(../README.md)' in text,
                f'{path}: check heading and back link')
        intro, header, body = text.partition(HEADER + '\n')
        require(header, f'{path}: missing table header')
        table, _, footer = body.partition('\n\n')
        require('\n|' not in intro + footer, f'{path}: unexpected row outside the table')
        rows = []
        for number, line in enumerate(table.splitlines(), intro.count('\n') + 3):
            where = f'{path}:{number}'
            row = ROW.fullmatch(line)
            require(row, f'{where}: malformed row or unpinned GitHub link')
            name, repo, folder = row.group('name', 'repo', 'folder')
            source = repo.lower() + folder
            require(row['summary'].strip() and row['title'].strip(), f'{where}: empty title or summary')
            require(not {'.', '..'} & set(folder.split('/')), f'{where}: invalid path')
            require(name not in names, f'{where}: duplicate name {name}')
            require(source not in sources, f'{where}: duplicate source {source}')
            names.add(name)
            sources.add(source)
            collection.setdefault(repo.lower(), []).append(row)
            rows.append(plugin_key(row))
            if path == BUILTINS:
                require(name.startswith('pi.') and repo == 'earendil-works/pi'
                        and folder == '/apps/roam/plugins/' + name[3:],
                        f'{where}: unexpected built-in source')
            else:
                require(not name.startswith(('pi.', 'earendil.')), f'{where}: reserved name {name}')
                if path != LEGACY:
                    community += 1
        require(rows and len(rows) == expected, f'{path}: counted {len(rows)}, README says {expected}')
        require(rows == sorted(rows), f'{path}: sort by title, then name')

    total = f'{community} community plugins from {len(repos)} public GitHub repositories'
    require(total in readme, f'README.md should say: {total}')
    index = ROOT / 'repositories.md'
    rendered = repository_page(repos, builtins, legacy)
    if write_repositories:
        index.write_text(rendered, encoding='utf-8')
    require(index.is_file() and index.read_text(encoding='utf-8') == rendered,
            'Missing or stale repositories.md: run python3 scripts/check.py --write-repositories')
    print(f'OK: {total}; {pages[BUILTINS][1]} built-ins; {pages[LEGACY][1]} earlier API; {len(names)} unique names.')


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--write-repositories', action='store_true', help='refresh repositories.md from the catalog')
    check(parser.parse_args().write_repositories)
