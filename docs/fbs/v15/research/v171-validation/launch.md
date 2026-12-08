# FBS V171 guarded production launch

V171 passed all 26 substages on the FBS Space. The qualification saved a checkpoint, restored it into an empty cache, recovered the executable from S3 and finished with zero failed, blocked or deferred tasks. The user starts the production owner.

Run this in the FBS SageMaker terminal.

```bash
cd /home/sagemaker-user && aws s3 cp s3://sagemaker-sports-edge-lab-560403859723-us-west-2/tracks/ncaaf/derived/fbs_v171/executable/sha256/8b10774c2c513dbbdf8d78be8fb2e07f4a9ec976832b7bc47f6458e4296d4a80/FBS_V171_LAUNCH_f8881c1be170.sh ./FBS_V171_LAUNCH_f8881c1be170.sh --region us-west-2 --only-show-errors && echo "8b10774c2c513dbbdf8d78be8fb2e07f4a9ec976832b7bc47f6458e4296d4a80  FBS_V171_LAUNCH_f8881c1be170.sh" | sha256sum --check --strict - && bash ./FBS_V171_LAUNCH_f8881c1be170.sh
```

| Artifact | SHA-256 |
|---|---|
| Guard | `8b10774c2c513dbbdf8d78be8fb2e07f4a9ec976832b7bc47f6458e4296d4a80` |
| Executable | `f8881c1be1705cc30670563b17675f64ec25f4df7b4edb65a87c3f87155cabe4` |
| Qualified ZIP | `b4ce495034fa3fa0531403e608e03e2438ae017e02e4636b24a4d735f561070f` |
| Qualification receipt | `b7fc794bbd4063622fd6d484002166b79dd682111b340622039687864598b4d3` |

The guard checks the FBS Python runtime and recovers missing or damaged release members from their hash-addressed S3 copies. The qualification verified 206 private return members and 174 public files. The latest verified production ancestor was V170 with manifest `c85841f658545c9165292b3376e7ade6b445a94e9bdbfd3772b2066b9e7a6e6c`.

[Download the qualified ZIP in AWS](https://s3.console.aws.amazon.com/s3/object/sagemaker-sports-edge-lab-560403859723-us-west-2?region=us-west-2&prefix=tracks/ncaaf/derived/fbs_v171/qualification/f8881c1be1705cc30670563b17675f64ec25f4df7b4edb65a87c3f87155cabe4/verification/sha256/b4ce495034fa3fa0531403e608e03e2438ae017e02e4636b24a4d735f561070f/FBS_V171_Qualified_Owner_f8881c1be170.zip) · [Original qualification receipt](https://s3.console.aws.amazon.com/s3/object/sagemaker-sports-edge-lab-560403859723-us-west-2?region=us-west-2&prefix=tracks/ncaaf/derived/fbs_v171/qualification/f8881c1be1705cc30670563b17675f64ec25f4df7b4edb65a87c3f87155cabe4/verification/sha256/b7fc794bbd4063622fd6d484002166b79dd682111b340622039687864598b4d3/QUALIFICATION.json) · [Results and coverage](README.md) · [Weekly picks](../../forward/week.md)
