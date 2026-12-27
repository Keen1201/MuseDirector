#!/bin/sh
# Install the tagged Codex skill without touching existing installations.
set -eu
base="${CODEX_HOME:-$HOME/.codex}/skills"
dest="$base/muse-director"
mkdir -p "$base"
if [ -e "$dest" ] || [ -L "$dest" ]; then
  echo "Existing installation preserved: $dest" >&2
  exit 1
fi
tmp=$(mktemp -d "$base/.muse.XXXXXXXX")
trap 'rm -rf "$tmp"' EXIT
curl -fsSL https://codeload.github.com/Keen1201/MuseDirector/tar.gz/refs/tags/v1.0.0 -o "$tmp/release.tgz"
tar -xzf "$tmp/release.tgz" -C "$tmp" MuseDirector-1.0.0/skills/muse-director
src="$tmp/MuseDirector-1.0.0/skills/muse-director"
test -s "$src/SKILL.md"
mv "$src" "$dest"
echo "Installed at $dest. Reopen Codex to use it."
