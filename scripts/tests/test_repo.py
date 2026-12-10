import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('check_repo', Path(__file__).resolve().parents[1] / 'check_repo.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class RepositoryTest(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.required = patch.object(module, 'REQUIRED', ['README.md'])
        self.required.start()
        self.addCleanup(self.required.stop)
        (self.root / 'README.md').write_text('# Test\n')

    def check(self, name=None, data=b'content\n'):
        paths = ['README.md']
        if name:
            p = self.root / name
            p.parent.mkdir(parents=True, exist_ok=True)
            p.write_bytes(data)
            paths.append(name)
        return module.validate(self.root, paths)

    def test_clean_and_missing(self):
        self.assertEqual(self.check(), [])
        self.assertTrue(module.validate(self.root, []))

    def test_private_paths(self):
        for name in ['.env.local', 'secret.p12', 'LocalData/course.txt', '.DS_Store', 'data.sqlite-wal']:
            with self.subTest(name=name):
                self.assertTrue(any('Forbidden' in e for e in self.check(name)))

    def test_credential_redaction(self):
        token = b'ghp_' + b'A' * 36
        errors = self.check('example.txt', token)
        self.assertTrue(any('credential' in e for e in errors))
        self.assertNotIn(token.decode(), '\n'.join(errors))

    def test_text_failure_and_repair(self):
        self.assertTrue(self.check('doc.md', b'bad \r\n'))
        self.assertEqual(self.check('doc.md', b'fixed\n'), [])
        self.assertTrue(self.check('doc.md', b'\xff\n'))

    def test_links_and_action_pins(self):
        self.assertTrue(self.check('doc.md', b'[missing](absent.md)\n'))
        self.assertEqual(self.check('doc.md', b'[readme](README.md)\n'), [])
        self.assertTrue(self.check('.github/workflows/test.yml', b'uses: actions/checkout@main\n'))
        self.assertEqual(self.check('.github/workflows/test.yml', b'uses: actions/checkout@' + b'a' * 40 + b'\n'), [])

    def test_symlink_rejected(self):
        (self.root / 'linked').symlink_to(self.root / 'README.md')
        self.assertTrue(any('symlink' in e for e in module.validate(self.root, ['README.md', 'linked'])))
