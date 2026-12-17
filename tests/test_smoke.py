"""Verify package import and command-line startup."""

import importlib
import subprocess
import sys
import tempfile
import unittest


class SmokeTests(unittest.TestCase):
    """Check that the installed package imports and starts."""

    def test_package_import(self) -> None:
        """Import the TubeWatcher package successfully."""
        package = importlib.import_module("tubewatcher")
        self.assertEqual(package.__name__, "tubewatcher")

    def test_application_startup(self) -> None:
        """Run the installed entry point outside the repository."""
        with tempfile.TemporaryDirectory() as working_directory:
            result = subprocess.run(
                [sys.executable, "-m", "tubewatcher"],
                cwd=working_directory,
                capture_output=True,
                text=True,
                timeout=10,
                check=False,
            )

        self.assertEqual(result.returncode, 0, result.stderr)
        self.assertEqual(result.stdout, "TubeWatcher started successfully.\n")
        self.assertEqual(result.stderr, "")
