#!/usr/bin/env bash
# tests/install.sh — install.sh in a throwaway home: install, update, an update
# that fails, uninstall.  Usage: bash tests/install.sh
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1
H="$(mktemp -d)"; trap 'rm -rf "$H"' EXIT
fails=0
check() { if "${@:2}"; then echo "ok   $1"; else echo "BUG  $1"; fails=$((fails+1)); fi; }
APP="$(sed -n 's/^APP=//p' install.sh)"; PKG="$(sed -n 's/^PKG=//p' install.sh)"; LIB="$H/.local/lib/$APP"
run() { env -i HOME="$H" PATH="${P:-/usr/bin:/bin}" KIWI_GUI=1 bash install.sh "$@" > "$H/log" 2>&1; }

check "installs" run install
check "the command starts" bash -c 'env -i HOME="$1" PATH=/usr/bin:/bin "$1/.local/bin/$2" --help > /dev/null' _ "$H" "$APP"
echo old > "$LIB/OLD"
mkdir "$H/stub"; printf '#!/bin/sh\n/usr/bin/cp "$@"; exit 1\n' > "$H/stub/cp"; chmod +x "$H/stub/cp"
P="$H/stub:/usr/bin:/bin"; run update; rc=$?; P=""
check "an update that cannot copy fails" test "$rc" -ne 0
check "and the installed version is whole" test -f "$LIB/OLD" -a -f "$LIB/$PKG/__init__.py"
check "the next update works" run update
check "and leaves nothing behind" test ! -e "$LIB/OLD" -a -z "$(find "$H/.local" -name '*.new' -o -name '*.old')"
check "uninstalls" run uninstall
check "and the program is gone" test ! -e "$LIB" -a ! -e "$H/.local/bin/$APP"
echo
(( fails )) && { echo "$fails failed"; exit 1; }
echo "all passed"
