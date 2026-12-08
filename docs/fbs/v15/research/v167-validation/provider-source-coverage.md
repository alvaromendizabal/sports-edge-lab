# College football coverage from The Odds API

The paid historical feed returned all 901 completed FBS games in 355 grouped requests. Another 387 game requests looked up Kalshi alternate strikes for every fixture with an unresolved native spread or total. Each response was reread from a private archive with a verified SHA-256 digest.

| Earlier two-sided featured prices | Winner | Spread | Total |
|---|---:|---:|---:|
| Kalshi through The Odds API | 720/901 | 630/901 | 765/901 |
| DraftKings through The Odds API | 811/901 | 901/901 | 901/901 |

The provider returned its latest snapshot at or before each requested T−15. The snapshots during this season occurred 24 to 264 seconds before that instant. The alternate-line records contained both earlier offers for 518 of 732 decisive spread rivals and 796 of 949 total rivals. Their snapshots fell 261 to 264 seconds before T−15. The archive lacks an exchange order-change sequence across that interval. These provider observations add zero exact native certifications across the 538 challenged fixture markets.

For example, The Odds API returned two earlier offers for `KXNCAAFSPREAD-26SEP05MOHPITT-PITT15` at 2026-09-05T16:10:38Z. The registered cutoff was 2026-09-05T16:15:00+00:00. Each rival has its corresponding provider source digest in the [rival audit](rival-vendor-proof.csv.gz).

The 355 featured requests used 10,650 included credits. The 387 alternate requests used 4,270. The two extra historical entitlement and new-cutoff recovery checks used 60 credits in total. The current authenticated request returned both DraftKings sides on all three markets for all 41 named upcoming games. Another eight vendor events represented possible quarterfinal matchups in four scheduled playoff slots.

[Provider guide](https://the-odds-api.com/liveapi/guides/v4/#get-historical-odds) · [Kalshi bookmaker identifier](https://the-odds-api.com/sports-odds-data/bookmaker-apis.html) · [Source counts](provider-source-coverage.json) · [Independent validation](provider-replay-check.json)
