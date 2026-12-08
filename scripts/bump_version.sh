#!/usr/bin/env bash
# bump_version.sh — adminSys's release script (pixi run bump-version <level> [--dry-run]).
#
# Reads the version from pixi.toml ([workspace].version) and writes the new one to every
# target, all or none: pixi.toml, pyproject.toml (the adminsys package), lib/common.sh
# (ADMINSYS_VERSION) and the README title.
# Ends on "old -> new", the line `cgitsync version bump` reads. Private (this .dev mount),
# so a public-only checkout cannot cut a release. See ../Versioning.md.
set -euo pipefail

usage() { echo "usage: bump-version {major|minor|patch} [--dry-run]" >&2; exit 2; }

level=""; dry=0
for a in "$@"; do
  case "$a" in
    major|minor|patch) [[ -z "$level" ]] || usage; level="$a" ;;
    --dry-run) dry=1 ;;
    *) usage ;;
  esac
done
[[ -n "$level" ]] || usage

root="${PIXI_PROJECT_ROOT:-$(git rev-parse --show-toplevel)}"
cd "$root"

# The targets: file, then an extended regex whose group 2 is the version.
TARGETS=(
  'pixi.toml|^(version = ")([0-9]+\.[0-9]+\.[0-9]+)(")'
  'pyproject.toml|^(version = ")([0-9]+\.[0-9]+\.[0-9]+)(")'
  'lib/common.sh|^(ADMINSYS_VERSION=")([0-9]+\.[0-9]+\.[0-9]+)(")'
  'README.md|^(# adminSys v)([0-9]+\.[0-9]+\.[0-9]+)()$'
)

old="$(sed -nE 's/^version = "([0-9]+\.[0-9]+\.[0-9]+)".*/\1/p' pixi.toml | head -1)"
[[ -n "$old" ]] || { echo "bump-version: no [workspace].version in pixi.toml" >&2; exit 1; }

IFS=. read -r ma mi pa <<<"$old"
case "$level" in
  major) new="$((ma + 1)).0.0" ;;
  minor) new="$ma.$((mi + 1)).0" ;;
  patch) new="$ma.$mi.$((pa + 1))" ;;
esac

# Check every target holds exactly the old version before writing any (all or none).
for t in "${TARGETS[@]}"; do
  f="${t%%|*}"; re="${t#*|}"
  found="$(sed -nE "s/${re}.*/\2/p" "$f" | head -1)"
  if [[ "$found" != "$old" ]]; then
    echo "bump-version: $f holds '${found:-nothing}', pixi.toml holds '$old': nothing written" >&2
    exit 1
  fi
done

if (( dry )); then
  echo "dry run, nothing written"
  echo "$old -> $new"
  exit 0
fi

for t in "${TARGETS[@]}"; do
  f="${t%%|*}"; re="${t#*|}"
  sed -i -E "0,/${re}/s//\1${new}\3/" "$f"
done
echo "$old -> $new"
