#!/usr/bin/env bash
set -euo pipefail
cd /home/sagemaker-user
printf '%s  %s\n' 'a2acda9cbf79421ad864ca603a7e3a5e4295f26097ef76f281ba84fe1e1884e3' 'nfl_v15_7178b26c80e7.py' | sha256sum --check --status
exec python3 -u nfl_v15_7178b26c80e7.py --run-owner
