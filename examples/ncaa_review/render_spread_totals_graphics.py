"""Render exact public-board data as phone and desktop infographics.

These are authored data graphics, not browser/device screenshots. Rendering
does not retrieve sources, run models, or certify public deployment.
"""
from collections import Counter
from datetime import datetime
import json
from pathlib import Path
from zoneinfo import ZoneInfo

from PIL import Image, ImageDraw, ImageFont
from update_spread_totals_status import PAGE, read_projection, week_label


BG, CARD, BORDER = '#112d39', '#1d3d4b', '#476371'
WHITE, MUTED, GREEN, AMBER = '#f4f7f0', '#bdcdd4', '#d7efac', '#ffdc94'
FONTS = Path('/usr/share/fonts/truetype/dejavu')


def font(size, bold=False):
    return ImageFont.truetype(str(FONTS / ('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')), size)


def lines(draw, message, x, y, width, size=38, color=MUTED, bold=False):
    face = font(size, bold)
    out = []
    for paragraph in str(message).split('\n'):
        line = ''
        for word in paragraph.split():
            trial = (line + ' ' + word).strip()
            if draw.textlength(trial, font=face) > width and line:
                out.append(line); line = word
            else:
                line = trial
        out.append(line)
    for line in out:
        draw.text((x, y), line, font=face, fill=color)
        y += round(size * 1.34)
    return y


def box(draw, xy):
    draw.rounded_rectangle(xy, radius=34, fill=CARD, outline=BORDER, width=2)


def count(value):
    return 'Unknown' if value is None else f'{value:,}'


def local_clock(value):
    clock = datetime.fromisoformat(value.replace('Z', '+00:00')).astimezone(ZoneInfo('America/Los_Angeles'))
    return clock.strftime('%b %-d · %-I:%M %p Pacific')


def facts(data):
    owner, review = data['owner_return'], data['current_review']
    leagues = Counter(row['league'] for row in data['games'])
    preparation = data.get('engineering_preparation', {})
    title = preparation.get('graphic_title', 'Qualification pending')
    note = preparation.get('graphic_note', 'Runner repair in preparation')
    return {'owner': owner, 'review': review, 'leagues': leagues,
        'release': owner['release'].replace('B063', ''),
        'preparation_title': title, 'preparation_note': note,
        'preparation_release': preparation.get('release', 'Next').replace('B063', ''),
        'clock': local_clock(data['schedule_snapshot']['newest_row_observation'])}


def phone(data):
    f = facts(data); r = f['owner']; week = f['review']
    image = Image.new('RGB', (1170, 2532), BG); draw = ImageDraw.Draw(image)
    lines(draw, 'SPORTS EDGE LAB / NCAA', 80, 62, 1010, 34, GREEN, True)
    lines(draw, 'Spread &\nTotals', 80, 140, 1010, 108, WHITE, True)
    lines(draw, week_label(week, long_month=True, include_year=True), 80, 432, 1010, 45, WHITE, True)
    lines(draw, 'Pacific time · Dated source snapshot', 80, 495, 1010, 31)
    box(draw, (64, 568, 1106, 842))
    lines(draw, count(week['week_captured_rows']), 102, 597, 340, 112, GREEN, True)
    lines(draw, 'captured rows\nthis review week', 380, 630, 670, 39, WHITE, True)
    draw.line((104, 751, 1067, 751), fill=BORDER, width=2)
    lines(draw, f"{week['week_captured_men_rows']:,} men", 104, 777, 450, 38, WHITE, True)
    lines(draw, f"{week['week_captured_women_rows']:,} women", 622, 777, 430, 38, WHITE, True)
    box(draw, (64, 880, 1106, 1153))
    lines(draw, 'CURRENT FORECAST STATUS', 104, 915, 960, 30, GREEN, True)
    lines(draw, 'Unavailable', 104, 972, 960, 64, WHITE, True)
    lines(draw, 'No verified current picks in this public review.', 104, 1064, 960, 31)
    box(draw, (64, 1191, 1106, 1667))
    lines(draw, f"{f['release']} · LATEST VERIFIED RETURN", 104, 1228, 960, 30, AMBER, True)
    lines(draw, 'Failed; partial work\npreserved', 104, 1285, 960, 56, WHITE, True)
    lines(draw, f"{r['science_stages_completed']} / {r['science_stages_registered']} workflow stages complete", 104, 1455, 960, 36)
    stage_word = 'stage' if r['new_science_stages_completed'] == 1 else 'stages'
    lines(draw, f"{r['new_science_stages_completed']} new {stage_word} · {r['previously_completed_stages_reused']} reused", 104, 1511, 960, 34)
    lines(draw, f"{count(r['new_owner_fits'])} {r.get('new_owner_fit_display_label', 'new owner fits recorded')}", 104, 1570, 960, 36, AMBER)
    box(draw, (64, 1705, 1106, 1973))
    lines(draw, f"{f['preparation_release']} · NEXT PREPARATION", 104, 1742, 960, 30, GREEN, True)
    lines(draw, f['preparation_title'], 104, 1793, 960, 48, WHITE, True)
    lines(draw, f['preparation_note'], 104, 1874, 960, 31)
    box(draw, (64, 2011, 1106, 2322))
    lines(draw, 'RETAINED SCHEDULE CLOCK', 104, 2048, 960, 30, GREEN, True)
    lines(draw, f['clock'], 104, 2104, 960, 38, WHITE, True)
    lines(draw, f"{len(data['games']):,} captured rows overall", 104, 2181, 960, 35)
    lines(draw, f"{f['leagues']['ncaam']:,} men · {f['leagues']['ncaaw']:,} women", 104, 2237, 960, 34)
    end = lines(draw, 'Coverage remains incomplete. Engineering checks do not establish forecast accuracy.',
        80, 2374, 1010, 31)
    if end > 2512:
        raise ValueError('Phone graphic text exceeds its canvas')
    return image


def desktop(data):
    f = facts(data); r = f['owner']; week = f['review']
    image = Image.new('RGB', (1920, 1200), BG); draw = ImageDraw.Draw(image)
    lines(draw, 'SPORTS EDGE LAB / NCAA BASKETBALL', 72, 54, 1776, 28, GREEN, True)
    lines(draw, 'Spread & Totals', 72, 123, 1776, 92, WHITE, True)
    lines(draw, week_label(week, long_month=True, include_year=True) + ' · Pacific time · Separate men’s and women’s research', 72, 254, 1776, 30)
    for x in (72, 673, 1274):
        box(draw, (x, 340, x + 574, 841))
    lines(draw, 'DATED SCHEDULE', 108, 378, 500, 27, GREEN, True)
    lines(draw, count(week['week_captured_rows']), 108, 433, 500, 112, GREEN, True)
    lines(draw, 'captured rows this review week', 108, 594, 500, 31, WHITE, True)
    lines(draw, f"{week['week_captured_men_rows']:,} men\n{week['week_captured_women_rows']:,} women", 108, 704, 500, 32)
    lines(draw, 'CURRENT FORECASTS', 709, 378, 500, 27, GREEN, True)
    lines(draw, '0', 709, 433, 500, 112, GREEN, True)
    lines(draw, 'verified current picks', 709, 594, 500, 31, WHITE, True)
    lines(draw, 'No new qualified prediction has been added to this public review.', 709, 683, 500, 29)
    lines(draw, f"{f['release']} VERIFIED RETURN", 1310, 378, 500, 27, AMBER, True)
    lines(draw, 'Failed; partial\nwork preserved', 1310, 444, 500, 42, WHITE, True)
    lines(draw, f"{r['science_stages_completed']} / {r['science_stages_registered']} workflow stages\n{r['new_science_stages_completed']} new · {r['previously_completed_stages_reused']} reused", 1310, 590, 500, 32)
    lines(draw, f"{count(r['new_owner_fits'])} {r.get('new_owner_fit_display_label', 'new owner fits recorded')}", 1310, 704, 500, 30, AMBER)
    box(draw, (72, 881, 1848, 1096))
    lines(draw, f"{f['preparation_release']} · {f['preparation_title']}", 108, 917, 790, 32, WHITE, True)
    lines(draw, f['preparation_note'], 108, 990, 790, 27)
    lines(draw, 'Retained source clock · ' + f['clock'], 967, 917, 830, 27, WHITE, True)
    lines(draw, f"{len(data['games']):,} total captured rows · Complete census unproved", 967, 990, 830, 27)
    lines(draw, 'Dated observations remain visible. Engineering qualification is separate from scientific accuracy and publication.',
          72, 1135, 1776, 24)
    return image


def main():
    _, _, data = read_projection(PAGE)
    if any(row.get('predicted_winner') is not None for row in data['games']):
        raise ValueError('This status-graphic layout requires an explicit forecast-aware redesign before picks are available')
    for name, image in [('spread_totals_phone.png', phone(data)), ('spread_totals_desktop.png', desktop(data))]:
        image.save(PAGE.parent / name, format='PNG', optimize=True)
        print(json.dumps({'file': name, 'width': image.width, 'height': image.height,
                          'method': 'Authored public data infographic; not a browser screenshot'}))


if __name__ == '__main__':
    main()
