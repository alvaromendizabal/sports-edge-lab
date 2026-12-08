#!/usr/bin/env bash
set -euo pipefail
cd /home/sagemaker-user
printf '%s  %s\n' 'e9a464ee8e824e3175ef953286b92b10d80d512def19c25204e147cdd9422069' 'nfl_v15_5d1e412a546e.py' | sha256sum --check --status
exec python3 -u nfl_v15_5d1e412a546e.py --run-owner
