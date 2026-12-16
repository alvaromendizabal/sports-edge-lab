# Stories on Janus Forecast

[Season rules](seasons.md) · Train on 2020–21 through 2024–25. Validate on 2025–26 only. Freeze before testing on 2026–27. Football uses the starting year. No refit on validation or test.

Stories explain a team, a matchup or a decision with graphics and accessible text. Keep Latest as the homepage. Keep the forecast selectors, clock, evidence labels, results and every prior URL intact. Editorial work must leave research processes, reservations, locks and model inputs untouched.

Show the descriptive model name, venue, timestamp and evidence period. Keep the link to the [original target](target-construction.md) and exact model version in the private audit. Keep an archived line and its original prediction together through later repricing. Preserve all 27 approved NFL Week 14 graphics and any later approved Stories across releases. Confirm their digests in all three editions.

## Approved editions

Use the owner’s latest final selection. Verify the original archive against its manifest first. Remove superseded drafts and their thumbnails from every publication surface, including offline exports. Check new graphics separately. The Week 14 intake had 29 originals. Six were retired and four Giants graphics were added, giving [27 approved graphics](../../docs/nfl/v17/stories/catalog.json) across four stories, four editions, seven clubs and three fixtures. Do not reimport a draft to meet an earlier count.

| NFL 2026 Week 14 | Filing | Approved content | Timing |
|---|---|---|---|
| [How is Detroit still winning?](https://nfl.janusforecast.com/#tab=stories&season=2026&week=14&story=detroit-injury-replacements) | DET, team analysis, no fixture required | 12 graphics, all notes and sources. Keep prior-rate experiments labeled as reconstructions. | Dec 14, through Week 14 |
| [Can four get to Purdy?](https://nfl.janusforecast.com/#tab=stories&season=2026&week=14&story=rams-at-49ers) | LA and SF, `2026_14_LA_SF` | Six field notes, including both opening subjects. Open with the price of six. Use Purdy on the tile. Retain the disagreement between total models. | Dec 10 material for Dec 13 |
| [A game of first reads.](https://nfl.janusforecast.com/#tab=stories&season=2026&week=14&story=vikings-at-patriots) | MIN and NE, `2026_14_MIN_NE` | Five graphics ending with the missing starters. Both example scores illustrate settlement. | Dec 10 |
| [Does flying west cost wins?](https://nfl.janusforecast.com/#tab=stories&season=2026&week=14&story=giants-at-seahawks) | NYG and SEA, `2026_14_NYG_SEA` | Four graphics in printed order covering travel, scoring, road halves and the rushing matchup. | Dec 13, team comparisons through Week 13 |

Keep all three games labeled **Archived pregame preview**. Keep the Detroit feature separate, with a related link from Titans at Lions. Keep the earlier four-card Rams board, the Rams workload graphic and the superseded Vikings model graphic excluded. The six remaining Rams field notes retain share IDs 1–4, 6 and 7. A previously unapproved edition needs a new editorial approval. Retain every previously published, still-approved week at rollover.

Each sport owns its own catalog, identifiers, coverage periods and publication history. Reuse the design and validator after adapting schedule, clock, team and season conventions. Basketball may use a dated slate in place of a football week. Do not distribute these NFL graphics to the other competitions. Require verified artwork and local approval first.

## Navigation and reading

- Put Stories between Game desk and Records. Include small links on Latest and the relevant week, a count next to Team history on tagged clubs and one compact related story below each relevant score and replay summary. Preserve the original game, venue, market, cutoff, method and selected rank on return.
- Use the existing team names, club marks and official colors. Keep Cutback #53 in every palette and icon. Default and reset to Porcelain. The graphic itself keeps its original colors. Use the approved prototype and mockups as design references.
- Provide a stable link for each story and each graphic. Index links preserve season, week or slate, team, category and matchup filters. Both teams link to the same record. Support keyboard arrows, touch swipes, previous and next buttons, zoom, card count, edition selection when applicable, Save PNG, Copy link and native sharing with a fallback.
- Keep useful alternative text, source links, method notes, market observations and the exact observation clocks. Distinguish the original edition date, game date and actual site publication. Editorial commentary cannot create an issue receipt, change a grade or provide a model input without a separately verified pregame source.
- Load small thumbnails and request the full original only on demand. Keep the initial forecast view free of full graphics. The full Offline download must work disconnected and preserve original PNGs. Label compact fallbacks clearly.

## Publish and verify

Use the [publisher](https://github.com/alvaromendizabal/sports-edge-lab/tree/main/tools/nfl/stories) and its [example record](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tools/nfl/stories/example/story.json). Put the new record and ordered `01.png`, `02.png` and following files together outside the published directory. Include a separate folder for each edition when needed.

```sh
python3 -B tools/nfl/stories/build.py --site /path/to/staged-nfl-site --add /path/to/new-story/story.json
```

Use a staged copy of the compatible Game Center export. The publisher defaults to the read-only V17 predecessor, so always pass the staging directory explicitly. Preserve the [V17 mirror](https://github.com/alvaromendizabal/sports-edge-lab/tree/main/docs/nfl/v17) and verify the [V19 edition](https://github.com/alvaromendizabal/sports-edge-lab/tree/main/docs/nfl/v19) separately. A standalone scorecard is insufficient for a Game Center build.

Keep the existing catalog, media and publication dates in every NFL refresh. Run the same build without `--add` after forecast export and before sealing the release. Compare the roster of approved digests with the previous release. A new release may append approved stories. Block lost weeks, changed publication dates, ambiguous card ordering, duplicate images, missing descriptions, unsafe metadata, broken internal links, unknown clubs and mismatched fixtures. Check external links and report any access limitations separately. Never publish source archives, internal notes, licensed data, owner messages or machine paths.

Run the publisher tests and the offline export test in the [publishing guide](https://github.com/alvaromendizabal/sports-edge-lab/blob/main/tools/nfl/stories/PUBLISHING.md). Exercise 320, 390 and 430 pixel phones and desktop, light and dark palettes, filtered sharing, graphics, downloads, deep links, native history and return to the same selection. Verify originals and thumbnails by hash. Compare all retained model descriptions, prices, picks, grades, locks and data digests. Verify the [live index](https://nfl.janusforecast.com/#tab=stories), GitHub mirror, [compact companion](https://nfl.janusforecast.com/Janus-NFL-V17.html#tab=stories) and full Offline download separately. Return the links, phone and desktop screenshots, a count of approved graphics and any gaps.
