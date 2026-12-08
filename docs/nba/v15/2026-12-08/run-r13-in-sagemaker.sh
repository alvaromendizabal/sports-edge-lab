#!/bin/bash
set -euo pipefail
owner='a38f590883601fa342299677f4db37317b18bd174a9934c43d71e8aa610271ae'
app="$HOME/sports-edge-lab-work/nba/tools/v15/$owner/nba_v15_owner_r1.pyz"
printf '%s  %s\n' "$owner" "$app" | sha256sum --check --strict -
exec /opt/conda/bin/python -I -u "$app" --cores auto --max-workers 42 --max-compute-cost-usd 200 "$@"
