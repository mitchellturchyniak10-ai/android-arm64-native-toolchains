import importlib.util
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("inspect_android_sysroot", ROOT / "scripts/inspect_android_sysroot.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class SysrootInspectorTests(unittest.TestCase):
    def test_count_files(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / 'a').write_text('x')
            (root / 'b').mkdir()
            (root / 'b' / 'c').write_text('y')
            count, truncated = module.count_files(root)
            self.assertEqual(count, 2)
            self.assertFalse(truncated)

    def test_missing_directory(self):
        with tempfile.TemporaryDirectory() as td:
            count, truncated = module.count_files(Path(td) / 'missing')
            self.assertEqual(count, 0)
            self.assertFalse(truncated)

    def test_sha256(self):
        with tempfile.TemporaryDirectory() as td:
            p = Path(td) / 'sample'
            p.write_bytes(b'abc')
            self.assertEqual(module.hash_file(p), 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad')

if __name__ == '__main__':
    unittest.main()
