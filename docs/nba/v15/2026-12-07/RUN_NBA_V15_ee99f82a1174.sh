#!/bin/bash
set -euo pipefail
package=/home/sagemaker-user/sports-edge-lab-work/nba/tools/v15/ee99f82a1174795005a313e6a1696e08cc3665d83a513f17110863c78e3154b3/nba_v15_owner_r1.pyz
printf '%s  %s\n' ee99f82a1174795005a313e6a1696e08cc3665d83a513f17110863c78e3154b3 "$package" | /usr/bin/sha256sum --check --strict -
exec /opt/conda/bin/python -I -B -u "$package" --cores auto --max-workers 42 --max-wall-minutes 1440 --max-compute-cost-usd 200 "$@"
