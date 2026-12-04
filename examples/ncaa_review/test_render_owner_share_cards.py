"""Invented native-shell fixtures for the source-preserving owner bridge."""
import json
import unittest

from examples.ncaa_review.apply_share_cards_presentation import encoded_data
from examples.ncaa_review.render_owner_share_cards import adapt_owner_html


def fixture():
    data = {'schema': 'sel.ncaa.r58.all_game_cards.v1', 'product': 'Spread & Totals',
            'games': [{'league': league, 'event_id': 'same-native-id', 'home_team': '<Invented & Home>',
                       'away_team': 'Invented Away', 'preferred_spread': None, 'preferred_total': None,
                       'expected_total': None, 'winner': None} for league in ('ncaam', 'ncaaw')]}
    encoded = json.dumps(data, separators=(',', ':')).replace('<', '\\u003c')
    # Public synthetic HTML with the documented native integration boundaries.
    return '''<!doctype html><meta http-equiv="Content-Security-Policy" content="script-src 'unsafe-inline'">
<style></style><p class="fine" id="release"></p><div class="controls"></div><div id="count" class="meta"></div>
<select id="sort"><option value="total">Total probability</option></select>
<script>const D=''' + encoded + ''';const $=x=>document.getElementById(x);
$('subtitle').textContent='Invented';
$('release').textContent='Invented';
function position(p,title){return 'placeholder'}
function card(c){let w=c.winner;return '<article>'+esc(c.completed?'Completed · '+outcome:c.source_status)+'</span><div class="label">'+esc(c.evaluation_role)+'</div>'+esc(w?.historical_prediction_role||'Prediction provenance unavailable')+'</article>'}
function render(){return 'placeholder'}
['view','search','sort'].forEach(()=>{});render();</script>'''


class OwnerBridge(unittest.TestCase):
    def test_exact_saved_payload_and_separate_league_exports(self):
        before = fixture()
        after = adapt_owner_html(before)
        self.assertEqual(encoded_data(before), encoded_data(after))
        self.assertIn('data-download-league=', after)
        self.assertIn('game.league===button.dataset.downloadLeague', after)
        self.assertIn('Owner review artifact · deployment not verified', after)
        self.assertIn('P.positionHtml(p,title)', after)
        self.assertIn('P.returnBoard(D,{league,query})', after)
        self.assertIn('canvas.toBlob', after)
        self.assertEqual(json.loads(encoded_data(after))['games'][0]['winner'], None)

    def test_rejects_wrong_owner_and_duplicate_identity(self):
        with self.assertRaises(ValueError):
            adapt_owner_html(fixture().replace('"league":"ncaam"', '"league":"nba"'))
        with self.assertRaises(ValueError):
            adapt_owner_html(fixture().replace('"league":"ncaaw"', '"league":"ncaam"'))

    def test_requires_original_native_boundaries(self):
        with self.assertRaises(ValueError):
            adapt_owner_html(fixture().replace('<div class="controls">', '<div>'))
        with self.assertRaises(ValueError):
            adapt_owner_html(adapt_owner_html(fixture()))


if __name__ == '__main__':
    unittest.main()
