import copy,json,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_nba_stats import from_game
class ReviewedExclusionTests(unittest.TestCase):
 def setUp(self):self.raw=json.loads((Path(__file__).parent/'fixtures/nba_401909324.json').read_text())
 def test_exact_official_report_exclusion(self):
  rows=from_game(self.raw);self.assertEqual(len(rows),21);self.assertNotIn('Nique Clifford',[x['player_name'] for x in rows])
  self.assertEqual(sum(x['totals']['pts'] for x in rows if x['nba_team']=='SAC'),110)
  self.assertEqual(sum(x['totals']['pts'] for x in rows if x['nba_team']=='GS'),129)
 def test_changed_placeholder_and_other_game_still_fail(self):
  for field in ['game','active','points','minutes','name','participants','score']:
   raw=copy.deepcopy(self.raw);team=raw['boxscore']['players'][0];a=next(a for a in team['statistics'][0]['athletes'] if a['athlete']['displayName']=='Nique Clifford')
   if field=='game':raw['header']['id']='another-game'
   if field=='active':a['active']=True
   if field=='points':a['stats'][1]='1'
   if field=='minutes':a['stats'][0]='1'
   if field=='name':a['athlete']['displayName']='Another Player'
   if field=='participants':team['statistics'][0]['athletes'][0]['athlete']['displayName']='Another Participant'
   if field=='score':raw['header']['competitions'][0]['competitors'][0]['score']='999'
   with self.subTest(field=field),self.assertRaises(ValueError):from_game(raw)
