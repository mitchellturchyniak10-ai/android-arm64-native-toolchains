import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location("inspect_elf", ROOT / "scripts/inspect_elf.py")
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)

class ELFParserTests(unittest.TestCase):
    def test_header(self):
        result = module.parse_header('  Class: ELF64\n  Data: 2\'s complement, little endian\n  OS/ABI: UNIX - System V\n  ABI Version: 0\n  Type: DYN (Position-Independent Executable file)\n  Machine: AArch64\n  Entry point address: 0x1000\n')
        self.assertEqual(result['class'], 'ELF64')
        self.assertTrue(result['machine'].startswith('AArch64'))

    def test_interpreter(self):
        self.assertEqual(module.parse_program_headers(' [Requesting program interpreter: /system/bin/linker64]'), '/system/bin/linker64')
        self.assertIsNone(module.parse_program_headers('no interpreter'))

    def test_dynamic(self):
        result = module.parse_dynamic(' 0 (NEEDED) Shared library: [libc.so]\n 1 (SONAME) Library soname: [libsample.so]\n 2 (RUNPATH) Library runpath: [/vendor/lib:/system/lib]\n 3 (RPATH) Library rpath: [/old/path]\n')
        self.assertEqual(result['needed'], ['libc.so'])
        self.assertEqual(result['soname'], 'libsample.so')
        self.assertEqual(result['runpath'], ['/vendor/lib', '/system/lib'])
        self.assertEqual(result['rpath'], ['/old/path'])

if __name__ == '__main__':
    unittest.main()
