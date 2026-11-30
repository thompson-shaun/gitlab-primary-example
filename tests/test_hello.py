from pathlib import Path
import subprocess
import sys
import unittest

from src.hello import greet


ROOT = Path(__file__).resolve().parents[1]


class HelloTest(unittest.TestCase):
    def test_named_greeting(self):
        self.assertEqual(greet("Reviewer"), "Hello, Reviewer!")

    def test_default_cli(self):
        result = subprocess.run(
            [sys.executable, "-m", "src.hello"],
            cwd=ROOT, capture_output=True, text=True, check=True,
        )
        self.assertEqual(result.stdout, "Hello, world!\n")

    def test_named_cli(self):
        result = subprocess.run(
            [sys.executable, "-m", "src.hello", "Torii"],
            cwd=ROOT, capture_output=True, text=True, check=True,
        )
        self.assertEqual(result.stdout, "Hello, Torii!\n")


if __name__ == "__main__":
    unittest.main()
