"""Exercise the offline CLI against a tiny catalog. Run with python3 scripts/test_check.py."""

import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

PIN = 'a' * 40
TOTAL = '3 community plugins from 2 public GitHub repositories'
README = f'''# Index

**{TOTAL}**, grouped by task.

[Browse by repository](repositories.md)

| Category | Plugins | Scope |
| --- | ---: | --- |
| [Tools](catalog/tools.md) | 3 | Tools |
| [Built-ins](catalog/built-in-plugins.md) | 1 | Built-ins |
| [Legacy](catalog/earlier-p4-api.md) | 1 | Earlier API |
'''


def row(title, name, repo, folder='', pin=PIN):
    return (f'| **{title}**<br>`{name}` | Does things | '
            f'[{repo}](https://github.com/{repo}/tree/{pin}{folder}) |')


def page(title, *rows):
    return (f'[Home](../README.md)\n\n# {title}\n\n| Plugin | What it does | Source |\n'
            '| --- | --- | --- |\n' + '\n'.join(rows) + '\n\nFooter\n')


FIRST = row('Tool', 'example.a', 'Owner/Repo')
TOOLS = page('Tools', FIRST, row('tool', 'example.b', 'owner/repo', '/sub', 'b' * 64),
             row('Zoom', 'example.zoom', '3d/zoom'))


class CheckerTest(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.root = Path(temp.name)
        self.script = self.root / 'scripts/check.py'
        self.script.parent.mkdir()
        shutil.copyfile(Path(__file__).with_name('check.py'), self.script)
        self.index = self.root / 'repositories.md'
        (self.root / 'catalog').mkdir()
        (self.root / 'README.md').write_text(README)
        (self.root / 'catalog/tools.md').write_text(TOOLS)
        (self.root / 'catalog/built-in-plugins.md').write_text(page(
            'Built-ins', row('App', 'pi.app', 'earendil-works/pi', '/apps/roam/plugins/app')))
        (self.root / 'catalog/earlier-p4-api.md').write_text(page(
            'Legacy', row('Old', 'example.old', 'owner/old')))

    def check(self, *args, error=None):
        result = subprocess.run([sys.executable, self.script, *args], cwd=self.script.parent,
                                capture_output=True, text=True)
        self.assertEqual(result.returncode, 1 if error else 0, result.stderr)
        if error:
            self.assertIn(error, result.stderr)
        else:
            self.assertIn(TOTAL, result.stdout)

    def test_index(self):
        self.check(error='Missing or stale')
        self.assertFalse(self.index.exists())
        self.check('--write-repositories')
        generated = self.index.read_bytes()
        self.assertIn(b'[0-9](#0-9)', generated)
        self.assertIn('**Owner/Repo** · 2 plugins'.encode(), generated)
        self.check()
        self.check('--write-repositories')
        self.assertEqual(self.index.read_bytes(), generated)
        self.index.write_bytes(b'stale')
        self.check(error='Missing or stale')
        self.assertEqual(self.index.read_bytes(), b'stale')
        self.check('--write-repositories')
        self.assertEqual(self.index.read_bytes(), generated)

    def reject(self, path, contents, error):
        (self.root / path).write_text(contents)
        self.index.write_bytes(b'keep')
        self.check('--write-repositories', error=error)
        self.assertEqual(self.index.read_bytes(), b'keep')

    def test_readme(self):
        self.reject('README.md', README.replace(TOTAL, '1' + TOTAL), 'should say')
        self.reject('README.md', README.replace('2 public', '3 public') + f'\n**{TOTAL}**', 'should say')
        self.reject('README.md', README.replace('| 3 |', '| 2 |'), 'counted 3')
        self.reject('README.md', README + '|[Tools](catalog/tools.md) | 3 | Tools |', 'invalid category')

    def test_table_boundaries(self):
        for text in (FIRST + '\n' + TOOLS, TOOLS.replace('Footer', FIRST), TOOLS.replace('Footer', '  ' + FIRST)):
            self.reject('catalog/tools.md', text, 'unexpected row')
        self.reject('catalog/tools.md', TOOLS.replace('| Plugin', 'oops| Plugin'), 'missing table header')
        self.reject('catalog/tools.md', TOOLS.replace('[Home]', 'Home'), 'back link')

    def test_rows(self):
        for old, new, error in [
            ('<br>', '', 'tools.md:7: malformed row'),
            (PIN, 'main', 'unpinned'),
            ('[Owner/Repo]', '[other/repo]', 'malformed row'),
            ('Owner/Repo', '../Repo', 'invalid path'),
            ('/sub', '/a/../b', 'invalid path'),
            ('example.b', 'example.a', 'duplicate name'),
            ('/sub', '', 'duplicate source'),
            ('example.b', 'example.old', 'duplicate name'),
            ('example.a', 'pi.tool', 'reserved name'),
            ('Tool**', 'Zulu**', 'sort by title'),
            ('example.a', 'example.z', 'sort by title'),
        ]:
            with self.subTest(old=old, new=new):
                self.reject('catalog/tools.md', TOOLS.replace(old, new), error)


if __name__ == '__main__':
    unittest.main()
