"""Printer-host preflight selection, failure handling, and real loader checks."""
import os
import stat
from types import SimpleNamespace

import pytest

from core import klipper_preflight as backend
from core import klipper_preflight_pi as pi


ROOT = b"[mcu]\nserial: /dev/tty-test\n[printer]\nkinematics: none\nmax_velocity: 100\nmax_accel: 1000\n"


def _plan(root=ROOT):
    return SimpleNamespace(source_files=(("printer.cfg", root),), artifacts=())


def test_pi_selection_does_not_depend_on_docker(tmp_path, monkeypatch):
    monkeypatch.delenv("KACE_PI_PREFLIGHT", raising=False)
    monkeypatch.setattr(pi.sys, "platform", "linux")
    monkeypatch.setattr(pi, "BASE", tmp_path / "bundle")
    monkeypatch.setattr(pi, "_MODEL", tmp_path / "model")
    assert not pi.selected()
    pi._MODEL.write_bytes(b"Raspberry Pi 3 Model B Rev 1.2\x00")
    assert pi.selected()
    pi._MODEL.unlink()
    pi.BASE.mkdir()
    assert pi.selected()


@pytest.mark.parametrize("value", ["", "0", "1"])
def test_selected_pi_never_falls_back_to_docker(tmp_path, monkeypatch, value):
    monkeypatch.setenv("KACE_PI_PREFLIGHT", value)
    monkeypatch.setattr(pi, "BASE", tmp_path / "missing")
    monkeypatch.setattr(backend.engine, "validate_files", lambda *a, **k: pytest.fail("Docker was selected"))
    result = backend.validate_plan(_plan())
    assert result.status == "unverified"
    assert result.tree_digest == backend.plan_digest(_plan())


def test_pi_and_legacy_bridge_contexts_cannot_be_combined(monkeypatch):
    monkeypatch.setenv("KACE_PI_PREFLIGHT", "1")
    monkeypatch.setenv("KACE_STUDIO_PREFLIGHT_SESSION", "stale-session")
    result = backend.validate_plan(_plan())
    assert result.status == "unverified"
    assert "conflicting" in result.detail


def test_reject_untrusted_installation_before_running_worker(tmp_path):
    bundle = tmp_path / "bundle"
    bundle.mkdir()
    receipt = bundle / "receipt.json"
    receipt.write_text("{}")
    # The test directory is under a user-controlled or world-writable ancestor.
    with pytest.raises(RuntimeError, match="untrusted printer-host"):
        pi._trusted(receipt, stat.S_ISREG)


@pytest.mark.skipif(os.environ.get("KACE_TEST_PI_PREFLIGHT") != "1",
                    reason="requires the real provisioned printer-host bundle and user namespaces")
@pytest.mark.parametrize("suffix, status", [
    (b"", "valid"),
    (b"\n[heater_fan test]\npin: PG10\nheater: missing_preflight_heater\n", "invalid"),
    (b"\n[unknown_section]\n", "unverified"),
])
def test_pinned_printer_host_loader(suffix, status, monkeypatch):
    monkeypatch.setenv("KACE_PI_PREFLIGHT", "1")
    monkeypatch.setenv("PATH", "")  # Neither a Docker CLI nor commands on the user's PATH are needed.
    plan = _plan(ROOT + suffix)
    result = backend.validate_plan(plan)
    assert result.status == status, result.detail
    assert result.tree_digest == backend.plan_digest(plan)


@pytest.mark.skipif(os.environ.get("KACE_TEST_PI_PREFLIGHT") != "1",
                    reason="requires the real provisioned printer-host bundle and user namespaces")
def test_printer_host_exposes_only_private_inputs(tmp_path):
    # A benign diagnostic worker uses the production jail, not a fake launcher.
    # It can read the reviewed bytes but cannot see a sibling host file or write
    # its input tree. Only loopback is available in the private network namespace.
    marker = tmp_path / "outside-sandbox.txt"
    marker.write_text("host-only", encoding="utf-8")
    worker = tmp_path / "diagnostic.py"
    worker.write_text(
        "import json, socket, sys\n"
        "from pathlib import Path\n"
        f"assert not Path({str(marker)!r}).exists()\n"
        "assert not any(Path('/dev').glob('ttyUSB*'))\n"
        "assert all(name == 'lo' for _, name in socket.if_nameindex())\n"
        "tree = Path(sys.argv[1]).parent / 'tree' / 'printer.cfg'\n"
        "assert tree.read_bytes()\n"
        "try: tree.write_bytes(b'changed')\n"
        "except OSError: pass\n"
        "else: raise AssertionError('staged input is writable')\n"
        "pin = json.loads(Path(sys.argv[1]).read_text())['klipper_ref']\n"
        "result = {'schema_version': 1, 'klipper_ref': pin,\n"
        "          'results': {'plan': {'reason': 'sandbox isolation checked'}}}\n"
        "Path(sys.argv[2]).write_text(json.dumps(result))\n",
        encoding="utf-8",
    )
    result = pi.validate_files({"printer.cfg": ROOT}, pin=backend.PIN, worker=worker)
    assert result["status"] == "unverified"
    assert result["detail"] == "sandbox isolation checked"
    assert marker.read_text(encoding="utf-8") == "host-only"
