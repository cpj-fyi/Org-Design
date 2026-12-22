"""Prepare a paired blind review. No API calls. Keep grading material out of model sessions."""
import argparse
import csv
import json
import random
from pathlib import Path

CASES = json.loads((Path(__file__).resolve().parents[1]/'evals/cases.json').read_text(encoding='utf8'))
HEADER = ['case','slot','check1','check2','check3','fatal','evidence']


def write(path, content):
    with path.open('x',encoding='utf8') as f:
        f.write(content)


def prepare(folder):
    folder.mkdir(parents=True,exist_ok=False)
    for key,prompt,*_ in CASES:
        write(folder/(key+'.txt'), prompt+'\nUse the org-design skill. Answer in under 350 words.\n')


def blind(folder, left, right, seed):
    if left.resolve() == right.resolve():
        raise ValueError('use distinct answer directories')
    pairs = {}
    rng = random.Random(seed)
    for key,*_ in CASES:
        sources = [left,right]
        rng.shuffle(sources)
        for slot,source in zip('AB',sources):
            answer = (source/(key+'.md')).read_text(encoding='utf8').strip()
            if not answer:
                raise ValueError('empty response '+key)
            pairs[key,slot] = ('left' if source == left else 'right',answer)
    folder.mkdir(parents=True,exist_ok=False)
    review = folder/'review'
    review.mkdir()
    with (review/'ratings.csv').open('x',newline='',encoding='utf8') as f:
        out = csv.writer(f)
        out.writerow(HEADER)
        for (key,slot),(side,answer) in pairs.items():
            write(review/(key+'-'+slot+'.md'),answer+'\n')
            out.writerow([key,slot,'','','','',''])
    write(folder/'key.json',json.dumps({k+'-'+s:v[0] for (k,s),v in pairs.items()}))


def score(folder, ratings):
    key = json.loads((folder/'key.json').read_text())
    results = {}
    with ratings.open(newline='',encoding='utf8') as f:
        rows = csv.reader(f)
        if next(rows,None) != HEADER:
            raise ValueError('unexpected rubric columns')
        for k,s,a,b,c,fatal,evidence in rows:
            name = k+'-'+s
            if name not in key or name in results or not evidence.strip():
                raise ValueError('unknown, repeated or unsupported rating '+name)
            if any(x not in ('0','1') for x in (a,b,c,fatal)):
                raise ValueError('binary ratings required')
            results[name] = dict(side=key[name],points=0 if int(fatal) else sum(map(int,[a,b,c])),
                                 fatal=int(fatal))
    if set(results) != set(key) or len(results) != len(CASES)*2:
        raise ValueError('incomplete review')
    report = dict(left=0,right=0,ties=0,points={'left':0,'right':0},fatal={'left':[],'right':[]},cases={})
    for k,*_ in CASES:
        pair = {}
        for s in 'AB':
            r = results[k+'-'+s]
            side = r['side']
            pair[side] = r['points']
            report['points'][side] += r['points']
            if r['fatal']:
                report['fatal'][side].append(k)
        report['cases'][k] = pair
        report['ties' if pair['left']==pair['right'] else max(pair,key=pair.get)] += 1
    return report


if __name__ == '__main__':
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument('command',choices=['prepare','blind','score'])
    cli.add_argument('folder',type=Path)
    cli.add_argument('inputs',type=Path,nargs='*')
    cli.add_argument('--seed',type=int,default=27)
    args = cli.parse_args()
    if len(args.inputs) != {'prepare':0,'blind':2,'score':1}[args.command]:
        cli.error('prepare requires no inputs, blind needs left and right, score needs ratings.csv')
    if args.command == 'prepare':
        prepare(args.folder)
    elif args.command == 'blind':
        blind(args.folder,*args.inputs,args.seed)
    else:
        print(json.dumps(score(args.folder,*args.inputs),indent=2))
