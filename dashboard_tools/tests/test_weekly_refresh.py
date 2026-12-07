"""Source-reconciled refresh checks; baseline counts live in the original regression tests."""
import copy,json,os,sys,unittest
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo
ROOT=Path(os.environ['YK_DASHBOARD_WORKSPACE']).resolve();sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from build_dashboard import CURRENT
from build_nba_stats import from_game
from import_browser_evidence import period_bounds
class WeeklyRefreshTests(unittest.TestCase):
 @classmethod
 def setUpClass(cls):cls.d=json.loads((ROOT/'docs/data/dashboard.json').read_text())
 def test_roster_reconciles_to_approved_target(self):
  info=json.loads((CURRENT/'getLeagueInfo.json').read_text());raw=json.loads((CURRENT/'getTeamRosters.json').read_text())['rosters']
  roster=self.d['rosters_by_season']['2026-27']
  self.assertEqual(roster['meta']['league_id'],'noz9r7uxmphcb74p');self.assertEqual(info['seasonYear'],2026)
  self.assertEqual(len(raw),10)
  ids=['nba:'+r['id'] for t in raw.values() for r in t['rosterItems']]
  self.assertEqual(len(ids),len(set(ids)));self.assertEqual(set(ids),{p['player_id'] for p in roster['players']})
  self.assertEqual(roster['meta']['total_rostered'],len(ids))
 def test_every_completed_collected_game_reconciles_to_official_team_points(self):
  stats=self.d['nba_stats'];expected=set()
  for p in (ROOT/'private/nba_evidence').glob('scoreboard_*.json'):
   for event in json.loads(p.read_text()).get('events',[]):
    if event['status']['type']['completed'] and event.get('season',{}).get('type')==2:expected.add(str(event['id']))
  current=stats['seasons']['2026-27'];self.assertTrue(expected);self.assertEqual(set(current['games']),expected)
  for gid in current['games']:
   raw=json.loads((ROOT/f'private/nba_evidence/game_{gid}.json').read_text());rows=from_game(raw)
   for team in raw['header']['competitions'][0]['competitors']:
    self.assertEqual(sum(r['totals']['pts'] for r in rows if r['nba_team']==team['team']['abbreviation']),float(team['score']))
  self.assertEqual(current['through'],max(stats['game_sources'][g]['date'] for g in current['games']))
 def test_coach_decision_missing_minutes_only_skips_confirmed_nonparticipant(self):
  raw=json.loads((ROOT/'private/nba_evidence/game_401909095.json').read_text())
  before=from_game(raw);self.assertNotIn('Pacome Dadiet',[r['player_name'] for r in before])
  for mutate in ('active','reason','points'):
   changed=copy.deepcopy(raw)
   for team in changed['boxscore']['players']:
    block=team['statistics'][0]
    for athlete in block['athletes']:
     if athlete['athlete']['displayName']!='Pacome Dadiet':continue
     if mutate=='active':athlete['active']=True
     elif mutate=='reason':athlete['reason']='Unknown'
     else:athlete['stats'][block['labels'].index('PTS')]='1'
   with self.assertRaises(ValueError):from_game(changed)
 def test_completed_and_current_periods_obey_capture_date(self):
  for season,data in self.d['authenticated_evidence']['results'].items():
   day=datetime.fromisoformat(data['captured_at']).astimezone(ZoneInfo('America/New_York')).date()
   unique=set()
   for m in data['matchups']:
    self.assertLess(period_bounds(m['date_label'])[1],day)
    key=(m['period'],tuple(sorted([m['away_owner'],m['home_owner']])));self.assertNotIn(key,unique);unique.add(key)
   for period in data['periods_available']:
    games=[m for m in data['matchups'] if m['period']==period]
    self.assertEqual(len(games),5);self.assertEqual(len({o for m in games for o in [m['away_owner'],m['home_owner']]}),10)
  current=self.d['authenticated_evidence']['results']['2026-27'];day=datetime.fromisoformat(current['captured_at']).astimezone(ZoneInfo('America/New_York')).date()
  for m in self.d['authenticated_evidence']['current_matchups']:
   start,end=period_bounds(m['date_label']);self.assertLessEqual(start,day);self.assertGreaterEqual(end,day);self.assertIsNone(m['winner'])
 def test_official_standings_reconcile_including_completed_ties(self):
  for season, table in self.d['authenticated_evidence']['standings'].items():
   matches=self.d['authenticated_evidence']['results'][season]['matchups']
   for row in table['rows']:
    who=row['owner_real_name'];games=[m for m in matches if who in (m['away_owner'],m['home_owner'])]
    scored=lambda m: (m['away_score'],m['home_score']) if m['away_owner']==who else (m['home_score'],m['away_score'])
    scores=[scored(m) for m in games]
    point_games=games
    if table.get('points_basis')=='completed_plus_in_progress':
     self.assertEqual(season,'2026-27')
     point_games=games+[m for m in self.d['authenticated_evidence']['current_matchups'] if who in (m['away_owner'],m['home_owner'])]
    point_scores=[scored(m) for m in point_games]
    self.assertEqual(row['w'],sum(a>b for a,b in scores));self.assertEqual(row['l'],sum(a<b for a,b in scores));self.assertEqual(row['t'],sum(a==b for a,b in scores))
    self.assertEqual(row['pts'],sum(a for a,b in point_scores));self.assertEqual(row['points_against'],sum(b for a,b in point_scores))
 def test_transfer_ids_are_unique_and_every_source_row_is_accounted_for(self):
  import csv
  observations=self.d['recovered']['observations'];self.assertEqual(len(observations),len({r['id'] for r in observations}))
  expected=set()
  for p in (ROOT/'private/transaction_csv').glob('*.csv'):
   with p.open(encoding='utf-8-sig') as f:
    for line,r in enumerate(csv.DictReader(f),2):
     if r.get('Player') and r.get('Date (EST)'):expected.add((p.name,line))
  actual={(e['source'],e['row']) for r in observations for e in r['source_evidence']}
  self.assertEqual(expected,actual)
if __name__=='__main__':unittest.main()
