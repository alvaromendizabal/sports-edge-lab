# FBS 2026 forecast cutoffs and validation

[Open the dashboard](https://sports-edge-lab-fbs.alv-mendizabal.chatgpt.site) · [All 949 fixtures and weekly results](../../weekly/README.md) · [Current issues and quote times](../../forward/week.md) · [Every fixture, contract and missing market](../../weekly/horizon-fixtures.csv) · [Top five by week and season](../../weekly/horizon-top-five.csv)

## Season-selected models

The table gives the highest observed accuracy among the registered choices evaluated at each forecast cutoff. The model and Kalshi chose sides on identical contracts. Each row has its own denominator. There are 901 completed games, 41 scheduled games with named teams and 7 postseason slots awaiting participants.

| Forecast cutoff | Market | Selected model or policy | Model | Accuracy | Kalshi | Missing finals | Extra correct for 70% |
| --- | --- | --- | ---: | ---: | ---: | ---: | ---: |
| T−5 days | Winner | interactions ExtraTrees from 2020 · 25% football blend | 513/677 | 75.78% | 510/677 | 224 | 0 |
| T−5 days | Spread | book, opponent graph and form ridge from 2020 · score means | 298/549 | 54.28% | 282/549 | 352 | 87 |
| T−5 days | Total | book and form ridge from 2020 · score means | 340/647 | 52.55% | 317/647 | 254 | 113 |
| T−1 day | Winner | book and form ridge from 2020 · 55% confidence gate | 571/749 | 76.23% | 561/749 | 152 | 0 |
| T−1 day | Spread | book and form ridge from 2020 · 75% football blend | 322/616 | 52.27% | 299/616 | 285 | 110 |
| T−1 day | Total | book and form ExtraTrees from 2020 · reverse local curve | 396/749 | 52.87% | 381/749 | 152 | 129 |
| T−1 hour | Winner | football ExtraTrees from 2020 · 55% confidence gate | 579/759 | 76.28% | 571/759 | 142 | 0 |
| T−1 hour | Spread | interactions ExtraTrees from 2020 · global settlement probability | 339/625 | 54.24% | 319/625 | 276 | 99 |
| T−1 hour | Total | book and form ridge from 2020 · 51.5% confidence gate | 411/759 | 54.15% | 392/759 | 142 | 121 |
| Just before T−15 | Winner | Forecast-only preseason stack | 683/878 | 77.79% | 680/878 | 23 | 0 |
| Just before T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 498/901 | 55.27% | 460/901 | 0 | 133 |
| Just before T−15 | Total | Team settlement residual · 84 days / 8 / 2 | 480/901 | 53.27% | 447/901 | 0 | 151 |
| Exact T−15 | Winner | Forecast-only preseason stack | 623/816 | 76.35% | 620/816 | 85 | 0 |
| Exact T−15 | Spread | book and form ExtraTrees from 2020 · 50% football blend | 369/658 | 56.08% | 331/658 | 243 | 92 |
| Exact T−15 | Total | Opponent pool with the 2016 ridge family excluded | 336/606 | 55.45% | 300/606 | 295 | 89 |

## What is established

Each ranking counts unique series of predictions on the matched fixtures. Retrospective selection uses 2026 outcomes to choose models for future issues. Held-game features and model training remain confined to information available before each cutoff. Independent prospective performance for newly selected choices requires new settled issues.

| Cutoff | Market | Registered | Distinct ballots | Ballots tied first | Runner-up lead | All-901 possible range | Strict first across 901 |
| --- | --- | ---: | ---: | ---: | ---: | ---: | --- |
| T−5 days | Winner | 189 | 156 | 1 | 2 | 56.94% to 81.80% | Unresolved |
| T−5 days | Spread | 189 | 151 | 1 | 2 | 33.07% to 72.14% | Unresolved |
| T−5 days | Total | 189 | 172 | 1 | 4 | 37.74% to 65.93% | Unresolved |
| T−1 day | Winner | 189 | 158 | 3 | 0 | 63.37% to 80.24% | Unresolved |
| T−1 day | Spread | 189 | 152 | 1 | 1 | 35.74% to 67.37% | Unresolved |
| T−1 day | Total | 189 | 161 | 1 | 3 | 43.95% to 60.82% | Unresolved |
| T−1 hour | Winner | 189 | 166 | 1 | 1 | 64.26% to 80.02% | Unresolved |
| T−1 hour | Spread | 189 | 161 | 1 | 9 | 37.62% to 68.26% | Unresolved |
| T−1 hour | Total | 189 | 170 | 1 | 7 | 45.62% to 61.38% | Unresolved |
| Just before T−15 | Winner | 10,230 | 3,577 | 5 | 0 | 75.80% to 78.36% | Unresolved |
| Just before T−15 | Spread | 11,979 | 6,322 | 1 | 4 | 55.27% to 55.27% | Yes, among distinct tested ballots |
| Just before T−15 | Total | 10,432 | 4,038 | 2 | 0 | 53.27% to 53.27% | Unresolved |
| Exact T−15 | Winner | 10,230 | 3,575 | 5 | 0 | 69.15% to 78.58% | Unresolved |
| Exact T−15 | Spread | 11,979 | 5,510 | 1 | 4 | 40.95% to 67.92% | Unresolved |
| Exact T−15 | Total | 10,432 | 3,426 | 1 | 5 | 37.29% to 70.03% | Unresolved |

The all-finals bounds allow each missing game to be correct or incorrect. A strict ranking across every final follows when a unique matched winner leads the next distinct ballot by more than the number missing. Ballots that issue the same decisions on the matched sample can diverge later. A market-wide exact T−15 proof certifies the contract selected at that instant.

## Data and model review

The historical subscription query requested Kalshi full-game moneyline, spread and total markets and alternate spreads and totals through The Odds API. Across three new cutoffs it retained 497,136 eligible source offers, including 3,201 at 1.00 gross. It checked 901 completed game identities, reused cached responses, made 3,683 new requests and consumed 69,520 subscription credits. The receipt covers 4,367 distinct archived responses. The source selected 6,130 eligible game-market pairs and recorded 1,979 missing early-cutoff contracts.

For a spread or total, the selector compares the lower gross payout across the two native sides, chooses its maximum, then resolves ties by opposing payout and ticker. It applies no payout floor or cap. Five days, one day and one hour use the latest eligible snapshot by their deadlines. The just-before view permits observations from T−20 through T−15. Exact T−15 requires verification of the native pair and the winning line at that instant.

Fourteen saved pre-2026 football pipelines were reopened with their as-of features. The 189 cutoff registrations included score means, global and local settlement probabilities, probability blends, confidence gates, earlier-settled team residuals and fixed or earlier-nominated ExtraTrees reversals. The T−15 panels also reopened the archived signed setting ballots and their historical ablations. The fixed, reversed book-and-form ExtraTrees rule won the one-day totals comparison at 396/749 against 381/749 for Kalshi. The separate reversal check on previously issued T−15 votes is recorded below. Each top-five entry below gives its features, rule, model ID and identical Kalshi denominator.

[189-setting preregistration](registration.json) · [Cross-sport rows 226 and 227 on saved FBS decisions](receiving-226-227/README.md) · [Earlier FBS receiver tests and registry](../2026-12-08-v180-registered-receivers/README.md) · [Matched proof CSV](../../weekly/horizon-proof.csv)

## Five distinct ballots by cutoff and market

### T−5 days

#### Winner

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | interactions ExtraTrees from 2020 · 25% football blend | 513/677 | 510/677 | As-of book, football and graph variables plus registered disagreement and pace interactions. | 25% local football probability and 75% normalized native asks. | `j148_886b71389d4e/blend25` |
| 2 | Team-settlement residual · 28 days / 8 / 1 | 511/677 | 510/677 | Both team identities, normalized native asks and earlier settled matched contracts at this horizon. | Shrink the two team-specific market probability errors and adjust the current normalized probability at the Monday cutoff. | `team/28/8/1` |
| 2 | book and form ExtraTrees from 2020 · 25% football blend | 511/677 | 510/677 | As-of book prices, earlier team form, rest, venue and time. | 25% local football probability and 75% normalized native asks. | `j148_a57b871ec2a9/blend25` |
| 2 | book and form ExtraTrees from 2020 · 51.5% confidence gate | 511/677 | 510/677 | As-of book prices, earlier team form, rest, venue and time. | Use the local football curve when the shorter-side probability is at most 51.5%; otherwise choose that shorter side. | `j148_a57b871ec2a9/gate515` |
| 2 | book and opponent graph ExtraTrees from 2020 · 51.5% confidence gate | 511/677 | 510/677 | As-of book features plus opponent-adjusted offense and defense. | Use the local football curve when the shorter-side probability is at most 51.5%; otherwise choose that shorter side. | `j148_20e57eb5c548/gate515` |

#### Spread

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | book, opponent graph and form ridge from 2020 · score means | 298/549 | 282/549 | As-of book prices, earlier opponent graph, recent team form, rest, venue and time. | Threshold the two fitted team score means on the signed contract. | `j148_d9eb3e276103/point` |
| 2 | Six football and market/form models · blend | 296/549 | 282/549 | Earlier fitted component score laws using 160 paired prior-period errors each. | Equal weights to the mean roster probability and normalized native asks. | `hybrid/blend` |
| 2 | book and form ExtraTrees from 2020 · 25% football blend | 296/549 | 282/549 | As-of book prices, earlier team form, rest, venue and time. | 25% local football probability and 75% normalized native asks. | `j148_a57b871ec2a9/blend25` |
| 4 | book and opponent graph ExtraTrees from 2020 · global settlement probability | 295/549 | 282/549 | As-of book features plus opponent-adjusted offense and defense. | Grade all earlier two-season paired score residuals against the current contract. | `j148_20e57eb5c548/global` |
| 5 | Six football and market/form models · mean | 294/549 | 282/549 | Earlier fitted component score laws using 160 paired prior-period errors each. | Mean of paired-settlement probabilities. | `hybrid/mean` |

#### Total

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | book and form ridge from 2020 · score means | 340/647 | 317/647 | As-of book prices, earlier team form, rest, venue and time. | Threshold the two fitted team score means on the signed contract. | `j148_99c2a395ee6c/point` |
| 2 | Fourteen saved football models · strict | 336/647 | 317/647 | Earlier fitted component score laws using 160 paired prior-period errors each. | Use a shared football side only with complete-roster unanimous agreement. Otherwise use the shorter-price side. | `all/strict` |
| 2 | Six football and market/form models · strict | 336/647 | 317/647 | Earlier fitted component score laws using 160 paired prior-period errors each. | Use a shared football side only with complete-roster unanimous agreement. Otherwise use the shorter-price side. | `hybrid/strict` |
| 4 | book and opponent graph ridge from 2020 · 25% football blend | 334/647 | 317/647 | As-of book features plus opponent-adjusted offense and defense. | 25% local football probability and 75% normalized native asks. | `j148_bc97fb324779/blend25` |
| 5 | interactions ExtraTrees from 2020 · reverse local curve | 333/647 | 317/647 | As-of book, football and graph variables plus registered disagreement and pace interactions. | Reverse the direct settlement-probability decision. Missing football inputs use the unchanged common market fallback. | `j148_886b71389d4e/inverse_local` |

### T−1 day

#### Winner

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | book and form ridge from 2020 · 55% confidence gate | 571/749 | 561/749 | As-of book prices, earlier team form, rest, venue and time. | Use the local football curve when the shorter-side probability is at most 55%; otherwise choose that shorter side. | `j148_99c2a395ee6c/gate550` |
| 1 | football ExtraTrees from 2020 · 55% confidence gate | 571/749 | 561/749 | Venue, week, earlier opponent-adjusted offense and defense, 90/365-day form and rest. | Use the local football curve when the shorter-side probability is at most 55%; otherwise choose that shorter side. | `j148_b3b59c676851/gate550` |
| 1 | interactions ridge from 2020 · 55% confidence gate | 571/749 | 561/749 | As-of book, football and graph variables plus registered disagreement and pace interactions. | Use the local football curve when the shorter-side probability is at most 55%; otherwise choose that shorter side. | `j148_14f9034d5b83/gate550` |
| 4 | book ExtraTrees from 2020 · 55% confidence gate | 570/749 | 561/749 | As-of consensus and DraftKings lines, dispersion, coverage, moves and age. | Use the local football curve when the shorter-side probability is at most 55%; otherwise choose that shorter side. | `j148_08b7130dc5bd/gate550` |
| 4 | book and form ridge from 2020 · 25% football blend | 570/749 | 561/749 | As-of book prices, earlier team form, rest, venue and time. | 25% local football probability and 75% normalized native asks. | `j148_99c2a395ee6c/blend25` |

#### Spread

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | book and form ridge from 2020 · 75% football blend | 322/616 | 299/616 | As-of book prices, earlier team form, rest, venue and time. | 75% local football probability and 25% normalized native asks. | `j148_99c2a395ee6c/blend75` |
| 2 | book and form ridge from 2020 · 55% confidence gate | 321/616 | 299/616 | As-of book prices, earlier team form, rest, venue and time. | Use the local football curve when the shorter-side probability is at most 55%; otherwise choose that shorter side. | `j148_99c2a395ee6c/gate550` |
| 3 | Six football and market/form models · gate | 319/616 | 299/616 | Earlier fitted component score laws using 160 paired prior-period errors each. | Use the mean roster probability within 52.5% market confidence; otherwise use the shorter-payout side. | `hybrid/gate` |
| 3 | Six football and market/form models · median | 319/616 | 299/616 | Earlier fitted component score laws using 160 paired prior-period errors each. | Median of paired-settlement probabilities. | `hybrid/median` |
| 3 | book and form ridge from 2020 · 50% football blend | 319/616 | 299/616 | As-of book prices, earlier team form, rest, venue and time. | Equal-weight local football and normalized native probabilities. | `j148_99c2a395ee6c/blend50` |

#### Total

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | book and form ExtraTrees from 2020 · reverse local curve | 396/749 | 381/749 | As-of book prices, earlier team form, rest, venue and time. | Reverse the direct settlement-probability decision. Missing football inputs use the unchanged common market fallback. | `j148_a57b871ec2a9/inverse_local` |
| 2 | interactions ExtraTrees from 2020 · reverse local curve | 393/749 | 381/749 | As-of book, football and graph variables plus registered disagreement and pace interactions. | Reverse the direct settlement-probability decision. Missing football inputs use the unchanged common market fallback. | `j148_886b71389d4e/inverse_local` |
| 3 | book, opponent graph and form ExtraTrees from 2020 · reverse local curve | 391/749 | 381/749 | As-of book prices, earlier opponent graph, recent team form, rest, venue and time. | Reverse the direct settlement-probability decision. Missing football inputs use the unchanged common market fallback. | `j148_21be93b59987/inverse_local` |
| 4 | book and opponent graph ExtraTrees from 2020 · reverse point mean | 390/749 | 381/749 | As-of book features plus opponent-adjusted offense and defense. | Reverse the point-directed side only on directly supported football inputs. | `j148_20e57eb5c548/inverse_point` |
| 5 | Team-settlement residual · 28 days / 8 / 0.5 | 389/749 | 381/749 | Both team identities, normalized native asks and earlier settled matched contracts at this horizon. | Shrink the two team-specific market probability errors and adjust the current normalized probability at the Monday cutoff. | `team/28/8/0.5` |

### T−1 hour

#### Winner

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | football ExtraTrees from 2020 · 55% confidence gate | 579/759 | 571/759 | Venue, week, earlier opponent-adjusted offense and defense, 90/365-day form and rest. | Use the local football curve when the shorter-side probability is at most 55%; otherwise choose that shorter side. | `j148_b3b59c676851/gate550` |
| 2 | Team-settlement residual · 84 days / 8 / 1 | 578/759 | 571/759 | Both team identities, normalized native asks and earlier settled matched contracts at this horizon. | Shrink the two team-specific market probability errors and adjust the current normalized probability at the Monday cutoff. | `team/84/8/1` |
| 3 | Team-settlement residual · 28 days / 8 / 1 | 577/759 | 571/759 | Both team identities, normalized native asks and earlier settled matched contracts at this horizon. | Shrink the two team-specific market probability errors and adjust the current normalized probability at the Monday cutoff. | `team/28/8/1` |
| 3 | football ExtraTrees from 2020 · 25% football blend | 577/759 | 571/759 | Venue, week, earlier opponent-adjusted offense and defense, 90/365-day form and rest. | 25% local football probability and 75% normalized native asks. | `j148_b3b59c676851/blend25` |
| 3 | football ExtraTrees from 2020 · 52.5% confidence gate | 577/759 | 571/759 | Venue, week, earlier opponent-adjusted offense and defense, 90/365-day form and rest. | Use the local football curve when the shorter-side probability is at most 52.5%; otherwise choose that shorter side. | `j148_b3b59c676851/gate525` |

#### Spread

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | interactions ExtraTrees from 2020 · global settlement probability | 339/625 | 319/625 | As-of book, football and graph variables plus registered disagreement and pace interactions. | Grade all earlier two-season paired score residuals against the current contract. | `j148_886b71389d4e/global` |
| 2 | book and form ExtraTrees from 2020 · 50% football blend | 330/625 | 319/625 | As-of book prices, earlier team form, rest, venue and time. | Equal-weight local football and normalized native probabilities. | `j148_a57b871ec2a9/blend50` |
| 3 | Fourteen saved football models · vote | 329/625 | 319/625 | Earlier fitted component score laws using 160 paired prior-period errors each. | Unweighted majority of individual curve sides. | `all/vote` |
| 4 | Six football and market/form models · vote | 328/625 | 319/625 | Earlier fitted component score laws using 160 paired prior-period errors each. | Unweighted majority of individual curve sides. | `hybrid/vote` |
| 4 | book and form ExtraTrees from 2020 · 25% football blend | 328/625 | 319/625 | As-of book prices, earlier team form, rest, venue and time. | 25% local football probability and 75% normalized native asks. | `j148_a57b871ec2a9/blend25` |

#### Total

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | book and form ridge from 2020 · 51.5% confidence gate | 411/759 | 392/759 | As-of book prices, earlier team form, rest, venue and time. | Use the local football curve when the shorter-side probability is at most 51.5%; otherwise choose that shorter side. | `j148_99c2a395ee6c/gate515` |
| 2 | interactions ridge from 2016 · score means | 404/759 | 392/759 | As-of book, football and graph variables plus registered disagreement and pace interactions. | Threshold the two fitted team score means on the signed contract. | `j148_ac0a39dfd551/point` |
| 2 | interactions ridge from 2020 · global settlement probability | 404/759 | 392/759 | As-of book, football and graph variables plus registered disagreement and pace interactions. | Grade all earlier two-season paired score residuals against the current contract. | `j148_14f9034d5b83/global` |
| 4 | Team-settlement residual · 28 days / 24 / 1 | 403/759 | 392/759 | Both team identities, normalized native asks and earlier settled matched contracts at this horizon. | Shrink the two team-specific market probability errors and adjust the current normalized probability at the Monday cutoff. | `team/28/24/1` |
| 5 | book, opponent graph and form ridge from 2020 · 51.5% confidence gate | 402/759 | 392/759 | As-of book prices, earlier opponent graph, recent team form, rest, venue and time. | Use the local football curve when the shorter-side probability is at most 51.5%; otherwise choose that shorter side. | `j148_d9eb3e276103/gate515` |

### Just before T−15

#### Winner

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | Forecast-only preseason stack | 683/878 | 680/878 | Football direction and the midpoint of the two pregame Kalshi asks. | Apply the frozen coefficients to the new contract. The registered price fallback applies to early quotes and underrounds. | `arch/b046e20696497a7a0929` |
| 1 | football ExtraTrees from 2020 · 52.5% confidence gate | 683/878 | 680/878 | Venue, week, earlier opponent-adjusted offense and defense, 90/365-day form and rest. | Use the local football curve when the shorter-side probability is at most 52.5%; otherwise choose that shorter side. | `j148_b3b59c676851/gate525` |
| 1 | conf_0525_curve__v153_qual_mask_joint148_football_ridge_since_2020_mask_form | 683/878 | 680/878 | Registered football ridge ablation of the team-form group, with the signed Joint148 margin and native price pair. | Use the archived football component in the 52.5% market-confidence band and the registered curve fallback outside it. | `arch/203a3104960260dd8840` |
| 1 | joint_margin_b3b59c676851 | 683/878 | 680/878 | Dated historical inputs and signed native decisions in the V171/archive_confirm registration. | Use the registered direct vote or source-specified fallback on the selected contract. | `arch/84c9d2cf5f745bdefb27` |
| 1 | v153_qual_ridge_margin_2020_controls_graph_common_opponents | 683/878 | 680/878 | Football ridge-margin model with control variables, the pregame opponent graph and common-opponent information. | Use the archived football side when its earlier score curve agrees. Otherwise use Kalshi’s shorter-payout side. | `arch/5e2ac730845e8578ff4e` |

#### Spread

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | book and form ExtraTrees from 2020 · 50% football blend | 498/901 | 460/901 | As-of book prices, earlier team form, rest, venue and time. | Equal-weight local football and normalized native probabilities. | `j148_a57b871ec2a9/blend50` |
| 2 | book and form ExtraTrees from 2020 · earlier-week direct/reverse election | 494/901 | 460/901 | As-of book prices, earlier team form, rest, venue and time. | Compare direct and reverse local decisions on earlier settled games maturing before the Monday preceding the cutoff. At least 16 earlier grades are required to replace direct. | `j148_a57b871ec2a9/weekly_inv` |
| 2 | interactions ExtraTrees from 2020 · global settlement probability | 494/901 | 460/901 | As-of book, football and graph variables plus registered disagreement and pace interactions. | Grade all earlier two-season paired score residuals against the current contract. | `j148_886b71389d4e/global` |
| 4 | book and form ExtraTrees from 2020 · 55% confidence gate | 492/901 | 460/901 | As-of book prices, earlier team form, rest, venue and time. | Use the local football curve when the shorter-side probability is at most 55%; otherwise choose that shorter side. | `j148_a57b871ec2a9/gate550` |
| 4 | book and form ExtraTrees from 2020 · 75% football blend | 492/901 | 460/901 | As-of book prices, earlier team form, rest, venue and time. | 75% local football probability and 25% normalized native asks. | `j148_a57b871ec2a9/blend75` |

#### Total

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | Team settlement residual · 84 days / 8 / 2 | 480/901 | 447/901 | For each team, subtract its earlier normalized market probability from the settled binary result. | Combine both teams’ shrunken residuals with the normalized pregame probability. The registered shorter-payout fallback covers ties and unavailable evidence. | `arch/55ac7de67bb931ae9ca1` |
| 1 | book, opponent graph and form ExtraTrees from 2020 · global settlement probability | 480/901 | 447/901 | As-of book prices, earlier opponent graph, recent team form, rest, venue and time. | Grade all earlier two-season paired score residuals against the current contract. | `j148_21be93b59987/global` |
| 3 | Opponent pool with the 2016 ridge family excluded | 479/901 | 447/901 | Retained family directions and prior settled disagreement rates with the anchor. Family named last is the ablation. | Exclude ridge_2016; pool shrunken past disagreement votes of the retained opponent families. | `arch/a130e3c28d512ca5dcd7` |
| 3 | team residual 28d/24/1 | 479/901 | 447/901 | For each team, subtract its earlier normalized market probability from the settled binary result. | Combine both teams’ shrunken residuals with the normalized pregame probability. The registered shorter-payout fallback covers ties and unavailable evidence. | `arch/fb6bb7bf98a5dc35a914` |
| 5 | team residual 28d/8/0.5 | 478/901 | 447/901 | For each team, subtract its earlier normalized market probability from the settled binary result. | Combine both teams’ shrunken residuals with the normalized pregame probability. The registered shorter-payout fallback covers ties and unavailable evidence. | `arch/c86f9bfbe0e695466ba0` |

### Exact T−15

#### Winner

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | Forecast-only preseason stack | 623/816 | 620/816 | Football direction and the midpoint of the two pregame Kalshi asks. | Apply the frozen coefficients to the new contract. The registered price fallback applies to early quotes and underrounds. | `arch/b046e20696497a7a0929` |
| 1 | football ExtraTrees from 2020 · 52.5% confidence gate | 623/816 | 620/816 | Venue, week, earlier opponent-adjusted offense and defense, 90/365-day form and rest. | Use the local football curve when the shorter-side probability is at most 52.5%; otherwise choose that shorter side. | `j148_b3b59c676851/gate525` |
| 1 | conf_0525_curve__v153_qual_mask_joint148_football_ridge_since_2020_mask_form | 623/816 | 620/816 | Registered football ridge ablation of the team-form group, with the signed Joint148 margin and native price pair. | Use the archived football component in the 52.5% market-confidence band and the registered curve fallback outside it. | `arch/203a3104960260dd8840` |
| 1 | joint_margin_b3b59c676851 | 623/816 | 620/816 | Dated historical inputs and signed native decisions in the V171/archive_confirm registration. | Use the registered direct vote or source-specified fallback on the selected contract. | `arch/84c9d2cf5f745bdefb27` |
| 1 | v153_qual_ridge_margin_2020_controls_graph_common_opponents | 623/816 | 620/816 | Football ridge-margin model with control variables, the pregame opponent graph and common-opponent information. | Use the archived football side when its earlier score curve agrees. Otherwise use Kalshi’s shorter-payout side. | `arch/5e2ac730845e8578ff4e` |

#### Spread

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | book and form ExtraTrees from 2020 · 50% football blend | 369/658 | 331/658 | As-of book prices, earlier team form, rest, venue and time. | Equal-weight local football and normalized native probabilities. | `j148_a57b871ec2a9/blend50` |
| 2 | book and form ExtraTrees from 2020 · 75% football blend | 365/658 | 331/658 | As-of book prices, earlier team form, rest, venue and time. | 75% local football probability and 25% normalized native asks. | `j148_a57b871ec2a9/blend75` |
| 2 | book and form ExtraTrees from 2020 · earlier-week direct/reverse election | 365/658 | 331/658 | As-of book prices, earlier team form, rest, venue and time. | Compare direct and reverse local decisions on earlier settled games maturing before the Monday preceding the cutoff. At least 16 earlier grades are required to replace direct. | `j148_a57b871ec2a9/weekly_inv` |
| 4 | book and form ExtraTrees from 2020 · 55% confidence gate | 364/658 | 331/658 | As-of book prices, earlier team form, rest, venue and time. | Use the local football curve when the shorter-side probability is at most 55%; otherwise choose that shorter side. | `j148_a57b871ec2a9/gate550` |
| 4 | book, opponent graph and form ExtraTrees from 2020 · earlier-week direct/reverse election | 364/658 | 331/658 | As-of book prices, earlier opponent graph, recent team form, rest, venue and time. | Compare direct and reverse local decisions on earlier settled games maturing before the Monday preceding the cutoff. At least 16 earlier grades are required to replace direct. | `j148_21be93b59987/weekly_inv` |

#### Total

| Rank | Model | Correct / graded | Kalshi | Features | Decision rule | Model ID |
| ---: | --- | ---: | ---: | --- | --- | --- |
| 1 | Opponent pool with the 2016 ridge family excluded | 336/606 | 300/606 | Retained family directions and prior settled disagreement rates with the anchor. Family named last is the ablation. | Exclude ridge_2016; pool shrunken past disagreement votes of the retained opponent families. | `arch/a130e3c28d512ca5dcd7` |
| 2 | earlier_week/pooled_opponents/ridge_2020 | 331/606 | 300/606 | Retained family directions and prior settled disagreement rates with the anchor. Family named last is the ablation. | Exclude ridge_2020; pool shrunken past disagreement votes of the retained opponent families. | `arch/e97ae40873f15c036d81` |
| 3 | earlier_week/pooled_opponents/ridge_2016 | 330/606 | 300/606 | Retained family directions and prior settled disagreement rates with the anchor. Family named last is the ablation. | Exclude ridge_2016; pool shrunken past disagreement votes of the retained opponent families. | `arch/4f570c6ed03a685b1115` |
| 4 | earlier_season/pooled_opponents/team_score_transfer | 328/606 | 300/606 | Retained family directions and prior settled disagreement rates with the anchor. Family named last is the ablation. | Exclude team_score_transfer; pool shrunken past disagreement votes of the retained opponent families. | `arch/f43c79581d64c15d8ede` |
| 4 | earlier_week/best_opponent/ridge_2016 | 328/606 | 300/606 | Archived football inputs and a regularized score, margin or side forecast. This registration includes opponent adjustment. | Select among eligible earlier football results at the registered decision clock. | `arch/520295f34a9749a63b95` |

