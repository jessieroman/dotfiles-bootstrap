"""Behaviour of install.sh with a stub curl. No network."""

import os
import subprocess
import tempfile
import unittest
from pathlib import Path

INSTALL = Path(__file__).resolve().parents[1] / "install.sh"
SAVE = 'while [ "$1" != -o ]; do shift; done\n'


def install(curl: str) -> subprocess.CompletedProcess[str]:
    """Run install.sh with `curl` as the body of the curl command."""
    with tempfile.TemporaryDirectory() as tmp:
        stub = Path(tmp) / "curl"
        _ = stub.write_text(f"#!/bin/sh\n{SAVE}{curl}\n")
        stub.chmod(0o755)
        env = {**os.environ, "PATH": f"{tmp}:{os.environ['PATH']}"}
        return subprocess.run(
            ["sh", str(INSTALL), "one"],
            env=env,
            capture_output=True,
            text=True,
            check=False,
        )


class Install(unittest.TestCase):
    def test_runs_the_devbox_installer_and_keeps_its_exit_code(self):
        proc = install("""echo 'echo "up.sh $*"; exit 7' > "$2" """)
        self.assertEqual(
            (proc.returncode, proc.stdout), (7, "up.sh one\n"), proc.stderr
        )

    def test_failed_download_runs_nothing(self):
        proc = install("""echo 'echo ran' > "$2"; exit 22""")
        self.assertEqual((proc.returncode, proc.stdout), (22, ""), proc.stderr)


if __name__ == "__main__":
    unittest.main()
