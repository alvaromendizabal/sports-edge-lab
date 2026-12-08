# Launch the qualified FBS V170 owner

Run the following command in your FBS SageMaker terminal. It downloads the pinned launcher from your project’s S3 bucket and verifies its SHA-256 before execution. The launcher checks the runtime and executable digests and restores missing or damaged packages from their immutable S3 locations.

```bash
cd /home/sagemaker-user && aws s3 cp s3://sagemaker-sports-edge-lab-560403859723-us-west-2/tracks/ncaaf/derived/fbs_v170/executable/sha256/8670530ec64bbee593299939dfcf1d5370320caa1a718fe4089d1b34175aea42/FBS_V170_LAUNCH_f277e2cec0e6.sh ./FBS_V170_LAUNCH_f277e2cec0e6.sh --region us-west-2 --only-show-errors && echo "8670530ec64bbee593299939dfcf1d5370320caa1a718fe4089d1b34175aea42  FBS_V170_LAUNCH_f277e2cec0e6.sh" | sha256sum --check --strict - && bash ./FBS_V170_LAUNCH_f277e2cec0e6.sh
```

The verified V169 production return is the source. Qualification deliberately interrupted a cold run and restarted with both caches empty. All 25 substages completed. Independent readback checked the installed launcher and executable against both the S3 objects and the handoff ZIP, along with the full qualified board and return manifest. The duplicate-owner lock and the worker, elapsed-time and cost guards passed. Normal Git publication was tested against a separate Git origin, including a repeated publication. The owner's main execution remains available to launch.

Package SHA-256 is `f18f3203649f6b773b9edd4d74603b29f61f547159ef94648d5045fc0559a73d`. The verified ZIP has 7,294,881 bytes. The public qualification receipt includes the exact S3 storage keys for the ZIP, verified board and return manifest.

[Qualification, stage counts and immutable source receipts](qualification.json) · [2026 scorecards, coverage and research](README.md) · [Latest weekly picks and quote times](../../forward/week.md)
