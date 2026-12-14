"""The ``--json`` envelope must be the only thing on stdout.

Regression guard for the 2026-12 MOC outage. PyMuPDF 1.28 prints its
``fitz`` deprecation notice to **stdout** (not stderr) on import. Because
``paper_notes.pdf`` imported it at module level, every CLI invocation
emitted a warning line before the JSON envelope. The Obsidian plugin parses
stdout strictly, so it failed with ``bad_json`` and surfaced
"paper-notes CLI unavailable" — Topic MOC creation was impossible even
though the CLI itself worked.

Two independent guards, because either alone can silently rot:

* static  — no module may import the legacy ``fitz`` name again;
* runtime — the envelope is one line, parses, and stderr stays quiet.

No network, no real vault: synthetic vault in a temporary directory.
"""

import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
PACKAGE = REPO / "paper_notes"


def run_cli(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, "-m", "paper_notes", *args],
        cwd=REPO,
        capture_output=True,
        text=True,
    )


class NoLegacyFitzImportTest(unittest.TestCase):
    """``import fitz`` writes to stdout; only ``import pymupdf`` is allowed."""

    def test_no_module_imports_legacy_fitz(self) -> None:
        offenders = []
        for path in sorted(PACKAGE.rglob("*.py")):
            for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
                stripped = line.strip()
                if stripped.startswith("import fitz") or stripped.startswith("from fitz"):
                    offenders.append(f"{path.relative_to(REPO)}:{lineno}: {stripped}")
        self.assertEqual(offenders, [], "legacy `fitz` import would pollute stdout")


class StdoutPurityTest(unittest.TestCase):
    def assert_single_envelope(self, result: subprocess.CompletedProcess) -> dict:
        self.assertEqual(result.returncode, 0, result.stderr)
        lines = result.stdout.splitlines()
        self.assertEqual(
            len(lines),
            1,
            f"stdout must carry exactly one line, got {len(lines)}: {lines!r}",
        )
        self.assertEqual(result.stderr, "", "stderr must stay quiet in --json mode")
        payload = json.loads(lines[0])
        self.assertEqual(payload["protocol_version"], 1)
        self.assertEqual(payload["status"], "success")
        return payload

    def test_version_emits_single_envelope(self) -> None:
        self.assert_single_envelope(run_cli("--json", "version"))

    def test_moc_create_emits_single_envelope(self) -> None:
        with tempfile.TemporaryDirectory() as td:
            payload = self.assert_single_envelope(
                run_cli("--json", "moc", "create", "--vault", td, "--title", "纯度回归")
            )
            created = Path(td) / payload["data"]["path"]
            self.assertTrue(created.exists(), payload)
            self.assertIn("kind: topic-moc", created.read_text(encoding="utf-8"))


if __name__ == "__main__":
    unittest.main()
