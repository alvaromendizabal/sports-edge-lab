# FBS prior-season portfolio validation

Choosing the three-family policy on 2025 alone called **616 of 816 exact winners, 318 of 658 certified spreads and 310 of 606 certified totals** in 2026. Kalshi called 620, 331 and 300 on those contracts. A policy selected again each week from earlier settlements called 618, 339 and 294. Updating the policy produced 21 more correct spreads and 16 fewer correct totals than retaining the full-season choice.

| 2026 contract | Full 2025 three-family election | Weekly three-family election | Earlier choice between those two | Full 2025 five-curve election | Kalshi |
|---|---:|---:|---:|---:|---:|
| Exact winner, including opposing team contract | 616/816 | 618/816 | 617/816 | 620/816 | 620/816 |
| Certified exact spread | 318/658 | 339/658 | 332/658 | 333/658 | 331/658 |
| Certified exact total | 310/606 | 294/606 | 299/606 | 306/606 | 300/606 |
| Latest eligible winner | 673/874 | 675/874 | 674/874 | 677/874 | 677/874 |
| Latest eligible spread | 442/899 | 447/899 | 440/899 | 462/899 | 460/899 |
| Latest eligible total | 431/900 | 447/900 | 436/900 | 446/900 | 446/900 |
| The Odds API observed winner | 576/765 | 579/765 | 577/765 | 579/765 | 578/765 |
| The Odds API observed spread | 314/630 | 318/630 | 312/630 | 314/630 | 330/630 |
| The Odds API observed total | 383/765 | 397/765 | 394/765 | 383/765 | 383/765 |

Each historical election used the original football votes, per-ticker dated settlement and stable registered setting order. There were 1,566 original winner settings and 1,602 settings for each line market. A second portfolio contains five archived alternate-curve and market rules. The 40 prior elections distinguish full-season, regular-season, postseason and equal-phase selections across the five available 2025 native populations. Five-curve phase scorecards previously reported by V174 are repeated comparison controls. This study adds the full-prior five-curve election, the phase selections on the original full family roster, the fixed-versus-weekly comparison and a chronological rule that chooses between the two. The earlier full-season three-family election and market-warmup weekly election also provide comparisons to the prior FBS registrations.

The 2025 regular-season choice was separately graded on the later 2025 postseason. Every admitted regular-season contract had settled before the first held postseason cutoff. It called **27/44 exact winners** against 27 for Kalshi, **20/32 certified spreads** against 17, and **18/35 certified totals** against 17. On observed native lines, it called 24/43 spreads and 23/43 totals, against 19 in each. These are historical out-of-time controls. The 2025 outcomes predate this research. Newly and independently issued forecasts with a completed grade remain at zero.

The three-family certified total election gained 116 head-to-head results and lost 106 against Kalshi. Its 310/606 accuracy has a Wilson 95% interval of 47.18%–55.12%. For certified spreads, weekly and full-season elections disagreed on 279 games, with the weekly rule correct on 150 and the fixed rule on 129. The two-sided exact paired sign-test p-value is 0.231 before adjustment for the many comparisons. For certified totals the fixed rule led 131–115 on disagreements, p=0.339. These intervals and tests describe matched results from an already-examined season.

The V173 return contains zero 2024 three-family vote panels. None of its 919 archived 2024 fixtures has a verified two-sided quoted target. It also contains zero 2025 provider-only or combined-price full-setting matrices. Provider and combined results above apply the earlier native election to the current signed contracts. The 816-game expanded winner uses 505 earlier outright books with complete archived prediction grids. The 33 additional earlier opposing-team books have settlement and price witnesses but no original full-setting grid.

[All 168 scorecards and intervals](scorecards.csv) · [40 prior elections](selections.csv) · [Out-of-time postseason grades](prior-postseason.csv) · [Paired weekly and prior differences](prior-weekly-pairs.csv) · [All 360 panel/week locks](weekly-locks.csv) · [Independent recount of 132,748 held calls](independent-check.json) · [Inputs and verification](verification.json)
