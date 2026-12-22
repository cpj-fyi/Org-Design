import re
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest import TestCase
from zipfile import ZipFile

from scripts.package import build, FILES, GUIDES


class PackageTests(TestCase):
    def test_both_formats(self):
        with TemporaryDirectory() as tmp:
            out = Path(tmp)
            build(out)
            chat = (out / 'org-design-chat.md').read_text(encoding='utf-8')
            self.assertNotRegex(chat, r'\]\((?!https?://)')
            with ZipFile(out / 'org-design.zip') as archive:
                self.assertIsNone(archive.testzip())
                self.assertEqual(sorted(archive.namelist()), sorted('org-design/' + n for n in FILES))
                entry = archive.read('org-design/SKILL.md').decode()
                self.assertTrue(entry.startswith('---\nname: org-design\ndescription: '))
                self.assertLessEqual(len(entry.splitlines()[2]), 1024)
                self.assertIn(entry.splitlines()[6], chat)
                for guide in GUIDES:
                    self.assertIn('## ' + guide + '\n', chat)
                for name in archive.namelist():
                    self.assertNotRegex(name, r'/(evals|tests|private|outputs)/|\.sqlite|\.env')
                    if name.endswith('.md'):
                        for target in re.findall(r'\]\((?!https?://)([^)]+)\)', archive.read(name).decode()):
                            path = (out / name).parent / target.split('#')[0]
                            self.assertIn(path.resolve().relative_to(out.resolve()).as_posix(), archive.namelist())
