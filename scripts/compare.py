"""Compare fixed-roster organizational scenarios. Standard library, Python 3.9+."""
import argparse
import json
from collections import Counter
from copy import deepcopy
from datetime import date
from pathlib import Path


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, f"duplicate key: {key}")
        result[key] = value
    return result


def label(value):
    return isinstance(value, str) and value.strip() == value and bool(value)


def fields(obj, required, optional=()):
    require(isinstance(obj, dict) and set(required) <= set(obj)
            and set(obj) <= set(required) | set(optional),
            f"expected {required}, optional {optional}")


def mapping(obj, name):
    require(isinstance(obj, dict) and obj and all(map(label, obj)), f"invalid {name}")


def summarize(people, rights):
    spans, teams, allocations = Counter(), Counter(), Counter()
    layers = {}
    costs = []
    for pid, row in people.items():
        fields(row, ['team', 'manager', 'work', 'cost', 'source'])
        require(label(row['team']) and label(row['source']), f"invalid team/source: {pid}")
        cost = row['cost']
        require(cost is None or (type(cost) is int and cost >= 0), f"invalid cost: {pid}")
        costs.append(cost)
        teams[row['team']] += 1
        work = row['work']
        mapping(work, 'work')
        require(all(type(v) is int and v > 0 for v in work.values())
                and sum(work.values()) == 100, f"allocation must total 100: {pid}")
        allocations.update(work)
        chain = []
        node = pid
        while node is not None and node not in layers:
            require(node in people, f"unknown manager: {node}")
            require(node not in chain, f"reporting cycle: {node}")
            chain.append(node)
            node = people[node]['manager']
        depth = layers.get(node, 0)
        for item in reversed(chain):
            depth += 1
            layers[item] = depth
        if row['manager'] is not None:
            spans[row['manager']] += 1
    for rid, row in rights.items():
        fields(row, ['decides', 'source'])
        require(label(row['source']) and row['decides'] in teams, f"invalid right: {rid}")
    return dict(headcount=len(people), by_team=dict(teams), direct_reports=dict(spans),
                layers=max(layers.values()), roots=sorted(k for k,v in layers.items() if v == 1),
                work_fte={k: v / 100 for k,v in allocations.items()},
                annual_cost=None if None in costs else sum(costs),
                missing_costs=costs.count(None),
                decides={k: v['decides'] for k,v in rights.items()})


def compare(data):
    fields(data, ['as_of', 'currency', 'people', 'rights', 'options'])
    date.fromisoformat(data['as_of'])
    require(label(data['currency']), "missing currency")
    for key in ('people', 'rights', 'options'):
        mapping(data[key], key)
    base = summarize(data['people'], data['rights'])
    results = {}
    for name, option in data['options'].items():
        fields(option, ['proposal'], ['people', 'rights'])
        require(label(option['proposal']), f"missing proposal: {name}")
        people, rights = deepcopy(data['people']), deepcopy(data['rights'])
        changes = []
        for kind, table, allowed in [('people', people, ('team','manager','work')),
                                     ('rights', rights, ('decides',))]:
            patches = option.get(kind, {})
            require(isinstance(patches, dict), f"invalid patches: {name}")
            for key, patch in patches.items():
                require(key in table, f"unknown {kind} ID: {key}")
                fields(patch, [], allowed)
                for field, value in patch.items():
                    old = table[key][field]
                    if old != value:
                        changes.append(dict(kind=kind, id=key, field=field, before=old,
                                            after=value, source=table[key]['source']))
                        table[key][field] = value
        require(changes, f"no modeled changes: {name}")
        results[name] = dict(proposal=option['proposal'], changes=changes,
                             summary=summarize(people, rights))
    return dict(as_of=data['as_of'], currency=data['currency'], baseline=base, options=results)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('model', type=Path)
    args = parser.parse_args()
    try:
        model = json.loads(args.model.read_text(encoding='utf-8'), object_pairs_hook=unique)
        print(json.dumps(compare(model), indent=2, sort_keys=True))
    except (OSError, TypeError, ValueError) as error:
        parser.error(str(error))
