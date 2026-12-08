#!/usr/bin/env bash
set -euo pipefail
umask 077
release_url='https://raw.githubusercontent.com/alvaromendizabal/sports-edge-lab/0c68c584685e31b1b62c7b28bc6510c51625cd4c/tracks/nfl/current/research/v15-owner-repair-20261208/NFL_V15_Standalone_Owner.pyz'
expected='3c74ec19236324eb88ba0be14181b93ddf091f3c6d52125bb85605df224684d6'
install_dir="${NFL_V15_INSTALL_DIR:-${HOME}/.local/share/sports-edge-lab/nfl}"
mkdir -p "$install_dir"
app="$install_dir/$expected.pyz"
tmp=$(mktemp "$install_dir/nfl-owner.XXXXXXXX")
trap 'rm -f "$tmp"' EXIT
verify() {
  python3 - "$1" "$expected" <<'PY'
import hashlib, pathlib, sys
p=pathlib.Path(sys.argv[1])
if not p.is_file() or hashlib.sha256(p.read_bytes()).hexdigest()!=sys.argv[2]:
    raise SystemExit(1)
PY
}
if ! verify "$app"; then
  curl --fail --silent --show-error --location --retry 2 --output "$tmp" "$release_url"
  verify "$tmp"
  mv "$tmp" "$app"
fi
python3 -u "$app" --run-owner --cores auto --max-workers 42 --max-compute-cost-usd 200 --max-wall-minutes 1380 "$@"
