#!/bin/bash
set -euo pipefail
package=/home/sagemaker-user/sports-edge-lab-work/nba/tools/v15/d4f8495844411e6682a944de2830013b619abf5f3bb6a1850ede198b07732bc6/nba_v15_owner_r1.pyz
printf '%s  %s\n' d4f8495844411e6682a944de2830013b619abf5f3bb6a1850ede198b07732bc6 "$package" | /usr/bin/sha256sum --check --strict -
exec /opt/conda/bin/python -I -B -u "$package" --cores auto --max-workers 42 --max-wall-minutes 1440 --max-compute-cost-usd 200 "$@"
