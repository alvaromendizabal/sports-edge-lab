#!/bin/bash
set -euo pipefail
package=/home/sagemaker-user/sports-edge-lab-work/nba/tools/v15/d991129eabe0773913664da1fc5ed749c3ff8344fdbbe74a5d490f94d81ef032/nba_v15_owner_r1.pyz
printf '%s  %s\n' d991129eabe0773913664da1fc5ed749c3ff8344fdbbe74a5d490f94d81ef032 "$package" | /usr/bin/sha256sum --check --strict -
exec /opt/conda/bin/python -I -B -u "$package" --cores auto --max-workers 42 --max-wall-minutes 1440 --max-compute-cost-usd 200 "$@"
