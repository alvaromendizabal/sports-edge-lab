# How often the winning policy used the archive

Four receiving policies shared the highest observed winner score at 623/816 exact native controls and 680/874 on the broader panel. They all use the saved football model only when the larger normalized market probability is at most 52.5%. Each archive arm contributed 41 pregame decisions. The ties reflect two archived sources and two fallback rules.

| Archived source and fallback | Correct on exact controls | Archive or curve direct / market fallback | Correct on broad panel | Archive or curve direct / market fallback | Model-only / Kalshi-only correct |
|---|---:|---:|---:|---:|---:|
| Local-160 trees since 2020, then Kalshi | 623/816 | 41 / 775 | 680/874 | 41 / 833 | 9 / 6 |
| Local-160 trees since 2020, then earlier alternate curve | 623/816 | 814 / 2 | 680/874 | 823 / 51 | 9 / 6 |
| Historical ridge-since-2020 form ablation, then Kalshi | 623/816 | 41 / 775 | 680/874 | 41 / 833 | 11 / 8 |
| Historical ridge-since-2020 form ablation, then earlier alternate curve | 623/816 | 814 / 2 | 680/874 | 823 / 51 | 11 / 8 |

When the model always used either of two archived saved CDF experts wherever a signed vote existed, it scored 622/816 with 457 direct archived votes and 679/874 with 440 direct archived votes. The strongest new policies with their own calculation on every game scored 620/816 and 677/874, matching the corresponding Kalshi totals. The 28-day team-residual model with prior mass eight and unit effect multiplier reached both numbers.

Direct counts indicate the chosen method had usable inputs. A direct calculation can agree with Kalshi. The goal measures total correct picks on the same settled contracts. All four joint leaders were identified after comparing 2026 results, and the prior-selected exact policy scored 616/816.

[Exact winner scorecards](winner-extension-scorecards.csv.gz) · [Full study scorecards](all-scorecards.csv.gz) · [Native winner extension](winner-extension.md)
