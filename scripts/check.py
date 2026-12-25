"""Check the Markdown index without contacting GitHub. Run with python3 scripts/check.py."""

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
    r'\(https://github\.com/(?P=repo)/tree/[0-9a-f]{40}(?:[0-9a-f]{24})?(?P<folder>(?:/[\w.-]+)*)\) \|'
)


def require(condition, message):
    if not condition:
        raise SystemExit(message)


def check():
    readme = (ROOT / 'README.md').read_text(encoding='utf-8')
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
    names, sources, repos = set(), set(), set()
    community = 0
    for path, (title, expected) in pages.items():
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
            rows.append((row['title'].casefold(), name))
            if path == BUILTINS:
                require(name.startswith('pi.') and repo == 'earendil-works/pi'
                        and folder == '/apps/roam/plugins/' + name[3:],
                        f'{where}: unexpected built-in source')
            else:
                require(not name.startswith(('pi.', 'earendil.')), f'{where}: reserved name {name}')
                if path != LEGACY:
                    community += 1
                    repos.add(repo.lower())
        require(rows and len(rows) == expected, f'{path}: counted {len(rows)}, README says {expected}')
        require(rows == sorted(rows), f'{path}: sort by title, then name')

    total = f'{community} community plugins from {len(repos)} public GitHub repositories'
    require(total in readme, f'README.md should say: {total}')
    print(f'OK: {total}; {pages[BUILTINS][1]} built-ins; {pages[LEGACY][1]} earlier API; {len(names)} unique names.')


if __name__ == '__main__':
    check()
