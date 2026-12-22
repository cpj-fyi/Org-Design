import json
import re
import unittest
from copy import deepcopy
from pathlib import Path

from scripts.compare import compare, unique

ROOT = Path(__file__).resolve().parents[1]


class Comparison(unittest.TestCase):
    def setUp(self):
        self.model = json.loads((ROOT / 'examples/returns/model.json').read_text(),
                                object_pairs_hook=unique)

    def test_case(self):
        original = deepcopy(self.model)
        result = compare(self.model)
        self.assertEqual(original, self.model)
        base = result['baseline']
        a = result['options']['delegate']['summary']
        b = result['options']['embed']['summary']
        for row in (base, a, b):
            self.assertEqual((row['headcount'], row['annual_cost'], row['layers']),
                             (5, 500000, 3))
        self.assertEqual(base['work_fte'], a['work_fte'])
        self.assertEqual(a['work_fte']['audit'], 1.4)
        self.assertEqual(b['work_fte']['audit'], 1)
        self.assertEqual(b['work_fte']['returns'], 2.6)
        self.assertEqual(a['decides']['standard_refund'], 'Service')
        self.assertEqual(b['decides'], base['decides'])
        self.assertEqual(b['direct_reports'], {'p1': 2, 'p2': 2})
        self.assertEqual(b['by_team']['Service'], 3)

    def test_unknown_cost(self):
        self.model['people']['p1']['cost'] = None
        self.assertIsNone(compare(self.model)['baseline']['annual_cost'])

    def test_bad_changes(self):
        for problem in [{'manager':'p5'}, {'manager':'missing'}, {'work':{'a':90}},
                        {'work':{'a':110,'b':-10}}, {'cost':0}, {'typo':'team'}]:
            with self.subTest(problem=problem), self.assertRaises(ValueError):
                data = deepcopy(self.model)
                data['options']['embed']['people']['p5'] = problem
                compare(data)

    def test_orphan_right(self):
        self.model['options']['delegate']['rights']['standard_refund']['decides'] = 'Other'
        with self.assertRaises(ValueError):
            compare(self.model)

    def test_duplicate(self):
        with self.assertRaises(ValueError):
            json.loads('{"p1":1,"p1":2}', object_pairs_hook=unique)

    def test_links(self):
        for path in ROOT.rglob('*.md'):
            for link in re.findall(r'\]\(([^)#]+)', path.read_text()):
                if '://' not in link:
                    self.assertTrue((path.parent / link).is_file(), (path, link))


if __name__ == '__main__':
    unittest.main()
