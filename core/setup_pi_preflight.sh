#!/usr/bin/env bash
# Prepare a private copy of Klippy for offline object loading on Debian-family Pi hosts.
# install.sh invokes this with a clean environment and a verified copy of this file.
set -euo pipefail
umask 022
cd /

if (( EUID != 0 )); then
    echo "Preparing the system Klipper validator requires root." >&2
    exit 1
fi

pin=fe4eb8650bd7de4c2100a14eaf09b0965c430e29
base=/opt/kace-preflight
target="$base/$pin"

trusted_directory() {
    [[ -d $1 && ! -L $1 && $(stat -c %u "$1") == 0 ]] &&
        [[ -z $(find "$1" -maxdepth 0 -perm /022 -print) ]]
}

trusted_directory /opt || { echo "Unsafe validator parent /opt." >&2; exit 1; }
if ! mkdir -m 0755 "$base" 2>/dev/null && [[ ! -d $base ]]; then
    echo "Could not create $base." >&2
    exit 1
fi
trusted_directory "$base" || { echo "Unsafe validator directory $base." >&2; exit 1; }
exec 8<"$base"
flock -x 8

# Debian supplies the architecture-specific Python extensions via its signed
# packages, including on armhf. Never import a printer user's Klipper/venv as root.
packages=(bubblewrap ca-certificates git gcc libc6-dev python3-venv python3-cffi
          python3-greenlet python3-jinja2 python3-serial python3-can)
missing=()
for pkg in "${packages[@]}"; do
    if [[ $(dpkg-query -W -f='${db:Status-Status}' "$pkg" 2>/dev/null) != installed ]]; then
        missing+=("$pkg")
    fi
done
if (( ${#missing[@]} )); then
    apt-get -o DPkg::Lock::Timeout=300 update
    DEBIAN_FRONTEND=noninteractive apt-get -o DPkg::Lock::Timeout=300 install -y --no-install-recommends "${missing[@]}"
fi

verify_python() {
    "$1/venv/bin/python" -IB - "$1/klipper/klippy" <<'PY'
import sys
import can, cffi, greenlet, jinja2, serial
sys.path.insert(0, sys.argv[1])
import chelper, klippy
# Load the compiled extension as well as its Python bindings. This detects a
# Python/CPU ABI change even if all the package files are still present.
chelper.get_ffi()
PY
}

receipt=$(printf '{"schema":1,"pin":"%s"}' "$pin")
if [[ -e $target || -L $target ]]; then
    trusted_directory "$target" || { echo "Unsafe validator installation $target." >&2; exit 1; }
    if [[ -n $(find "$target" \( ! -user root -o \( ! -type l -perm /022 \) \) -print -quit) ]]; then
        echo "Unexpected ownership or permissions under $target." >&2
        exit 1
    fi
    if [[ -f $target/receipt.json && $(cat "$target/receipt.json") == "$receipt" &&
          -s $target/klipper/klippy/chelper/c_helper.so ]] && verify_python "$target"; then
        echo "Pinned Klipper validator is ready."
        exit 0
    fi
fi

stage=$(mktemp -d "$base/.prepare.XXXXXXXX")
trap 'rm -rf -- "$stage"' EXIT
bundle="$stage/bundle"
mkdir -p "$bundle/klipper"
echo "Preparing the pinned Klipper validator for $(dpkg --print-architecture)..."
export GIT_CONFIG_NOSYSTEM=1 GIT_CONFIG_GLOBAL=/dev/null GIT_TERMINAL_PROMPT=0
git init --bare --quiet "$stage/git"
git --git-dir="$stage/git" fetch --depth=1 --no-tags --quiet https://github.com/Klipper3d/klipper.git "$pin"
[[ $(git --git-dir="$stage/git" rev-parse --verify 'FETCH_HEAD^{commit}') == "$pin" ]]
git --git-dir="$stage/git" archive "$pin" klippy | tar --touch -xf - -C "$bundle/klipper"

/usr/bin/python3 -I -m venv --without-pip --system-site-packages "$bundle/venv"
verify_python "$bundle"
printf '%s\n' "$receipt" > "$bundle/receipt.json"
# git archive uses group-writable modes for its tracked directories and files.
chmod -R go-w "$bundle"

# Publishing a verified replacement in one operation also protects concurrent
# validators when the host's Python ABI changed. A failed build leaves the old
# directory untouched. A clean first installation only needs rename(2).
/usr/bin/python3 -I - "$bundle" "$target" <<'PY'
import ctypes
import os
import sys
source, target = sys.argv[1:]
if not os.path.exists(target):
    os.rename(source, target)
else:
    libc = ctypes.CDLL(None, use_errno=True)
    at_fdcwd, rename_exchange = -100, 2
    if libc.renameat2(at_fdcwd, os.fsencode(source), at_fdcwd, os.fsencode(target), rename_exchange):
        error = ctypes.get_errno()
        raise OSError(error, os.strerror(error), target)
PY
echo "Pinned Klipper validator prepared."
