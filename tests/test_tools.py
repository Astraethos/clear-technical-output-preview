from __future__ import annotations
import tempfile
import unittest
from pathlib import Path

from tools import export_standards, install_skill, verify

ROOT=Path(__file__).resolve().parents[1]

class InstallerTests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(); self.addCleanup(self.tmp.cleanup)
        self.base=Path(self.tmp.name).resolve()
        self.source=self.base/'source'; self.source.mkdir()
        (self.source/'SKILL.md').write_text('test skill\n',encoding='utf-8')
        (self.source/'references').mkdir()
        (self.source/'references'/'rules.md').write_text('rules\n',encoding='utf-8')
        self.target=self.base/'user'/'skill'

    def test_new_install(self):
        install_skill.install(self.source,self.target)
        self.assertEqual(install_skill.snapshot(self.source),install_skill.snapshot(self.target))

    def test_exact_install_is_idempotent(self):
        install_skill.install(self.source,self.target)
        before=(self.target/'SKILL.md').stat().st_mtime_ns
        self.assertIn('Already',install_skill.install(self.source,self.target))
        self.assertEqual(before,(self.target/'SKILL.md').stat().st_mtime_ns)

    def test_conflict_not_overwritten(self):
        install_skill.install(self.source,self.target)
        (self.target/'SKILL.md').write_text('local edits',encoding='utf-8')
        with self.assertRaises(ValueError): install_skill.install(self.source,self.target)
        self.assertEqual((self.target/'SKILL.md').read_text(),'local edits')

    def test_extra_target_file_is_conflict(self):
        install_skill.install(self.source,self.target)
        (self.target/'other.txt').write_text('preserve')
        with self.assertRaises(ValueError): install_skill.check(self.source,self.target)

    def test_missing_check_is_read_only(self):
        with self.assertRaises(ValueError): install_skill.check(self.source,self.target)
        self.assertFalse(self.target.exists())

    def test_missing_source_entry_rejected(self):
        (self.source/'SKILL.md').unlink()
        with self.assertRaises(ValueError): install_skill.install(self.source,self.target)
        self.assertFalse(self.target.exists())

    def test_symlink_source_refused(self):
        (self.source/'link.md').symlink_to(self.source/'SKILL.md')
        with self.assertRaises(ValueError): install_skill.install(self.source,self.target)

    def test_symlink_target_parent_refused(self):
        real=self.base/'real'; real.mkdir()
        (self.base/'alias').symlink_to(real,target_is_directory=True)
        with self.assertRaises(ValueError): install_skill.install(self.source,self.base/'alias'/'skill')
        self.assertFalse((real/'skill').exists())

class PackageTests(unittest.TestCase):
    def test_standard_exports_are_current(self):
        for name,text in export_standards.render(ROOT).items():
            self.assertEqual((ROOT/'standards'/name).read_text(encoding='utf-8'),text)

    def test_heading_shift_preserves_fenced_literal(self):
        source='# Top\n```python\n# literal\n```\n## Next\n'
        shifted=export_standards.subordinate(source)
        self.assertIn('## Top',shifted)
        self.assertIn('```python\n# literal\n```',shifted)
        self.assertIn('### Next',shifted)

    def test_package_validation(self):
        self.assertEqual(verify.inspect(ROOT),[])

if __name__=='__main__':
    unittest.main()
