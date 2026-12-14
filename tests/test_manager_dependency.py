import hashlib
import importlib.util
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location("dependency", Path(__file__).resolve().parents[1] / "tools/fetch_manager.py")
dep = importlib.util.module_from_spec(spec)
spec.loader.exec_module(dep)

class DependencyTests(unittest.TestCase):
    def setUp(self):
        self.data = b"\x7fELFfixture-PLDMGR_VER:1.0.1\0"
        self.digest = hashlib.sha256(self.data).hexdigest()
    def test_matching_checksum(self):
        self.assertEqual(dep.expected_hash(self.digest + "  " + dep.ASSET), self.digest)
        dep.validate(self.data, self.digest)
    def test_reject_checksum_mismatch(self):
        with self.assertRaises(ValueError): dep.validate(self.data, "0" * 64)
    def test_reject_wrong_version(self):
        with self.assertRaises(ValueError): dep.validate(self.data.replace(b"1.0.1", b"1.0.2"))
    def test_reject_non_elf(self):
        with self.assertRaises(ValueError): dep.validate(b"<html>error</html>")
    def test_missing_or_duplicate_checksum(self):
        row = self.digest + "  " + dep.ASSET
        for text in ["", row + "\n" + row, "invalid  " + dep.ASSET]:
            with self.assertRaises(ValueError): dep.expected_hash(text)
    def test_replace_failure_preserves_input(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "pldmgr.elf"
            target.write_bytes(b"previous")
            with patch.object(dep.os, "replace", side_effect=OSError("failed")):
                with self.assertRaises(OSError): dep.install(self.data, target)
            self.assertEqual(target.read_bytes(), b"previous")
            self.assertEqual(list(Path(temp).iterdir()), [target])
    def test_successful_install(self):
        with tempfile.TemporaryDirectory() as temp:
            target = Path(temp) / "pldmgr.elf"
            dep.install(self.data, target)
            self.assertEqual(target.read_bytes(), self.data)

if __name__ == "__main__": unittest.main()
