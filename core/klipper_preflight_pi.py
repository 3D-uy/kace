"""Run the pinned Klipper loader on the provisioned Linux printer host."""

import json
import os
from pathlib import Path
import stat
import subprocess
import sys
import tempfile

from core import klipper_preflight_engine as engine
from core.studio_preflight import MAX_CONTENT_BYTES, MAX_FILES, MAX_RESPONSE_BYTES


BASE = Path("/opt/kace-preflight")
_MODEL = Path("/proc/device-tree/model")
_BWRAP = Path("/usr/bin/bwrap")


def selected():
    if "KACE_PI_PREFLIGHT" in os.environ:
        if os.environ["KACE_PI_PREFLIGHT"] != "1":
            raise RuntimeError("invalid printer-host preflight selection")
        return True
    if sys.platform != "linux":
        return False
    if BASE.exists() or BASE.is_symlink():
        return True
    try:
        return b"raspberry pi" in _MODEL.read_bytes().lower()
    except FileNotFoundError:
        return False


def _trusted(path, kind):
    """All bundle ancestors and the installed object must be root-controlled."""
    for item in (*reversed(path.parents), path):
        info = item.lstat()
        matches = kind(info.st_mode) if item == path else stat.S_ISDIR(info.st_mode)
        if not matches or info.st_uid != 0 or info.st_mode & 0o022:
            raise RuntimeError(f"untrusted printer-host preflight path: {item}")


def _command(bundle, stage):
    # Make a private root. Debian/Raspberry Pi OS use the system Python, its
    # distro packages and the architecture's dynamic loader from these paths.
    # Don't expose the host root, home, real device nodes, procfs or run sockets.
    args = [str(_BWRAP), "--unshare-all", "--die-with-parent", "--new-session",
            "--cap-drop", "ALL", "--ro-bind", "/usr/bin", "/usr/bin",
            "--ro-bind", "/usr/lib", "/usr/lib", "--symlink", "usr/bin", "/bin"]
    for name in ("lib", "lib64"):
        host = Path("/") / name
        if host.is_dir():
            args.extend(["--ro-bind", str(host), str(host)])
    args.extend(["--ro-bind", str(bundle / "klipper"), "/opt/klipper",
                 "--ro-bind", str(bundle / "venv"), "/opt/venv",
                 "--ro-bind", str(stage), "/matrix", "--dev", "/dev",
                 "--size", "33554432", "--tmpfs", "/tmp", "--chdir", "/tmp",
                 "--remount-ro", "/", "--setenv", "HOME", "/tmp",
                 "--setenv", "KLIPPER_ROOT", "/opt/klipper",
                 "--", "/usr/bin/prlimit", "--as=536870912", "--cpu=100",
                 "--fsize=8388608", "--nofile=128", "--nproc=128", "--core=0",
                 "--", "/bin/sh", "-ec",
                 "/opt/venv/bin/python -IB /matrix/worker.py /matrix/manifest.json "
                 "/tmp/result.json >&2; exec /bin/cat /tmp/result.json"])
    return args


def validate_files(files, *, pin, worker):
    """Run the unchanged release worker against private copies of reviewed bytes."""
    engine.validate_paths(files)
    if len(files) > MAX_FILES or sum(map(len, files.values())) > MAX_CONTENT_BYTES:
        raise ValueError("configuration tree exceeds the printer-host validation limit")
    digest = engine._digest(files)
    if sys.platform != "linux":
        raise RuntimeError("the printer-host preflight requires Linux")
    bundle = BASE / pin
    _trusted(_BWRAP, stat.S_ISREG)
    _trusted(bundle / "receipt.json", stat.S_ISREG)
    _trusted(bundle / "klipper" / "klippy", stat.S_ISDIR)
    _trusted(bundle / "venv" / "bin", stat.S_ISDIR)
    if json.loads((bundle / "receipt.json").read_bytes()) != {"schema": 1, "pin": pin}:
        raise RuntimeError("printer-host preflight receipt does not match the pinned Klipper revision")

    with tempfile.TemporaryDirectory(prefix="kace-pi-preflight-") as temp:
        private = Path(temp)
        stage = private / "input"
        tree = stage / "tree"
        for name, data in files.items():
            dest = tree / name
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_bytes(data)
        manifest = {"klipper_ref": pin, "cases": [{"id": "plan", "config_path": "tree/printer.cfg",
                                                    "generation": {"status": "generated"}}]}
        (stage / "manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        (stage / "worker.py").write_bytes(worker.read_bytes())
        engine._check_staged(tree, files)
        # Bound subprocess output on disk instead of buffering arbitrary loader
        # diagnostics in the parent. The worker's rlimits also apply to its FDs.
        with tempfile.TemporaryFile() as stdout, tempfile.TemporaryFile() as stderr:
            result = subprocess.run(_command(bundle, stage), stdin=subprocess.DEVNULL,
                                    stdout=stdout, stderr=stderr, timeout=120, check=False,
                                    env={"PATH": "/usr/bin:/bin", "LC_ALL": "C"})
            if result.returncode:
                stderr.seek(max(0, stderr.tell() - 1000))
                detail = stderr.read(1000).decode("utf-8", errors="replace").strip()
                raise RuntimeError(f"printer-host Klipper validation failed ({result.returncode}): {detail}")
            stdout.seek(0)
            raw = stdout.read(MAX_RESPONSE_BYTES + 1)
            if len(raw) > MAX_RESPONSE_BYTES:
                raise RuntimeError("printer-host Klipper result exceeds size limit")
        engine._check_staged(tree, files)
        envelope = json.loads(raw)
        if (envelope.get("schema_version") != 1 or envelope.get("klipper_ref") != pin
                or set(envelope.get("results", {})) != {"plan"}):
            raise RuntimeError("invalid printer-host Klipper result envelope")
        payload = envelope["results"]["plan"]
        status = engine._classify(payload)
        detail = "invalid result"
        if isinstance(payload, dict):
            detail = payload.get("infrastructure_error") or payload.get("reason", "Klipper result unavailable")
        return {"status": status, "detail": detail, "tree_digest": digest}
