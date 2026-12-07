import copy,sys,unittest
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from import_browser_evidence import reconcile_standings
class StandingsReconciliationTests(unittest.TestCase):
 def setUp(self):
  self.rows=[dict(owner_real_name='A',team_name='A',w=1,l=0,t=0,pts=100,points_against=90),dict(owner_real_name='B',team_name='B',w=0,l=1,t=0,pts=90,points_against=100)]
  self.completed=[dict(away_owner='A',home_owner='B',away_score=100,home_score=90)]
  self.current=[dict(away_owner='A',home_owner='B',away_score=30,home_score=40)]
 def test_completed_basis_retained(self):self.assertEqual(reconcile_standings(self.rows,self.completed,self.current),'completed_periods')
 def test_current_points_do_not_become_wins(self):
  rows=copy.deepcopy(self.rows)
  for r,a,b in zip(rows,[30,40],[40,30]):r['pts']+=a;r['points_against']+=b
  self.assertEqual(reconcile_standings(rows,self.completed,self.current),'completed_plus_in_progress')
  rows[0]['l']=1
  with self.assertRaises(ValueError):reconcile_standings(rows,self.completed,self.current)
 def test_unexplained_or_mixed_points_fail(self):
  for n in [1,30]:
   rows=copy.deepcopy(self.rows);rows[0]['pts']+=n
   with self.assertRaises(ValueError):reconcile_standings(rows,self.completed,self.current)
