# Regular-season validation on the seventh of December, January and February

The previous two-year Kalshi price audit covered the NCAA tournaments. This independent transfer applies the same earlier-game scoring rule to every Division I final on the seventh of December, January and February in each earlier season. The six contest dates per division yielded 775 final fixtures and 343 price-resolved outcomes, each checked against the official numeric result. Every selected spread and total came from a Kalshi event request to The Odds API that included alternate lines. Each quote and its provider snapshot preceded or equaled the verified cutoff. These prices are provider observations.

| Division | Season | Market | NCAA finals | Selected | Direct model correct / graded | Model with fallback vs. Kalshi / matched |
|---|---|---|---:|---:|---:|---:|
| Men | 2024-25 | Winner | 151 | 0 | 0/0 | 0 vs. 0 / 0 |
| Men | 2024-25 | Spread | 151 | 0 | 0/0 | 0 vs. 0 / 0 |
| Men | 2024-25 | Total | 151 | 0 | 0/0 | 0 vs. 0 / 0 |
| Men | 2025-26 | Winner | 258 | 112 | 50/76 | 74 vs. 78 / 111 |
| Men | 2025-26 | Spread | 258 | 102 | 36/70 | 46 vs. 43 / 96 |
| Men | 2025-26 | Total | 258 | 110 | 36/76 | 54 vs. 58 / 104 |
| Women | 2024-25 | Winner | 93 | 0 | 0/0 | 0 vs. 0 / 0 |
| Women | 2024-25 | Spread | 93 | 0 | 0/0 | 0 vs. 0 / 0 |
| Women | 2024-25 | Total | 93 | 0 | 0/0 | 0 vs. 0 / 0 |
| Women | 2025-26 | Winner | 273 | 19 | 6/6 | 17 vs. 16 / 19 |
| Women | 2025-26 | Spread | 273 | 0 | 0/0 | 0 vs. 0 / 0 |
| Women | 2025-26 | Total | 273 | 0 | 0/0 | 0 vs. 0 / 0 |

The one-to-four-game rule uses numeric finals in the eight preceding calendar dates, confirmed independently in an ESPN score-bearing recap and the NCAA official result. Each replacement side uses both teams’ own scoring and points allowed as of T−15. The separate strict four-game rule uses the same inputs and fallback. All decisions here are reconstructed. No original issue time is assigned to them.

In 2024–25 the spread and total products were unlisted, and these dates yielded no verified Kalshi winner pairs. No 50/50 two-season winner can be selected from this extension. Although the 2025–26 women’s sample yielded winner prices, it yielded no qualifying spread or total. The three regular-season dates represent their own calendar cohort and remain separate from tournament and current-season scorecards.

[Every official game](fixtures.csv.gz) · [Every missing game and market](missing-inputs.csv) · [Decisions and original source clocks](decisions.csv.gz) · [Earlier released score inputs](score-inputs.csv.gz) · [Accuracy, matched controls and uncertainty](scorecards.csv) · [Coverage](coverage.csv) · [Method registration](registration.json) · [Verified source archive](seal.json)
