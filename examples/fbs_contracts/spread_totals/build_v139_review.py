"""Build the public V139 review from retained public data and reviewed aggregates.

No private source, model, provider request or scientific fit is used by this builder.
"""
from __future__ import annotations
import argparse
import base64
import hashlib
import html
import json
from pathlib import Path


def build(directory: Path) -> str:
    template = Path(__file__).with_name('v139_review.html.in').read_text()
    review = json.loads((directory / 'release-review.json').read_text())
    markets = json.loads((directory / review['active_market_comparison']['filename']).read_text())
    board = (directory / review['retained_board']['filename']).read_bytes()
    if hashlib.sha256(board).hexdigest() != review['retained_board']['gzip_sha256']:
        raise ValueError('Retained public board bytes changed')
    if markets['snapshot']['new_forecasts'] or review['claims']['new_forecasts_issued']:
        raise ValueError('Public preparation cannot claim new forecasts')
    compact = lambda value: json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=True).replace('<', '\\u003c')
    graphics = json.loads((directory / 'share-cards/graphics.json').read_text())
    previews = ''.join('<a href="share-cards/' + html.escape(row['filename'], quote=True)
        + '"><img loading="lazy" width="1080" height="1920" src="share-cards/'
        + html.escape(row['filename'], quote=True) + '" alt="' + html.escape(row['alt'], quote=True)
        + '"><span>' + html.escape(row['title']) + '</span></a>'
        for row in graphics['artifacts'] if row['kind'] == 'weekly_overview')
    return template.replace('__REVIEW_JSON__', compact(review)).replace('__MARKET_JSON__', compact(markets)).replace('__BOARD_GZIP_BASE64__', base64.b64encode(board).decode()).replace('__GRAPHICS_PREVIEW__', previews)


def gallery(directory: Path) -> str:
    graphics = json.loads((directory / 'share-cards/graphics.json').read_text())
    sections = []
    kinds = [('release_recovery', 'Release and recovery'), ('weekly_overview', 'All 11 saved upcoming games'),
             ('individual_game', 'Individual matchup cards'), ('unmatched_source_event', 'Source-only event awaiting reconciliation')]
    found = set()
    for kind, title in kinds:
        rows = [row for row in graphics['artifacts'] if row['kind'] == kind]
        if not rows:
            continue
        found.update(row['filename'] for row in rows)
        cards = ''.join('<a href="' + html.escape(row['filename'], quote=True)
            + '"><img loading="lazy" width="1080" height="1920" src="' + html.escape(row['filename'], quote=True)
            + '" alt="' + html.escape(row['alt'], quote=True) + '"><span>' + html.escape(row['title']) + '</span></a>' for row in rows)
        sections.append('<section class="subsection"><h2>' + title + '</h2><div class="graphic-preview">' + cards + '</div></section>')
    if found != {row['filename'] for row in graphics['artifacts']}:
        raise ValueError('Every public graphic must appear in a declared gallery section')
    return '<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="FBS saved research cards: complete retained upcoming schedule, qualifications, and source-only coverage gap."><title>FBS Phone Cards · V139 · Sports Edge Lab</title><link rel="stylesheet" href="../review.css"></head><body><header class="masthead"><div class="wrap masthead-inner"><a class="wordmark" href="../">SPORTS EDGE LAB · FBS</a><span class="sport">PHONE CARDS</span></div></header><main class="wrap section"><p class="eyebrow">1080 × 1920 · December 3, 2026</p><h1>Saved research.<br>Ready to read.</h1><p>Open any card directly in the browser. These graphics preserve the latest recovered V138 forecast snapshot and separately dated market comparisons. Winner and spread probabilities remain held. No new forecast or prospective performance is claimed.</p><p><a class="button primary" href="../">Return to the complete review</a></p><div class="notice">11 canonical upcoming games are shown across four overview cards and eleven matchup cards. A separate source-only future event remains unconfirmed, with no canonical game ID or forecast.</div>' + ''.join(sections) + '<p class="fine">Publication creates no source refresh, owner execution or new champion. The linked public manifest retains each card’s dimensions, data scope and SHA-256.</p><a href="graphics.json">Graphic evidence manifest</a></main></body></html>\n'


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--directory', type=Path, default=Path('docs/fbs/spread-totals/v139'))
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    outputs = {args.directory / 'index.html': build(args.directory), args.directory / 'share-cards/index.html': gallery(args.directory)}
    if args.check:
        for output, rendered in outputs.items():
            if output.read_text() != rendered:
                raise SystemExit('Public V139 page differs from exact rebuild: ' + output.name)
        print('V139 public page exact rebuild: PASS')
    else:
        for output, rendered in outputs.items():
            output.write_text(rendered)
            print(str(output))


if __name__ == '__main__':
    main()
