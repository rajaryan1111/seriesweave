"""Local E1 gate. Run with python3 -I -B -S tests/check.py."""

import contextlib
import io
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> int:
    sys.path.insert(0, str(ROOT / "src"))
    suite = unittest.defaultTestLoader.discover(str(ROOT / "tests"))
    result = unittest.TextTestRunner(verbosity=2).run(suite)
    if not result.testsRun or not result.wasSuccessful() or result.skipped:
        return 1

    from seriesweave.__main__ import main as run

    # Observe only application calls after imports. This is not OS confinement.
    events: list[str] = []

    def observe(event: str, args: tuple[object, ...]) -> None:
        if event.startswith(("open", "os.", "socket.", "subprocess.")):
            events.append(event)
            raise RuntimeError("unexpected external operation")

    sys.addaudithook(observe)
    with (
        contextlib.redirect_stdout(io.StringIO()),
        contextlib.redirect_stderr(io.StringIO()),
    ):
        codes = [
            run(args)
            for args in (
                [],
                ["--json"],
                ["missing-west"],
                ["unit-conflict"],
                ["duplicate"],
                ["../invalid"],
            )
        ]
    if events or codes != [0, 0, 0, 0, 2, 2]:
        return 1
    print("Offline check passed for six invocations after imports.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
