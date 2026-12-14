# Publishing NFL Stories

[Stories index](https://nfl.janusforecast.com/#tab=stories) · [Example record](example/story.json) · [Published catalog](../../../docs/nfl/v17/stories/catalog.json)

## Add a story

1. Copy [story.json](example/story.json) into a clean working folder outside the public site. Replace its text, week, team IDs and sources. Put the matching public PNG files beside it in reading order, named `01.png`, `02.png` and so on. Review the original pixels and embedded metadata before use.
2. At the repository root, run the following command with your folder's actual path. Use Python 3.10 or newer, Pacific time zone data and ImageMagick with WebP support.

```sh
python3 -B tools/nfl/stories/build.py --add /path/to/new-story/story.json
```

3. Check the preview, publish the generated NFL files through the normal review and deployment process, and verify the public and downloaded versions. The build runs locally. It does not send the site to a host. Keep incoming folders outside the commit.

The build preserves original PNGs, creates small thumbnails, checks the full catalog and derives all filters, team counts, week links and related matchup links. The supplied record controls the reading order. No changes to the JavaScript or forecast data are needed.

## Record rules

- **Permanent address.** Give each story a stable, unique lowercase slug. Use letters, digits and single hyphens. Keep the same slug for every tagged team. The first graphic opens at `#tab=stories&season=2026&week=14&story=rams-at-49ers`. For a specific graphic append `&edition=field-notes&card=3`. Do not reuse a slug.
- **Team analysis.** Use `team-analysis` and one or more IDs from the [club registry](../../../docs/nfl/v17/team-assets.json). The example uses `DET`. The coverage week defaults to the story week. Name reconstructions explicitly. A team story needs no game. Other lowercase, hyphenated categories work as retrospective analysis.
- **Archived pregame preview.** Use `game-preview`, the actual game ID in `fixture`, and the away and home IDs in that order. For example, `2026_14_LA_SF` uses `["LA","SF"]`. The game date comes from the official kickoff in Pacific time. Use this category for completed games only.
- **Dates and evidence.** The original `edition_date_pt` uses YYYY-MM-DD. Put earlier observation and calculation times in each edition's `note` or card's `context`. State fallback rules, disagreements and hypothetical settlements. The publisher keeps the date an item first joined Stories separately in the release manifest. Publication does not issue or grade a forecast.
- **Multiple editions.** Supply one record and one folder per edition, named after its stable `id`. For example, place `matchup/01.png` and `availability/01.png` beside the record in those two subfolders. Each edition starts at position 1. The first edition opens first. Preserve both graphics if the incoming filenames happen to share a number by renaming according to the editorial order.
- **Accessibility and references.** Every card needs a title and useful `alt` text covering the main result. Add the calculation, units and limitations in `context`. Both the story and individual cards can have `sources` lists of label and public HTTPS URL pairs. Optional `sha256` values on incoming cards must match the original file bytes.
- **Artwork.** By default, the tile uses the first thumbnail. Set `cover_graphic` to a different position in the first edition to feature that image. An optional static `cover.webp` beside the record takes precedence. Either choice leaves the opening card at position 1. Check that credits and sharing rights cover the original PNG downloads.

## Check the release

Run the validator without modifying the site. The second command runs the import and rejection tests in temporary directories. The final command exercises the generated offline download using Node.js.

```sh
python3 -B tools/nfl/stories/publish.py docs/nfl/v17
python3 -B tools/nfl/stories/test_publish.py
node tools/nfl/stories/portable-test.cjs docs/nfl/v17
```

The validator checks the active fixture and logo registries, story routes and IDs, dates, card order, missing alternative text, media checksums, dimensions, unreferenced files and duplicate PNGs. It checks public source URL syntax by default. Add `--check-links` to the first command on a network-enabled review machine to probe HTTPS destinations. A blocked request also needs review. Check the source in a browser before treating an access failure as a dead link.

Open the [game center](https://nfl.janusforecast.com/) and confirm Latest still opens first. Try the relevant week, both tagged clubs, the match page, individual card links, keyboard navigation, touch controls and back navigation. Check that the original market selection returns unchanged. Test the full **Offline** download with networking disabled. The static companion includes compact artwork, while the full download embeds the original PNGs.

## Keep previous weeks

Keep the entire `docs/nfl/v17/stories/` directory and the existing `stories` section of the release manifest when refreshing the forecast. Run `python3 -B tools/nfl/stories/build.py` after the NFL export and before computing the final publication digests. The generator checks the forecast data and reapplies the editorial pages to the export. Missing template hooks stop the build. Rebuild without `--add` once the new record is already in the catalog.

At season rollover, before replacing the old fixture registry, run `python3 -B tools/nfl/stories/publish.py docs/nfl/v17 --archive-season 2026` with the retiring season. Include its small `history/` file in review. It retains only fixture IDs, week, clubs and kickoff needed to validate retired links. Current seasons always resolve against the active schedule. Retained stories remain readable even when the current game desk no longer lists the old fixture.
