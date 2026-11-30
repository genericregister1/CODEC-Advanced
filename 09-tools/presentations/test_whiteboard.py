#!/usr/bin/env python3
"""Packaging regressions for the standalone drawing layer (no npm/browser required)."""
from pathlib import Path
import shutil
import tempfile
import unittest
import zipfile

from build_presentations import build_one

ROOT = Path(__file__).resolve().parents[2]
TOOLS = Path('09-tools/presentations')


class WhiteboardPackaging(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.module = self.root / '02-modules/M00-test'
        self.presentation = self.module / '06-presentation'
        self.presentation.mkdir(parents=True)
        (self.presentation / 'presentation.yaml').write_text(
            'module: M00\ntitle: Test\nreveal:\n  hash: true\n', encoding='utf-8')
        (self.presentation / 'slides.md').write_text('<!-- slide-id: start -->\n# Student slide\n', encoding='utf-8')
        (self.presentation / 'speaker-notes.md').write_text('## start\nCADRE-TEST-NOTE\n', encoding='utf-8')
        (self.presentation / 'assets').mkdir()
        (self.presentation / 'assets/example.txt').write_text('asset', encoding='utf-8')
        tools = self.root / TOOLS
        tools.mkdir(parents=True)
        shutil.copy2(ROOT / TOOLS / 'package.json', tools)
        shutil.copytree(ROOT / TOOLS / 'whiteboard', tools / 'whiteboard')
        # Stub only the runtime paths the existing builder requires; no claim of Reveal rendering.
        reveal = tools / 'node_modules/reveal.js'
        for name in ('dist/reveal.js', 'dist/reveal.css', 'dist/theme/black.css',
                     'dist/plugin/markdown.js', 'dist/plugin/highlight.js',
                     'dist/plugin/highlight/monokai.css', 'dist/plugin/notes.js', 'LICENSE'):
            path = reveal / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('fixture', encoding='utf-8')
        (reveal / 'package.json').write_text('{"version": "6.0.1"}', encoding='utf-8')
        theme = self.root / '06-resources/shared-media/reveal-theme/course-theme.css'
        theme.parent.mkdir(parents=True)
        theme.write_text('/* fixture */', encoding='utf-8')
        self.out = self.root / 'dist/presentations'

    def test_standalone_profiles(self):
        for profile in ('standalone-cadre', 'standalone-student'):
            with self.subTest(profile=profile):
                build_one(self.root, self.module, profile, self.out)
                target = self.out / profile / self.module.name
                html = (target / 'index.html').read_text(encoding='utf-8')
                self.assertIn('CodecWhiteboard.mount(Reveal)', html)
                self.assertIn('whiteboard/whiteboard.js', html)
                self.assertIn('whiteboard/whiteboard.css', html)
                self.assertEqual('CADRE-TEST-NOTE' in html, profile == 'standalone-cadre')
                for name in ('whiteboard.js', 'whiteboard.css'):
                    self.assertEqual((target / 'whiteboard' / name).read_bytes(),
                                     (ROOT / TOOLS / 'whiteboard' / name).read_bytes())
                self.assertEqual(sorted(p.name for p in (target / 'whiteboard').iterdir()),
                                 ['whiteboard.css', 'whiteboard.js'])

    def test_app_import_unchanged(self):
        build_one(self.root, self.module, 'app-import', self.out)
        with zipfile.ZipFile(self.out / 'app-import/M00-test-import.zip') as archive:
            self.assertEqual(set(archive.namelist()), {'presentation.yaml', 'slides.md', 'assets/example.txt'})
            self.assertNotIn(b'CADRE-TEST-NOTE', archive.read('slides.md'))

    def test_missing_whiteboard_preserves_existing_deck(self):
        target = self.out / 'standalone-cadre' / self.module.name
        target.mkdir(parents=True)
        marker = target / 'existing.txt'
        marker.touch()
        (self.root / TOOLS / 'whiteboard/whiteboard.js').unlink()
        with self.assertRaisesRegex(RuntimeError, 'Missing standalone whiteboard asset'):
            build_one(self.root, self.module, 'standalone-cadre', self.out)
        self.assertTrue(marker.exists())


if __name__ == '__main__':
    unittest.main()
