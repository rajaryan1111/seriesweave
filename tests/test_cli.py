"""Run the public command in isolated processes and inspect both channels."""

import hashlib
import json
import subprocess
import sys
import unittest
from pathlib import Path


def invoke(*args: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, "-B", "-S", "-m", "seriesweave", *args],
        cwd=Path(__file__).resolve().parents[1] / "src",
        capture_output=True,
        text=True,
        timeout=10,
        check=False,
    )


class CommandTests(unittest.TestCase):
    def test_report(self) -> None:
        run = invoke()
        self.assertEqual(run.returncode, 0, run.stderr)
        for label in (
            "A/East",
            "B/East",
            "A/West",
            "B/West",
            "40 + 60",
            "42 + 58",
            "unchanged",
            "outside inventory",
        ):
            self.assertIn(label, run.stdout)
        self.assertEqual(run.stderr, "")

    def test_json_replay(self) -> None:
        one, two = invoke("--json"), invoke("demo", "--json")
        self.assertEqual((one.returncode, two.returncode), (0, 0))
        self.assertEqual(one.stdout, two.stdout)
        data = json.loads(one.stdout)
        raw = json.dumps(data["report"], sort_keys=True, separators=(",", ":")).encode()
        self.assertEqual(data["sha256"], hashlib.sha256(raw).hexdigest())
        self.assertEqual([o["delta"] for o in data["report"]["outputs"]], [2, 0])

    def test_holds_are_valid_reports(self) -> None:
        for case, statuses in (
            ("unit-conflict", ["hold", "hold"]),
            ("missing-west", ["changed", "hold"]),
        ):
            result = invoke(case, "--json")
            self.assertEqual(result.returncode, 0)
            outputs = json.loads(result.stdout)["report"]["outputs"]
            self.assertEqual([r["status"] for r in outputs], statuses)
            self.assertIsNone(outputs[1]["after"])

    def test_invalid_requests_are_bounded_and_private(self) -> None:
        for arg in (
            "duplicate",
            "unknown-case",
            "../private/hidden",
            "--wat",
            "x" * 4096,
        ):
            with self.subTest(arg=arg[:12]):
                result = invoke(arg, "--json")
                self.assertEqual(result.returncode, 2)
                self.assertEqual(result.stdout, "")
                self.assertLess(len(result.stderr), 160)
                self.assertNotIn(
                    arg if arg != "duplicate" else "Traceback", result.stderr
                )
                self.assertEqual(
                    json.loads(result.stderr)["error"],
                    "duplicate_observation"
                    if arg == "duplicate"
                    else "invalid_request",
                )

    def test_text_holds_never_show_an_invalid_total(self) -> None:
        for case, reason in (
            ("unit-conflict", "unit_conflict:B/East"),
            ("missing-west", "missing:B/West"),
        ):
            result = invoke(case)
            self.assertEqual(result.returncode, 0)
            total = next(
                line for line in result.stdout.splitlines() if "Total [" in line
            )
            self.assertIn("hold", total)
            self.assertIn(reason, total)
            self.assertNotIn(" = ", total)

    def test_extra_selector_rejected_even_without_json_switch(self) -> None:
        result = invoke("demo", "hidden-path")
        self.assertEqual((result.returncode, result.stdout), (2, ""))
        self.assertEqual(json.loads(result.stderr), {"error": "invalid_request"})
