# NFL earlier-week validation of a registered decision rule

The historical filename is retained for incoming links. In the December 6 replay, one registered decision-tree rule per market used only settlements from weeks before the week being predicted. Each model used the saved side probability, the native asks and the strike. Early-season or missing-input decisions used the registered shorter-payout fallback.

| Best observed pair at T−15 | Earlier-week correct / graded | 95% Wilson interval | Matched shorter-payout control | Direct / fallback | Policy-only / control-only correct |
| --- | ---: | ---: | ---: | ---: | ---: |
| Spread | 92/191 (48.17%) | 41.2–55.2% | 99/191 | 148/43 | 30/37 |
| Total | 102/191 (53.40%) | 46.3–60.3% | 101/191 | 148/43 | 38/37 |

This result tests the added decision rule on later weeks. The source policies and research design had prior 2026 exposure. Independent validation requires prospective decisions from a frozen policy with a verified by-cutoff issue time. These figures concern the observed-pair target only. The current scorecard gives the certified and observed populations separately.

Registration SHA-256 `5af45c5d53418f2219707141be64431883364f7dde7a87884dbb090608589fce`. Frozen source SHA-256 `43dc70145e511396c369cfe5d49d9ea151318e9fa2f337d94accf37264af46f2`.

[Validation scorecard](../../../tracks/nfl/current/research/v15-validation-20261206/README.md) · Fixture coverage (unavailable public artifact; original target: `../../../tracks/nfl/current/research/v15-validation-20261206/all-fixtures.csv`) · Picks and T−15 deadlines (unavailable public artifact; original target: `../../../tracks/nfl/current/research/v15-validation-20261206/upcoming.md`).
