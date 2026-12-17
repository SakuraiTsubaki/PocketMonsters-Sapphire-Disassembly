import hashlib
import json
import pathlib
import unittest

ROOT = pathlib.Path(__file__).parents[1]
VARIANT = "rtc-full-reset"
LENGTH = 92
CALLS = 4
RTC = True


class DoSoftResetDisassemblyTests(unittest.TestCase):
    def test_release_matrix(self):
        summary = json.loads((ROOT / "analysis/do-soft-reset-disassembly-summary.json").read_text())
        catalog = json.loads(next((ROOT / "analysis").glob("*-global-release-catalog.json")).read_text())
        self.assertEqual(summary["axis"], "Disassembly")
        self.assertEqual(summary["release_count"], len(catalog["releases"]))
        self.assertEqual(catalog["releases"][0]["language"], "Japanese")
        for release in summary["releases"]:
            evidence = json.loads((ROOT / release["evidence"]["map"]).read_text())
            self.assertEqual(evidence["function"]["variant"], VARIANT)
            self.assertEqual(evidence["function"]["rom_code_range"]["length"], LENGTH)
            self.assertEqual(len(evidence["calls"]), CALLS)
            self.assertEqual(evidence["behavior"]["rtc_protected"], RTC)
            self.assertEqual(evidence["behavior"]["dma_channels_stopped"], [1, 2, 3])
            self.assertFalse(evidence["raw_rom_bytes_included"])

    def test_manifest(self):
        manifest = json.loads((ROOT / "manifests/do-soft-reset-disassembly.json").read_text())
        for output in manifest["outputs"]:
            self.assertEqual(hashlib.sha256((ROOT / output["path"]).read_bytes()).hexdigest(),
                             output["sha256"])


if __name__ == "__main__":
    unittest.main()

