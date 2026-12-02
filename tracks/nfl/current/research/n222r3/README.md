# NFL Spread & Totals — dated Week 13 research and binary evaluation status

The corrected archive contains **14 saved Week 13 games / 28 saved margin and total rows**, issued December 1, 2026 at **3:35 a.m. Pacific (11:35 UTC)**. The earlier statement that these 14 games were missing was incorrect. The recorded missing selected rows belong to Weeks 14–18: 30, 32, 32, 32 and 32 game-target rows.

There are still **zero currently qualified forecasts** and **zero current qualified Kalshi positions**. This correction recovers saved outputs; it does not refresh inputs, run research, recertify a model or issue a new prediction.

- [Open the self-contained 14-game board](week13.html).
- [Open the full research status report](index.html).
- [Open seven screenshot-ready phone sheets](phone-cards.html).
- Phone PNGs: [1](phone/week13-research-01.png), [2](phone/week13-research-02.png), [3](phone/week13-research-03.png), [4](phone/week13-research-04.png), [5](phone/week13-research-05.png), [6](phone/week13-research-06.png), [7](phone/week13-research-07.png). Every image is 1080 × 1920, with two dated games per sheet.

## Keep the model identities separate

The selected legacy raw heads are N208 PyTorch for margin (public role alias **R3-M1**) and an N211X eight-model blend for total (**R3-T1**). The separately recorded N213F Ridge point-display references use **R3-PM1** and **R3-PT1**. Point-display numbers must not be labeled as raw selected-head outputs.

The raw and display layers favor different winners in six of fourteen games. BUF at NE, for example, has a raw mean of NE by 40.7 versus a point-display mean of BUF by 5.7. This is a material validity limitation. Raw independently selected margin and total heads are not a certified joint team-score forecast. Their status is `LEGACY_TARGET_ENVIRONMENT_NOT_RECERTIFIED`; neither layer establishes calibrated current betting confidence. Winner values are saved team-win marginals, preserving possible tie mass, not binary YES/NO contract probabilities. No tie or push is offered as a selection.

The pages publish rounded selected outputs, original issue/feature/history clocks, public model-family role aliases and coverage limitations. They exclude exact private recipe identifiers, private integrity proofs, source payloads, prices, weights and execution packages. There is no price-based return claim or current Circa selection.

## Performance remains pending

The primary report retains **binary 2026 evaluation pending** on the full frozen 179-game manifest. Legacy sportsbook results remain behind closed audit panels. Those observations cannot become binary wins or losses without actual contract definitions and authenticated settlement labels; missing labels cannot shrink the declared denominator. Exposed 2026 selection is not an untouched test. The frozen manifest does not establish coverage of every game through the review date. No 70% result or V13 completion is asserted.

The research return recorded 8 new real fits, 138 reused fitted units and 128 optimizer calls. This publication update performs none of those operations. R3 availability coverage remains a dated 0/28 clinical team-game observation, not a statement that every player is healthy.

## Source and hosted publication are separate

The NFL-only archive correction is prepared in GitHub source. The public Site remains the previously deployed version 94 while write access is blocked. Do not infer a deployment or source refresh from the existence of this source change. The existing hosted route is [the research status page](https://sports-edge-lab-nfl-current.alv-mendizabal.chatgpt.site/research/n222r3/).

## Rebuild and verify

`week13.json` is the sanctioned rounded archive export. `evidence.json` preserves legacy aggregate outcomes and the corrected coverage distinction. Neither contains the private owner archive.

```bash
python tracks/nfl/current/research/n222r3/build_public.py --check
node tracks/nfl/current/research/n222r3/verify_archive.cjs
python tracks/nfl/current/research/n222r3/render_phone_cards.py
```

The browser verifier checks exact saved model-role separation, clocks, coverage, mobile/desktop rendering, search controls, script-free access and phone-sheet dimensions. It is also invoked for local source pages by the existing NFL browser CI. The deterministic Pillow renderer draws the numbers from the same rounded export; it does not use image generation. It needs Pillow and DejaVu Sans. The self-contained HTML includes its styles, content and search behavior without fetching private services.
