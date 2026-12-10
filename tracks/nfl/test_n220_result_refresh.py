"""Independent publication contracts for the unmodified v90 forecast issue."""
from pathlib import Path
import hashlib,json,re,unittest
from legacy_publication_fixtures import historical_root_or_defer

HERE=Path(__file__).resolve().parent
BASE=HERE/'current'
STAGE=BASE
OLD=NEW=HTML=None

class ResultEditionContracts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        global BASE, STAGE, OLD, NEW, HTML
        BASE=historical_root_or_defer(cls,'N220');STAGE=BASE
        OLD=json.loads((BASE/'week-12-field-notes/n219/week-12-picks.json').read_text())
        NEW=json.loads((STAGE/'week-12-field-notes/n220/week-12-picks.json').read_text())
        HTML=(STAGE/'week-12-field-notes/n220/index.html').read_text()

    def test_issued_forecasts_unmodified(self):
        def without_grades(value):
            if isinstance(value,dict):return {k:without_grades(v)for k,v in value.items()if k!='result'}
            if isinstance(value,list):return [without_grades(v)for v in value]
            return value
        self.assertEqual([g['id'] for g in OLD['games']],[g['id'] for g in NEW['games']])
        for old,new in zip(OLD['games'],NEW['games']):
            for field in ['issue','winner','win_probability','tie_probability','margin','total','picks','source_qualified_alternatives','new_n216_alternatives','new_n217_alternatives','current_selected_replay','latest_selected_replay','earlier_issue','availability_clock','football_history_clock']:
                self.assertEqual(without_grades(old.get(field)),without_grades(new.get(field)),(old['id'],field))

    def test_final_grade_requires_completed_source(self):
        game=next(g for g in NEW['games'] if g['away']=='LV')
        self.assertEqual(game['state'],'final');self.assertEqual(game['score'],{'LV':16,'CLE':13})
        for rows in game['picks'].values():
            for pick in rows.values():self.assertEqual(pick['result'],'Lost')
        self.assertIn('Final · LV 16 — CLE 13',HTML)
        self.assertNotIn('Not a final result.',HTML)

    def test_every_changed_grade_from_saved_line(self):
        game=next(g for g in NEW['games']if g['away']=='LV')
        for family in ('picks','source_qualified_alternatives','new_n216_alternatives','new_n217_alternatives'):
            for rows in game.get(family,{}).values():
                for target,p in rows.items():
                    edge=((16-13)if p['side']=='LV'else(13-16))+p['line'] if target=='margin'else (29-p['line'])*(1 if p['side'].lower()=='over'else-1)
                    self.assertEqual(p['result'],'Won'if edge>0 else'Lost'if edge<0 else'Push')

    def test_public_source_receipt(self):
        receipt=NEW['result_refresh']['game_status_receipt']
        self.assertEqual(receipt['bytes'],179868)
        self.assertEqual(receipt['sha256'],'e09dcf38732e2b18b41aa48f8970bf022adfa78ed402b0231819ac37689536dc')
        self.assertEqual(NEW['result_refresh']['new_completed_game_ids'],['2026_12_LV_CLE'])
        self.assertEqual(receipt['captured_complete_utc'],'2026-11-30T04:54:34.960784+00:00')

    def test_records_and_denominators(self):
        r=NEW['result_refresh']
        self.assertEqual((r['completed_population'],r['registered_population'],r['week_final_games'],r['week_started_games'],r['week_upcoming_games']),(178,272,15,0,1))
        self.assertEqual(r['saved_pregame_pick_records']['wins_margin'],{'Won':8,'Lost':5,'Push':1})
        self.assertEqual(r['saved_pregame_pick_records']['wins_total'],{'Won':8,'Lost':6})
        self.assertEqual(r['new_completed_games'],1)

    def test_execution_report_honest(self):
        x=NEW['latest_execution_status']
        self.assertEqual((x['status'],x['failed_stage'],x['new_model_fits'],x['new_selected_models']),('PARTIAL_RESUMABLE',3,0,0))
        self.assertIn('It did not reach new model fitting or champion selection',HTML)
        self.assertNotIn('main research results pending',HTML)
        self.assertIn('Strict V13 remains incomplete',HTML)
        self.assertEqual(NEW['result_refresh']['successor_research_status'],'N220_QUALIFICATION_PASSED_MAIN_NOT_LAUNCHED')

    def test_all_saved_qualifications_remain(self):
        self.assertEqual(HTML.count('Graded against a later pregame reference line'),4)
        self.assertEqual(HTML.count('Best-model replay · reconstructed after the game'),5)

    def test_clinical_and_weather_clock_unchanged(self):
        name='monday-current-context.json'
        self.assertEqual((BASE/'week-12-field-notes/n219'/name).read_bytes(),(STAGE/'week-12-field-notes/n220'/name).read_bytes())
        self.assertIn('New context only.',HTML)

    def test_market_options_unchanged(self):
        for name in ['all-book-options.json','sunday-midday-issues.json','weather.json']:
            self.assertEqual((BASE/'week-12-field-notes/n219'/name).read_bytes(),(STAGE/'week-12-field-notes/n220'/name).read_bytes())

    def test_circa_unchanged_grade_and_five_games(self):
        old=json.loads((BASE/'week-12-field-notes/n219/circa-result-refresh.json').read_text())
        new=json.loads((STAGE/'week-12-field-notes/n220/circa-result-refresh.json').read_text())
        for key in ('original_five','all_sides'):
            for a,b in zip(old[key],new[key]):
                self.assertEqual({k:v for k,v in a.items()if k!='result'},{k:v for k,v in b.items()if k!='result'})
                if a['game_id']=='2026_12_LV_CLE':self.assertEqual(b['result'],'Won'if b['side']=='LV'else'Lost')
                else:self.assertEqual(a,b)
        self.assertEqual(sorted(r['result']for r in new['original_five']),['Lost','Push','Won','Won','Won'])
        self.assertEqual(len({x['game_id'] for x in new['original_five']}),5)
        self.assertEqual(HTML.count('Original five line results:'),1)

    def test_root_navigation_preserved(self):
        root=(STAGE/'index.html').read_text()
        ids=re.findall(r'\bid="([^"]+)"',root)
        self.assertEqual(len(ids),41);self.assertEqual(len(ids),len(set(ids)))
        self.assertIn('N206 completed',root);self.assertIn('Original N211',root)
        self.assertIn('week-12-field-notes/n220/',root)

    def test_public_privacy(self):
        for path in (STAGE/'week-12-field-notes/n220').rglob('*'):
            if path.suffix not in ('.json','.html','.js'):continue
            text=path.read_text()
            for forbidden in ['/home/sagemaker-user','s3://','.pyz','PARENT_N210_CENSUS.json','feature_names_in_']:
                self.assertNotIn(forbidden,text,str(path))

    def test_source_manifest_matches_published_assets(self):
        review=json.loads((STAGE/'n220-source-review.json').read_text())
        self.assertEqual(len(review['files']),13)
        for name,record in review['files'].items():
            data=(STAGE/name).read_bytes()
            self.assertEqual(len(data),record['bytes'])
            self.assertEqual(hashlib.sha256(data).hexdigest(),record['sha256'])

    def test_phone_assets_and_card_count(self):
        self.assertEqual(len(re.findall(r'<article[^>]*data-game-id=',HTML)),16)
        import struct
        for number in range(1,5):
            image=(STAGE/f'week-12-field-notes/n220/week-12-picks-{number}.png').read_bytes()
            self.assertEqual(image[:8],b'\x89PNG\r\n\x1a\n')
            self.assertEqual(struct.unpack('>II',image[16:24]),(1170,2500))

if __name__=='__main__':unittest.main(verbosity=2)
