"""Versioned local OD model. Run from the skill root with python3 scripts/fieldwork.py --help."""
import argparse
import csv
import json
import sqlite3
from collections import Counter
from datetime import date
from pathlib import Path
try:
    from .compare import unique, require, fields, label
except ImportError:
    from compare import unique, require, fields, label

SCHEMA = {
    'staff': 'person team manager family fte100 cost',
    'work': 'worker work units',
    'aliases': 'worker person basis',
    'rights': 'choice team source',
    'jobs': 'job region eligible ready override elapsed'
}


def read_json(path):
    return json.loads(Path(path).read_text(encoding='utf-8'), object_pairs_hook=unique)


def rows(folder, name):
    with (folder / (name + '.csv')).open(encoding='utf-8-sig', newline='') as f:
        reader = csv.DictReader(f)
        require(reader.fieldnames == SCHEMA[name].split(), f'{name}: unexpected columns')
        for i, row in enumerate(reader, 2):
            require(None not in row and all(label(v) or (name == 'staff' and k == 'manager'
                    and v == '') for k,v in row.items()), f'{name}:{i} missing or padded field')
            yield row


def add(table, key, value):
    require(key not in table, f'duplicate ID: {key}')
    table[key] = value


def number(n, minimum=0):
    require(type(n) is int and n >= minimum, f'invalid integer: {n}')
    return n


def ingest(folder):
    folder = Path(folder)
    staff, aliases, work, rights, jobs = {}, {}, {}, {}, {}
    for r in rows(folder, 'staff'):
        for key in ('fte100', 'cost'):
            r[key] = int(r[key])
        add(staff, r.pop('person'), r)
    for r in rows(folder, 'aliases'):
        require(r['person'] in staff, 'unknown person in crosswalk')
        add(aliases, r['worker'], r)
    for r in rows(folder, 'work'):
        require(r['worker'] in aliases, 'unmatched worker ' + r['worker'])
        pid = aliases[r['worker']]['person']
        add(work.setdefault(pid, {}), r['work'], int(r['units']))
    for r in rows(folder, 'rights'):
        add(rights, r.pop('choice'), r)
    for r in (rows(folder, 'jobs') if (folder/'jobs.csv').exists() else []):
        for k in ('eligible','ready','override','elapsed'):
            r[k] = number(int(r[k]))
            require(k == 'elapsed' or r[k] <= 1, f'nonbinary {k}')
        add(jobs, r.pop('job'), r)
    require(staff and rights, 'empty input')
    require(jobs or not (folder/'jobs.csv').exists(), 'empty job register')
    return dict(staff=staff, aliases=aliases, work=work, rights=rights, jobs=jobs,
                rules=read_json(folder / 'rules.json'))


def assess(model):
    staff, work, rights, rules = (model[k] for k in ('staff','work','rights','rules'))
    fields(rules, ['minimum_work','minimum_team','locked','max_cost','max_span'])
    require(set(staff) == set(work), 'work roster mismatch')
    team, effort, spans, family = Counter(), Counter(), Counter(), Counter()
    cost = 0
    depth = {}
    for pid, person in staff.items():
        fields(person, ['team','manager','family','fte100','cost'])
        require(all(label(x) for x in (pid,person['team'],person['family'])), 'blank ID')
        require(person['manager'] == '' or label(person['manager']), 'bad manager ID')
        fte = number(person['fte100'],1)
        require(fte <= 100, 'FTE above 1')
        team[person['team']] += fte
        family[person['family']] += fte
        cost += number(person['cost'])
        if person['manager']:
            spans[person['manager']] += 1
        key, seen = pid, set()
        while key:
            require(key in staff and key not in seen, 'unknown manager or cycle ' + key)
            seen.add(key)
            key = staff[key]['manager']
        depth[pid] = len(seen)
        require(isinstance(work[pid],dict) and all(label(x) for x in work[pid]), 'invalid work')
        require(sum(number(v,1) for v in work[pid].values()) == fte, 'allocation mismatch ' + pid)
        effort.update(work[pid])
    require(sum(v == 1 for v in depth.values()) == 1, 'expected one in-scope root')
    decisions = {k:r['team'] for k,r in rights.items()}
    require(all(t in team for t in decisions.values()), 'unknown deciding team')
    failures = []
    for key, values in [('minimum_work',effort),('minimum_team',team)]:
        for k, limit in rules[key].items():
            require(label(k), 'invalid constraint name')
            values.setdefault(k,0)
            if values[k] < number(limit):
                failures.append(f'{key} {k}: {values[k]} < {limit}')
    for k,t in rules['locked'].items():
        require(k in decisions and label(t), 'bad protected right')
        if decisions[k] != t:
            failures.append(f'{k} must stay with {t}')
    for k,n in [('max_cost',cost),('max_span',max(spans.values(),default=0))]:
        if n > number(rules[k]):
            failures.append(f'{k}: {n} > {rules[k]}')
    return dict(headcount=len(staff), fte100=sum(team.values()), annual_cost=cost,
                layers=max(depth.values()), spans=dict(spans), team=dict(team), work=dict(effort),
                family=dict(family), rights=decisions, violations=failures)


def connect(path):
    db = sqlite3.connect(path)
    db.execute('PRAGMA foreign_keys=ON')
    db.executescript("""
    CREATE TABLE IF NOT EXISTS versions(
      id TEXT PRIMARY KEY, parent TEXT REFERENCES versions(id), as_of TEXT NOT NULL,
      reason TEXT NOT NULL, delta TEXT NOT NULL, snapshot TEXT NOT NULL, summary TEXT NOT NULL);
    CREATE TABLE IF NOT EXISTS records(
      version TEXT REFERENCES versions(id), kind TEXT, object_id TEXT, payload TEXT,
      PRIMARY KEY(version,kind,object_id));
    CREATE VIEW IF NOT EXISTS service AS
      SELECT version, json_extract(payload,'$.region') AS region,
       json_extract(payload,'$.ready') AS ready, json_extract(payload,'$.override') AS overridden,
       COUNT(*) AS jobs, SUM(json_extract(payload,'$.elapsed')>24) AS late
      FROM records WHERE kind='jobs' AND json_extract(payload,'$.eligible')=1
      GROUP BY version,region,ready,overridden;
    """)
    return db


def save(db, name, parent, when, reason, delta, model):
    require(label(name) and label(reason), 'version and reason required')
    date.fromisoformat(when)
    summary = assess(model)
    with db:
        db.execute('INSERT INTO versions VALUES(?,?,?,?,?,?,?)',
                   (name,parent,when,reason,json.dumps(delta),json.dumps(model),json.dumps(summary)))
        db.executemany('INSERT INTO records VALUES(?,?,?,?)',
                       ((name,k,i,json.dumps(v)) for k,table in model.items() for i,v in table.items()))
    return summary


def get(db, name):
    r = db.execute('SELECT as_of,snapshot FROM versions WHERE id=?',(name,)).fetchone()
    require(r is not None, 'unknown version ' + name)
    return r[0],json.loads(r[1])


def branch(db, parent, name, patch):
    when, m = get(db,parent)
    original = json.dumps(m,sort_keys=True)
    fields(patch,['reason'],['staff','rights','work','add','remove'])
    for kind in ('staff','rights','work','add'):
        require(isinstance(patch.get(kind,{}),dict), 'expected mapping: '+kind)
    removed = patch.get('remove',[])
    require(isinstance(removed,list) and all(label(x) for x in removed), 'expected removal list')
    for pid in removed:
        require(pid in m['staff'] and pid not in patch.get('add',{}), 'bad removal')
        del m['staff'][pid], m['work'][pid]
        m['aliases'] = {k:v for k,v in m['aliases'].items() if v['person'] != pid}
    for pid,r in patch.get('add',{}).items():
        add(m['staff'],pid,r)
    for pid,r in patch.get('staff',{}).items():
        require(pid in m['staff'] and pid not in patch.get('add',{}), 'unknown or new staff ID')
        fields(r,[],['team','manager','family','fte100','cost'])
        m['staff'][pid].update(r)
    m['work'].update(patch.get('work',{}))
    for k,v in patch.get('rights',{}).items():
        require(k in m['rights'], 'unknown right')
        if m['rights'][k]['team'] != v:
            m['rights'][k] = dict(team=v,source='proposal '+name)
    require(original != json.dumps(m,sort_keys=True), 'empty change')
    return save(db,name,parent,when,patch['reason'],patch,m)


def compare_versions(db, start, end):
    a, b = get(db,start), get(db,end)
    changes = []
    for k in a[1]:
        for i in sorted(a[1][k].keys() | b[1][k].keys()):
            old, new = a[1][k].get(i), b[1][k].get(i)
            if old != new:
                changes.append(dict(kind=k,id=i,before=old,after=new))
    return dict(dates=[a[0],b[0]],changes=changes,baseline=assess(a[1]),option=assess(b[1]))


def demo(db, folder):
    folder = Path(folder)
    results = {'current': save(db,'current',None,'2026-04-30','April register',{},ingest(folder/'raw'))}
    for parent,name in [('current','rule'),('rule','unit'),('unit','split'),('current','hire')]:
        results[name] = branch(db,parent,name,read_json(folder/'options'/(name+'.json')))
    return results


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('database')
    subs = cli.add_subparsers(dest='job',required=True)
    for cmd,params in [('load','name date folder'),('branch','parent name patch'),
                       ('diff','parent name'),('show','name'),('demo','folder'),('list','')]:
        parser = subs.add_parser(cmd)
        for p in params.split():
            parser.add_argument(p)
    a = cli.parse_args()
    try:
        db = connect(a.database)
        if a.job == 'load':
            result = save(db,a.name,None,a.date,str(a.folder),{},ingest(a.folder))
        elif a.job == 'branch':
            result = branch(db,a.parent,a.name,read_json(a.patch))
        elif a.job == 'diff':
            result = compare_versions(db,a.parent,a.name)
        elif a.job == 'demo':
            result = demo(db,a.folder)
        elif a.job == 'show':
            date_, model = get(db,a.name)
            result = dict(as_of=date_,summary=assess(model),service=[
                dict(zip(['region','ready','override','jobs','late'],r))
                for r in db.execute('SELECT region,ready,overridden,jobs,late FROM service WHERE version=? ORDER BY 1,2,3',(a.name,))])
        else:
            result = db.execute('SELECT id,parent,as_of,reason FROM versions ORDER BY rowid').fetchall()
        print(json.dumps(result,indent=2,sort_keys=True))
    except (ValueError,KeyError,TypeError,AttributeError,sqlite3.Error,OSError,csv.Error) as e:
        cli.error(str(e))


if __name__ == '__main__':
    main()
