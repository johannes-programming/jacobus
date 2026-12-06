from __future__ import annotations

__all__: list[str] = ["TestRun"]


import os
import tempfile
import unittest
from typing import TYPE_CHECKING, Self

from jacobus import run

if TYPE_CHECKING:
    import io


class TestRun(unittest.TestCase):
    def test_run_normalizes_whitespace(self: Self, /) -> None:
        f: io.TextIOWrapper
        path: str
        result: list[str]
        tmpdir: str
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "test.txt")

            with open(path, "w") as f:
                f.write("\n\n    hello\n        world\n\n")

            run(path, indent=2)

            with open(path) as f:
                result = f.readlines()

            self.assertEqual(
                result,
                ["  hello\n", "    world\n"],
            )

    def test_run_multiple_files_and_glob(self: Self, /) -> None:
        tmpdir: str
        with tempfile.TemporaryDirectory() as tmpdir:
            self._test_run_multiple_files_and_glob(tmpdir)

    def _test_run_multiple_files_and_glob(self: Self, tmpdir: str, /) -> None:
        a: str
        b: str
        f: io.TextIOWrapper
        path: str
        a = os.path.join(tmpdir, "a.txt")
        b = os.path.join(tmpdir, "b.txt")

        for path in (a, b):
            with open(path, "w") as f:
                f.write("    x\n")

        run(os.path.join(tmpdir, "*.txt"), indent=4)

        for path in (a, b):
            with open(path) as f:
                self.assertEqual(f.readlines(), ["    x\n"])

    def test_run_deduplicates_matches(self: Self, /) -> None:
        f: io.TextIOWrapper
        path: str
        tmpdir: str
        with tempfile.TemporaryDirectory() as tmpdir:
            path = os.path.join(tmpdir, "test.txt")

            with open(path, "w") as f:
                f.write("    x\n")

            run(path, os.path.join(tmpdir, "*.txt"), indent=2)

            with open(path) as f:
                self.assertEqual(f.readlines(), ["  x\n"])


if __name__ == "__main__":
    unittest.main()
