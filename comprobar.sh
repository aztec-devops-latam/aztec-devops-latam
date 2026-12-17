#!/bin/bash
set -euo pipefail
cd "$(dirname "$0")/fundamentos/01-shebang"
work=$(mktemp -d)
trap 'rm -rf "$work"' EXIT
for f in */myscript.sh echo.sh tiempo.sh mac.sh portable.sh; do
  test -x "$f"
  bash -n "$f"
done
test "$(head -n 1 sin-shebang/myscript.sh)" = 'if [[ 5 -lt 6 ]]; then'
{ printf '%s\n' '#!/bin/bash'; cat sin-shebang/myscript.sh; } | cmp - con-shebang/myscript.sh
for f in */myscript.sh; do
  test "$(bash -c "./$f")" = "I'm running!!"
done
test "$(bash -c './echo.sh')" = hello
sed '1s|/bin/bash|/usr/bin/env bash|' tiempo.sh | cmp - portable.sh
sed '1s|/bin/bash|/opt/homebrew/bin/bash|' tiempo.sh | cmp - mac.sh
if command -v strace >/dev/null && [ "$(uname -s)" = Linux ]; then
  cp sin-shebang/myscript.sh "$work/"
  (
    cd "$work"
    strace -e execve -o antes bash -c ./myscript.sh
    grep -E 'execve\("\./myscript.sh".* = -1 ENOEXEC' antes
    sed -i '1i#!/bin/bash' myscript.sh
    strace -e execve -o despues bash -c ./myscript.sh
    grep -E 'execve\("\./myscript.sh".* = 0$' despues
  )
  cmp "$work/myscript.sh" con-shebang/myscript.sh
fi
printf 'OK · Bash %s · %s\n' "$BASH_VERSION" "$(uname -s)"
