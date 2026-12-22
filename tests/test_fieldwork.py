import csv
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from sqlite3 import IntegrityError
from scripts import fieldwork as fw, benchmark as bm

CASE = Path(__file__).resolve().parents[1]/'examples/field-service'


class Company(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.folder = Path(tmp.name)
        self.path = self.folder/'case.db'
        self.db = fw.connect(self.path)
        self.addCleanup(self.db.close)
        self.r = fw.demo(self.db,CASE)

    def test_rollup(self):
        b = self.r['current']
        self.assertEqual((b['headcount'],b['fte100'],b['annual_cost']),(10,950,912500))
        self.assertEqual(b['family']['technician'],350)
        self.assertEqual(b['work']['training'],40)
        self.assertEqual(sum(b['work'].values()),950)

    def test_cohort(self):
        q = "SELECT region,sum(jobs),sum(late) FROM service WHERE version='current' GROUP BY region ORDER BY region"
        self.assertEqual(self.db.execute(q).fetchall(),[('East',8,5),('West',5,1)])
        q = "SELECT sum(jobs),sum(late) FROM service WHERE version='current' AND overridden=1"
        self.assertEqual(self.db.execute(q).fetchone(),(3,3))

    def test_branches(self):
        diff = fw.compare_versions(self.db,'current','unit')
        changed = {(x['kind'],x['id']) for x in diff['changes']}
        self.assertEqual(changed,{('staff','05'),('rights','east_route'),('rights','east_budget')})
        self.assertEqual(self.r['rule']['rights']['east_budget'],'Dispatch')
        self.assertEqual(self.r['hire']['rights']['east_route'],'Dispatch')
        self.assertEqual(self.r['unit']['spans']['03'],3)
        self.assertEqual(self.r['unit']['work'],self.r['current']['work'])

    def test_limits(self):
        self.assertFalse(self.r['unit']['violations'])
        self.assertEqual(len(self.r['split']['violations']),2)
        self.assertEqual(self.r['hire']['annual_cost'],952500)
        self.assertEqual(len(self.r['hire']['violations']),1)
        r = fw.branch(self.db,'unit','unsafe',dict(reason='test',rights={'safety':'East'}))
        self.assertEqual(r['violations'],['safety must stay with Ops'])

    def test_both_limits_change(self):
        m = fw.get(self.db,'split')[1]
        m['rules']['minimum_team']['Dispatch'] = 100
        self.assertEqual(len(fw.assess(m)['violations']),1)
        m['rules']['minimum_work']['training'] = 0
        self.assertEqual(fw.assess(m)['violations'],[])

    def test_invalid_changes(self):
        for delta in [dict(remove=['02']),dict(staff={'01':{'manager':'03'}}),
                      dict(work={'10':{'repair':100}}),dict(rights={'east_route':'Missing'}),
                      dict(staff={'05':{'cost':-1}}),dict(rules={}),dict(staff={'05':{'team':'Dispatch'}})]:
            with self.subTest(delta=delta),self.assertRaises(ValueError):
                fw.branch(self.db,'current','bad',dict(reason='test',**delta))
        self.assertEqual(self.db.execute('SELECT count(*) FROM versions').fetchone()[0],5)

    def test_persist(self):
        db = fw.connect(self.path)
        self.addCleanup(db.close)
        self.assertEqual(fw.get(db,'unit')[1]['staff']['05']['manager'],'03')
        with self.assertRaises(IntegrityError):
            fw.branch(db,'unit','current',dict(reason='test',remove=['10']))
        self.assertIn('10',fw.get(db,'current')[1]['staff'])

    def test_remove(self):
        x = fw.branch(self.db,'hire','reverse',dict(reason='cancel',remove=['11']))
        self.assertEqual(x,self.r['current'])

    def test_unmatched_and_duplicate(self):
        for name,row in [('work','X,repair,5'),('staff','01,Ops,,exec,100,1'),('jobs','01,East,1,1,1,10'),
                         ('aliases','A,02,typo')]:
            raw = self.folder/name
            shutil.copytree(CASE/'raw',raw)
            with (raw/(name+'.csv')).open('a') as f:
                f.write(row+'\n')
            with self.assertRaises(ValueError):
                fw.ingest(raw)

    def test_deck_matches_model(self):
        import re
        html = (CASE/'decision.html').read_text()
        table = re.findall(r'<table.*?>(.*?)</table>',html,re.S)[1]
        cells = [re.findall(r'<td[^>]*>(.*?)</td>',row)
                 for row in re.findall(r'<tr[^>]*>(.*?)</tr>',table,re.S)][1:]
        for column,version in enumerate(('current','rule','unit','split','hire'),1):
            s = self.r[version]
            expected = [f"{s['team']['Dispatch']/100:g}", f"{s['work']['training']/100:g}",
                        f"${s['annual_cost']:,}"] + [
                        'Yes' if s['rights'][k]=='East' else 'No' for k in ('east_route','east_budget')]
            self.assertEqual([r[column] for r in cells], expected)

    def test_non_service_company(self):
        raw = self.folder/'other'
        shutil.copytree(CASE/'raw',raw)
        (raw/'jobs.csv').unlink()
        model = fw.ingest(raw)
        self.assertEqual(fw.assess(model),self.r['current'])
        self.assertEqual(model['jobs'],{})

    def test_released_veto(self):
        r = fw.branch(self.db,'rule','written',fw.read_json(CASE/'options/written.json'))
        self.assertEqual(r['rights'],self.r['unit']['rights'])
        self.assertEqual(r['spans'],self.r['current']['spans'])
        self.assertEqual(r['violations'],[])

    def test_scoring_controls(self):
        left,right,trial = [self.folder/x for x in ('left','right','trial')]
        bm.prepare(self.folder/'prompts')
        left.mkdir()
        right.mkdir()
        for k,*_ in bm.CASES:
            for d in [left,right]:
                (d/(k+'.md')).write_text(d.name)
        bm.blind(trial,left,right,71)
        path = trial/'review/ratings.csv'
        with self.assertRaises(ValueError):
            bm.score(trial,path)
        with path.open() as f:
            rows = list(csv.reader(f))
        for row in rows[1:]:
            side = (trial/'review'/(row[0]+'-'+row[1]+'.md')).read_text().strip()
            row[2:] = ['1','1',str(int(side=='left')),str(int(row[0]=='power' and side=='left')),'control']
        with path.open('w') as f:
            csv.writer(f).writerows(rows)
        r = bm.score(trial,path)
        self.assertEqual((r['left'],r['right'],r['points']), (len(bm.CASES)-1,1,dict(left=3*(len(bm.CASES)-1),right=2*len(bm.CASES))))
        self.assertEqual(r['fatal']['left'],['power'])
        with path.open('a') as f:
            csv.writer(f).writerow(rows[1])
        with self.assertRaises(ValueError):
            bm.score(trial,path)
