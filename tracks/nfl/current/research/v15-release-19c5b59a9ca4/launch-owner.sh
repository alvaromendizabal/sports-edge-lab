#!/usr/bin/env bash
set -euo pipefail

if (( $# != 0 )); then
    printf 'Usage: bash %s\n' "${0##*/}" >&2
    exit 64
fi

owner_home=/home/sagemaker-user
filename=NFL_V15_T15_THREE_MARKET_19c5b59a9ca4.pyz
expected=19c5b59a9ca4daeae0f52ba11c15869b7b918181afa967e832255f59859ca168
script_dir="$(CDPATH= cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd -P)"
package_dir="$owner_home"
if [[ -e "$script_dir/$filename" || -L "$script_dir/$filename" ]]; then
    package_dir="$script_dir"
fi

(
    cd -- "$package_dir"
    printf '%s  %s\n' "$expected" "$filename" | sha256sum --check --strict -
)
cd -- "$owner_home"
exec python3 -u "$package_dir/$filename" \
    --cores auto --max-workers 42 --max-compute-cost-usd 200 --max-wall-minutes 1380
