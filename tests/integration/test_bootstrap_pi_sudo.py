"""Exercise the bootstrap's exact root-to-printer transition on a provisioned Linux test host."""

import hashlib
import os
from pathlib import Path
import subprocess
import tempfile

import pytest


BOOTSTRAP = Path(__file__).resolve().parents[2] / "scripts" / "bootstrap.sh"
PRINTER = os.environ.get("KACE_TEST_PI_BOOTSTRAP_USER")


@pytest.mark.skipif(os.name != "posix" or not PRINTER,
                    reason="set KACE_TEST_PI_BOOTSTRAP_USER to a test account with a home and sudo available")
@pytest.mark.parametrize("route", ["pi", "legacy", "standalone"])
def test_sudo_launch_preserves_printer_identity_and_only_selected_route(route):
    import pwd

    account = pwd.getpwnam(PRINTER)
    assert account.pw_uid != 0
    script = BOOTSTRAP.read_text(encoding="utf-8")
    function = script[script.index("run_kace_installer_as_user() {"):].split("\n}\n", 1)[0]
    # The bootstrap validates this fixture's hash and runs it exactly like a
    # downloaded installer. No SD, printer service, or external download is used.
    with tempfile.TemporaryDirectory(prefix="kace-sudo-contract-") as tmp:
        directory = Path(tmp)
        directory.chmod(0o755)
        fixture = directory / "installer.sh"
        fixture.write_text(
            'set -eu\n'
            'printf "%s\\n" "$(id -u)" "$USER" "$LOGNAME" "$HOME" "$PWD" '
            '"${KACE_PI_PREFLIGHT:-absent}" "${KACE_STUDIO_PREFLIGHT_PORT:-absent}" '
            '"${KACE_STUDIO_PREFLIGHT_SESSION:-absent}" "${KACE_STUDIO_PREFLIGHT_TOKEN:-absent}" '
            '"${KACE_TEST_PRIVATE_ENV:-absent}" "$KACE_EXPECTED_COMMIT" "$(umask)"\n',
            encoding="utf-8",
        )
        fixture.chmod(0o644)
        source = "1" * 40
        env = [
            f"PRINTER_USER={PRINTER}", f"PRINTER_HOME={account.pw_dir}",
            f"KACE_INSTALL_URL={fixture.as_uri()}", f"KACE_INSTALL_REF={source}",
            f"KACE_INSTALL_SHA256={hashlib.sha256(fixture.read_bytes()).hexdigest()}",
            "KACE_TEST_PRIVATE_ENV=must-not-reach-installer",
            f"STUDIO_PREFLIGHT_CONTEXT={int(route == 'legacy')}",
        ]
        if route == "pi":
            env.append("KACE_PI_PREFLIGHT=1")
        if route == "legacy":
            env.extend(["KACE_STUDIO_PREFLIGHT_PORT=31415", "KACE_STUDIO_PREFLIGHT_SESSION=" + "a" * 32,
                        "KACE_STUDIO_PREFLIGHT_TOKEN=" + "b" * 64])
        run = [] if os.getuid() == 0 else ["/usr/bin/sudo", "-n"]
        result = subprocess.run(
            [*run, "/usr/bin/env", "-i", "PATH=/usr/sbin:/usr/bin:/sbin:/bin", *env, "/bin/bash", "-c",
             function + "\n}\nrun_kace_installer_as_user\n"],
            capture_output=True, text=True, timeout=20,
        )
    assert result.returncode == 0, result.stderr
    *received, mask = result.stdout.splitlines()
    assert received == [
        str(account.pw_uid), PRINTER, PRINTER, account.pw_dir, account.pw_dir,
        "1" if route == "pi" else "absent",
        "31415" if route == "legacy" else "absent",
        "a" * 32 if route == "legacy" else "absent",
        "b" * 64 if route == "legacy" else "absent",
        "absent", source,
    ]
    assert int(mask, 8) & 0o022 == 0o022
