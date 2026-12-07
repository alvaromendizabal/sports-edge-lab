# FBS V162 guarded owner package

V162 passed a cold and resumed qualification in the owner Space on December 7. The SHA-256 digests matched the durable S3 copies. At qualification, V161 was the latest completed owner. The owner subsequently ran V162 at 1:06 p.m. Pacific. [V162 production results](../v162-production/README.md) · [V161 production receipt](https://github.com/alvaromendizabal/sports-edge-lab/blob/2b1587c25d467b77cab1151cf75c50bb33370183/docs/fbs/v15/execution-latest.md)

The cold qualification exercised a resumable stop (exit 75). The resumed run restored three groups and exited 0. A second owner process hit the existing lock and exited 73. Worker, wall-time and cost guard tests each rejected the invalid request with exit 2. The tests covered 5,646 saved incumbent reprices, the 844 weekly classifier fits, and all 207 current 2026 batch quote checks. Three of 76 feature-removal comparisons ran in this qualification. These tests left 73 more comparisons and 208 source batches covering 3,253 candidates for the subsequent owner run.

| Artifact | SHA-256 |
|---|---|
| Guarded launcher | `41fe993c3ad6768101fd6533025dbc89cbd0f621eea5ac6274f80651899ab56e` |
| Executable | `8cda8de9013ef1266a4510d98051192a5b95f740d8cf18e98a8fff70cad45256` |
| Owner delivery ZIP | `744fbd19cbcb5fa5785cdf34ae9517dda465a7bee38f0ac75c840045969553e5` |
| Qualification manifest | `14ecea4d82791d62e33bdfb817b89835edee6c32a785cfbb6b99147ac471e45c` |
| Qualification board | `04f32b9802f7d0c65d7329b55059ce618988ec9b1491fdff6ed50ad7157ca496` |
| Qualification receipt | `da604c28ec862da2aade93db69426aa8129a83de3f248954239034ef3ad83a48` |

The owner used this guarded V162 command for the December 7 production run.

```bash
cd /home/sagemaker-user && echo "41fe993c3ad6768101fd6533025dbc89cbd0f621eea5ac6274f80651899ab56e  FBS_V162_LAUNCH_8cda8de9013e.sh" | sha256sum --check --strict - && bash ./FBS_V162_LAUNCH_8cda8de9013e.sh
```

[Qualification checks and release hashes](qualification.json) · [Qualification issue for Army–Navy](../../forward/401862844/qualification-preview/README.md) · [Latest picks](../../forward/week.md)

An offline recovery test reproduced the same side-joined quote using only a restored journal and then using only a prior return. It verified the joined digest and made zero network requests. The synthetic prior side in that test earns zero scientific grades. A separate production-branch check verified the 2025 request plan and feature-removal task shapes.

[Restored quote witness check](restored-witness-check.json) · [Production branch checks](production-branch-check.json)
