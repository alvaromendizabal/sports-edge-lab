# Shared NCAA owner release · December 8, 2026

The shared executable for Division I men and women completed all seven qualification cases in SageMaker at 9:25:19 a.m. Pacific. Each combined case returned both divisions. The two single-division checks returned one each, giving 12 division-level results. Both production-checkpoint replays completed all available work using the verified 8:54 a.m. inputs.

| Verification | Result |
| --- | --- |
| Executable SHA-256 | fdbc60df990815a500285621e520258f2e9108d2eae5aeeabdd1e56f077daced |
| Canonical qualification receipt SHA-256 | 2b01188b39c802081cfa85934db6bb9acae37ccd01368e8e059573b2eeafdb6c |
| Archive member verification | 248/248 members |
| Packaged tests | 23 passed |
| Launcher SHA-256 | e740f5d98584e27541cd278557e069710b1ed5d3b8422e55b11337659d4ea5c0 |
| Encrypted object and canonical receipt readback | Passed |
| Empty-directory verification | Passed |
| Launcher readiness and SHA-256 receipt guard | Passed |
| Shared execution environment and object-store release pointers | Verified together at 9:26:00 a.m. Pacific |
| Main run | Reserved for the owner to launch |

| Qualified case | Division returns |
| --- | ---: |
| Combined cold start | 2 |
| Combined warm start | 2 |
| Interrupted run | 2 |
| Combined resume | 2 |
| Men only | 1 |
| Women only | 1 |
| Combined production-checkpoint replay | 2 |

The final strict production-checkpoint replay completed 2,152/2,152 provider tasks for men and 858/858 for women. Both queues closed with zero failed or remaining tasks.

[Previously qualified release and its 8:54 a.m. production return](shared-owner-qualification.md) · [Latest pregame picks](quotes-0908/README.md) · [Season validation and source coverage](../README.md)
