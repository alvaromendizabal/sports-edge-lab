# V186: additional earlier native observations

This bounded cache recovery adds 31 observed game/market/cutoff cells across 18 fixtures:12 T−1 day winners,12 T−1 hour winners,6 T−1 hour spreads and 1 T−1 hour total. It reuses the already reviewed fixed policy for each horizon and market; there is no new policy search. The original positive-size cohorts remain unchanged.

| Horizon / market | Original matched | Additional observed | Broader observed model | Broader observed Kalshi | Missing of901 |
|---|---:|---:|---:|---:|---:|
| t5d / spread | 298/549 | 0 | 298/549 | 284/549 | 352 |
| t5d / total | 343/647 | 0 | 343/647 | 314/647 | 254 |
| t5d / winner | 510/672 | 0 | 510/672 | 508/672 | 229 |
| t1d / spread | 329/616 | 0 | 329/616 | 298/616 | 285 |
| t1d / total | 398/749 | 0 | 398/749 | 378/749 | 152 |
| t1d / winner | 573/749 | 12 | 585/761 | 573/761 | 140 |
| t1h / spread | 339/625 | 6 | 342/631 | 321/631 | 270 |
| t1h / total | 411/759 | 1 | 412/760 | 393/760 | 141 |
| t1h / winner | 579/759 | 12 | 591/771 | 583/771 | 130 |

The additions use authentic recorded native YES ask and complementary NO ask, where NO ask is 1 minus YES bid, from the same closed historical candle interval. Last trades are never substituted for asks. Both asks must be strictly between 0 and 1, and noncrossed. Each selected interval ends at or before its requested cutoff. The observation ages range from 0 to 226,800 seconds(63 hours). Every row records its actual observation and model input clocks; equal interval-end and cutoff timestamps do not prove an executable exact-cutoff quote.

The latest usable observed interval is chosen first. Within that observed time slice, the spread or total pair minimizes its larger ask, equivalently maximizing the lower of the two native gross payouts, with no floor or cap. The CSV exposes every candidate count and the selected payout. This proves the selected maximum among the cached quotes at that interval. It does not prove that every rival contract was quoted then, nor that an unobserved rival could not offer a higher lower payout. None of these 31 added cells has quoted-size or depth/fill verification; none is added to a positive-size or verified-exact cohort.

All 31 native contract identities and signed predicates are bound to the retained native catalog and its matching V173 menu digests.24 winner cells have the raw native terms object and native settled result. Four spread/total cells have matching native settled metadata and the signed catalog. Three spread cells lack the native postsettlement object in the retained archive, and are explicitly graded from their authenticated half-point native predicate and official final score; these three evidence classes remain separate in the ledger. No result is inferred from a last price. The three official-score-only tickers are KXNCAAFSPREAD-26 SEP19 NIUARIZ-ARIZ 32, KXNCAAFSPREAD-26 SEP19 NDSUSAC-NDSU 25 and KXNCAAFSPREAD-26 SEP26 TROYUSU-TROY 11.

Repricing preserves the fixed reviewed one-day winner law and the existing one-hour winner, spread and total laws. Dated score centers must be available by the cutoff; same-game and previous-contract anchors must meet the exact original policy clocks. The additions contribute 12/12 winners at each early cutoff,3/6 spread successes versus 2/6 Kalshi, and 1/1 total success for both. Those tiny samples are not independent evidence that the policies generalize. The current V186 one-day spread baseline is 329/616; no additional one-day spread quote was recovered.

The raw native archive contains 101 SHA-verified JSON source objects. Separately, the restored Odds API caches were scanned for actual paired historical Kalshi offers with consistent fixture identity, kickoff and quote/snapshot cutoffs; they yielded no extra positive-size early gap cells. This recovery uses already retained native historical observations and makes no new provider calls.

All 31 additions with proof and clocks (unavailable public artifact; original target: `added 31.csv`), all 901 games at all 9 early market/cutoff combinations (unavailable public artifact; original target: `full 901-early.csv`), [matched coverage scorecards](scorecards.csv), [native pair selection proof](native-pair-selection.csv), [deterministic verifier manifest](verification.json), [integrated readback](integration-verification.json).

The 8,109-row ledger includes every still-unpriced game and its reason. The 901 fixture census is unchanged; this is wider observed-price evidence, not a claim that every game or every early cutoff was listed and executable on Kalshi. Best-observed results are selection-exposed; independently graded prospective decisions remain 0. The deterministic executable reopens the sealed cache, selects the same 31 observations, replays the fixed rules, and checks every public output SHA.
