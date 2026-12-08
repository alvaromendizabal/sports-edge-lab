# FBS V172 production launch

Run the following command from the FBS SageMaker terminal. The launcher downloads into the existing home directory, verifies its SHA-256 and restores the matching executable if needed. The production run refreshes pregame prices, validates completed games, publishes and exits.

```bash
cd /home/sagemaker-user && aws s3 cp s3://sagemaker-sports-edge-lab-560403859723-us-west-2/tracks/ncaaf/derived/fbs_v172/executable/sha256/ed60e9739bbcac47c1d14200d6191a04d60bcb7da5aa312ec0d502454d30d4e4/FBS_V172_LAUNCH_afb53bb3127a.sh ./FBS_V172_LAUNCH_afb53bb3127a.sh --region us-west-2 --only-show-errors && echo "ed60e9739bbcac47c1d14200d6191a04d60bcb7da5aa312ec0d502454d30d4e4  FBS_V172_LAUNCH_afb53bb3127a.sh" | sha256sum --check --strict - && bash ./FBS_V172_LAUNCH_afb53bb3127a.sh
```

The production checkpoint is V171. V172 passed 28/28 qualification substages on the FBS Space, including an interrupted run, recovery from an empty cache and verification of the published files. The user starts the production owner.

[All qualification stages and package hashes](release-progress.md) · [Held-game validation and every missing comparison](README.md) · [Latest picks](../../forward/week.md)
