#!/bin/sh
# Old public entrypoint for the private dotfiles repo. The dotfiles now install
# only as the devbox container, so this file hands off to the devbox installer:
#
#   https://github.com/jessieroman/devbox-bootstrap
#
# That installer asks for the private server. This file is public, so it must
# never hold an address.
set -eu

command -v curl >/dev/null 2>&1 || { echo "install.sh: curl is required" >&2; exit 1; }

# Download first, so a broken transfer never runs half a script.
t=$(mktemp)
trap 'rm -f "$t"' EXIT
curl -fsSL https://raw.githubusercontent.com/jessieroman/devbox-bootstrap/main/up.sh -o "$t"
sh "$t" "$@"
