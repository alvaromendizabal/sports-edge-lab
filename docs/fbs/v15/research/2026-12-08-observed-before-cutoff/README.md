# 2026 FBS saved forecasts at the latest paired pregame price

The verified census contains 901 completed FBS-involved fixtures. The latest usable two-sided quote at or before T−15 covers 890 winners and all 901 spreads and totals. Each model and the Kalshi control receive the same native contract, signed line, outcome and observed prices. The 11 missing outright pairs remain in the [fixture-level price ledger](fixture-prices.csv).

| Market | Highest measured model | Kalshi on identical contracts | Difference | Additional correct for 70% |
| --- | ---: | ---: | ---: | ---: |
| Winner | 695/890 (78.09%) | 692/890 (77.75%) | +3 | 0 |
| Spread | 488/901 (54.16%) | 460/901 (51.05%) | +28 | 143 |
| Total | 480/901 (53.27%) | 447/901 (49.61%) | +33 | 151 |

Three primary winner settings tied. The two original FBS confidence rules use the tree forecast and the form-feature-ablated ridge. Their discordant wins and losses against Kalshi were 9 and 6, and 11 and 8. The third setting uses the forecast-only preceding-season calibration received from NFL row 187. It won 13 games missed by Kalshi and lost 10 won by Kalshi. All 25 new or retimed native winner quotes lay outside the two original .525 confidence gates. [Full registered names, matched counts and intervals](matched-leaders.csv) · [4,472 model-game decisions](named-game-results.csv)

The spread leader uses the .525 confidence gate with joint_margin_a57b871ec2a9. Both newly priced games lacked a signed vote at that native ticker in the two original forecast archives. Its registered shorter-payout fallback missed both. The totals leader team_h84_s8_m2 used earlier matured team results on 888 fixtures and its fallback on 13. Their paired wins and losses against Kalshi were 166 and 138 for spread and 187 and 154 for total. [Family maxima and ties](named-scorecards.csv)

On all 901 official winner outcomes, native_calibration and ridge2020/half_book_margin/192 each picked 704 correctly (78.14%). Those saved team decisions scored 693/890 on the 890 games with paired quotes. Georgia Southern–Louisiana Tech illustrates why the dated component matters. The saved native ridge component picked Louisiana Tech at 23:00 UTC on December 4. The separately maintained V158 score-law release had no law bound to that kickoff and fell back to the Kalshi pick, Georgia Southern. The matched archive retains the dated original. [All 1,802 named team decisions](locked-all-season-winner-votes.csv)

## Exactly T−15 and the earlier observed prices

| Certified population | Highest observed | Same-contract Kalshi |
| --- | ---: | ---: |
| Winner | 623/816 | 620/816 |
| Spread | 359/658 | 331/658 |
| Total | 336/606 | 300/606 |

The exact spread and total populations additionally require a certificate for the higher-paying pair selection across all relevant alternates. Of the 34 additional usable earlier native closes, 16 extend outright coverage, two extend spreads and one extends totals. The remaining 15 replace older quotes. The oldest usable observation is for UT Martin–West Virginia, 63 hours and 45 minutes before T−15. The original provider script reproduced all 2,703 game-market selection decisions from 70,774 featured and alternate offers. Independent ranking reproduced 1,789 native spread and total menus. In six provider game-markets a seemingly better two-price listing showed zero available size on one side. [Exact registered leaders](exact-leaders.csv) · [Quote times, source types and original contracts](fixture-prices.csv) · [Zero-size examples](zero-size-offers.csv)

## Historical methods and transfer results

The archive program repriced 53,016 scorecards across two overlapping populations, totaling 47,677,095 candidate-game votes. These counts include overlapping variants and comparators. Independent checks reproduced 2,664,090 original margin votes and 71,766 original team-effect votes on unchanged inputs. The primary table contains 28,269 same-price scorecards. [Prior-season choices](earlier-season-selected.csv) · [Historic matched model ties](model-ties.csv) · [Verification counts](verification.json)

The NFL 187 receiving experiment scored 35 policies across 2,692 signed contracts. It fitted nine full or ablated market-offset calibrations using 505 winner, 391 spread and 356 total native contracts from 2025. Training admitted only earlier settlements. Inverting final-week results left the held decisions, elections and coefficients invariant. The best within this study scored 695/890, 487/901 and 479/901. The winner stack’s week-block 95% interval for its accuracy difference versus Kalshi ran from −0.59 to +1.33 percentage points. [315 overlapping scorecards](187-scorecards.csv) · [Weekly freezes](187-weekly.csv) · [2025 elections](187-prior.csv)

NBA 188 supplied four weekly small-family voting rules. Across twelve signed panels they produced 37,928 candidate-game grades and 180 panel-week freezes. On the largest original populations their best scores were 673/874 winners, 462/899 spreads and 449/900 totals. NCAA rows 189 and 190 are men's and women's receiving results for the same prior-season methods in FBS 186 and NFL 187. Their basketball-specific coefficients and outcomes supply no independent FBS grades. [60 scorecards](188-scorecards.csv) · [Weekly chronology](188-weekly.csv) · [Register through row 190](registry-disposition.csv)

The retrospective rankings include selection on 2026 outcomes. New combinations have zero prospectively issued and independently graded FBS picks. Some saved curve, stack and weekly-rule settings require fresh evidence on changed contracts before a complete comparison on the enlarged population. [Original and enlarged population coverage](extended-source-coverage.csv) · [Unmatched-candidate ceilings](unrebound-candidate-bounds.csv)
