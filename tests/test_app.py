"""Unit tests for the greeting application."""

import unittest
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
from runpy import run_path

from app import greet


class TestGreeting(unittest.TestCase):
    def test_world_greeting(self):
        self.assertEqual(greet("World"), "Hello, World from Karim Assi!")

    def test_other_name(self):
        self.assertEqual(greet("Jenkins"), "Hello, Jenkins from Karim Assi!")

    def test_command_line_output(self):
        output = StringIO()
        app_path = Path(__file__).resolve().parents[1] / "app.py"
        with redirect_stdout(output):
            run_path(str(app_path), run_name="__main__")
        self.assertEqual(output.getvalue(), "Hello, World from Karim Assi!\n")


if __name__ == "__main__":
    unittest.main()
