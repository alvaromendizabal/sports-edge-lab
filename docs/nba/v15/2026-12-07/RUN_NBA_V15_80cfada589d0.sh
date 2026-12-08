#!/bin/bash
set -euo pipefail
package=/home/sagemaker-user/sports-edge-lab-work/nba/tools/v15/80cfada589d0cdd7720362ecfe81e67e9a42a8a698835c7074a5d9d07f087722/nba_v15_owner_r1.pyz
printf '%s  %s\n' 80cfada589d0cdd7720362ecfe81e67e9a42a8a698835c7074a5d9d07f087722 "$package" | /usr/bin/sha256sum --check --strict -
exec /opt/conda/bin/python -I -B -u "$package" --cores auto --max-workers 42 --max-wall-minutes 1440 --max-compute-cost-usd 200 "$@"
