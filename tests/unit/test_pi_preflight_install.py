"""Contracts binding the privileged Pi preparer to its installer and launch mode."""

import hashlib
import os
from pathlib import Path
import re
import subprocess

import pytest

from tests.unit.test_bootstrap_protocol import _bash


ROOT = Path(__file__).resolve().parents[2]
INSTALLER = (ROOT / "install.sh").read_text(encoding="utf-8")
BOOTSTRAP = ROOT / "scripts/bootstrap.sh"


def test_privileged_helper_matches_installer_and_klipper_pin():
    helper = (ROOT / "core" / "setup_pi_preflight.sh").read_bytes().replace(b"\r\n", b"\n")
    digest = hashlib.sha256(helper).hexdigest()
    assert f"' kace-prepare {digest} < " in INSTALLER
    assert "sha256sum --check --status" in INSTALLER
    pin = re.search(r'^KLIPPER_REF="([a-f0-9]{40})"$', BOOTSTRAP.read_text(encoding="utf-8"), re.M)[1]
    assert f"\npin={pin}\n".encode() in helper


@pytest.mark.parametrize("pi,pc,accepted", [
    ("1", None, True), (None, None, True), (None, "50421", True),
    ("", None, False), ("0", None, False), ("1", "", False), ("1", "50421", False),
])
def test_bootstrap_rejects_conflicting_routes_before_changing_the_host(pi, pc, accepted):
    if not _bash():
        pytest.skip("Bash unavailable")
    env = {name: value for name, value in os.environ.items()
           if not name.startswith("KACE_STUDIO_PREFLIGHT_") and name != "KACE_PI_PREFLIGHT"}
    env["KACE_BOOTSTRAP_LIB_ONLY"] = "1"
    if pi is not None:
        env["KACE_PI_PREFLIGHT"] = pi
    if pc is not None:
        env["KACE_STUDIO_PREFLIGHT_PORT"] = pc
    result = subprocess.run([_bash(), "scripts/bootstrap.sh"], cwd=ROOT, env=env,
                            capture_output=True, text=True, timeout=10)
    assert (result.returncode == 0) == accepted, result.stderr
    if not accepted:
        assert "PREFLIGHT_CONTEXT_INVALID" in result.stdout
