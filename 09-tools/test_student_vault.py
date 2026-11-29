#!/usr/bin/env python3
"""Regression tests for the portable student vault builder (no GUI or network)."""
from __future__ import annotations

import json
from pathlib import Path
import tempfile
import unittest
import zipfile

from build_student_vault import (
    M01_NOTE, build_student_vault, check_plugin, digest, safe_source, validate_links,
)

ROOT = Path(__file__).resolve().parents[1]


class StudentVaultTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.output = Path(self.temp.name)
        self.markdown = self.output / "markdown"
        self.markdown.mkdir()
        self.source = {
            "README.md": "# Student home\n",
            "04-assessments/reporting/lightweight-evidence-report.md": "# Evidence report\n",
            "02-modules/M00-course-introduction/00-module-overview.md": "# Module zero\n",
            M01_NOTE: "# Student note\n\n![[M01-img001.png]]\n\n```markdown\n[[example only]]\n```\n",
            "02-modules/M05-active-directory-overview/02-student-notes.md": "# Module five\n\n![Diagram](assets/diagram.svg)\n",
            "02-modules/M05-active-directory-overview/assets/diagram.svg": '<svg xmlns="http://www.w3.org/2000/svg"/>\n',
        }
        for name, text in self.source.items():
            target = self.markdown / name
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(text, encoding="utf-8")
        self.approved = [Path(name) for name in self.source]
        # Unlisted material in the staging tree must not enter the vault.
        (self.markdown / "unlisted.md").write_text("# Unlisted", encoding="utf-8")

    def test_portable_package(self):
        result = build_student_vault(ROOT, self.output, self.approved, "obsidian-only")
        vault = self.output / result["directory"]
        archive = self.output / result["archive"]
        manifest = json.loads((vault / "vault-manifest.json").read_text(encoding="utf-8"))
        self.assertEqual(len(manifest["withheld_assets"]), 1)
        self.assertEqual(result["archive_sha256"], digest(archive))
        self.assertFalse((vault / "unlisted.md").exists())
        self.assertFalse((vault / ".obsidian/workspace.json").exists())
        self.assertFalse((vault / ".git").exists())
        self.assertFalse((vault / "05-scenarios").exists())
        self.assertIn("not included", (vault / M01_NOTE).read_text(encoding="utf-8"))
        self.assertEqual(self.source[M01_NOTE], (self.markdown / M01_NOTE).read_text(encoding="utf-8"))
        self.assertEqual(json.loads((vault / ".obsidian/community-plugins.json").read_text()), ["dataview"])
        data = json.loads((vault / ".obsidian/plugins/dataview/data.json").read_text())
        self.assertFalse(data["enableDataviewJs"])
        self.assertFalse(data["enableInlineDataviewJs"])
        core = json.loads((vault / ".obsidian/core-plugins.json").read_text())
        self.assertFalse(core["sync"])
        self.assertFalse(core["publish"])
        self.assertTrue(core["templates"])
        for name, expected in manifest["sha256"].items():
            self.assertEqual(digest(vault / name), expected)
        for name, expected in check_plugin(ROOT)["sha256"].items():
            self.assertEqual(digest(vault / ".obsidian/plugins/dataview" / name), expected)
        with zipfile.ZipFile(archive) as z:
            self.assertIsNone(z.testzip())
            self.assertIn("obsidian-vault/.obsidian/app.json", z.namelist())
            self.assertIn("obsidian-vault/10-student-workspace/Evidence/", z.namelist())
            self.assertEqual({name for name in z.namelist() if not name.endswith("/")},
                             {p.relative_to(self.output).as_posix() for p in vault.rglob("*") if p.is_file()})

    def test_forbidden_paths(self):
        for name in ("../outside.md", "05-scenarios/test.md", ".obsidian/app.json", "09-tools/README.md"):
            with self.subTest(name=name), self.assertRaises(RuntimeError):
                safe_source(self.markdown, Path(name))

    def test_unknown_link_fails(self):
        (self.markdown / "README.md").write_text("[[unreleased-note]]\n", encoding="utf-8")
        with self.assertRaisesRegex(RuntimeError, "missing local target unreleased-note"):
            build_student_vault(ROOT, self.output, self.approved, "obsidian-only")
        self.assertFalse((self.output / "CODEC-Advanced-Student-Vault.zip").exists())

    def test_plugin_integrity(self):
        fake_root = self.output / "repository"
        vendor = fake_root / "09-tools/obsidian/vendor/dataview"
        vendor.mkdir(parents=True)
        source = ROOT / "09-tools/obsidian"
        import shutil
        shutil.copyfile(source / "plugin-lock.json", fake_root / "09-tools/obsidian/plugin-lock.json")
        for path in (source / "vendor/dataview").iterdir():
            shutil.copyfile(path, vendor / path.name)
        check_plugin(fake_root)
        with (vendor / "main.js").open("ab") as handle:
            handle.write(b"tamper")
        with self.assertRaisesRegex(RuntimeError, "altered pinned Dataview file"):
            check_plugin(fake_root)


if __name__ == "__main__":
    unittest.main()
