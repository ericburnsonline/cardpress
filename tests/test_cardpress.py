import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace

import cardpress as cp


ROOT = Path(__file__).resolve().parents[1]


class CardPressTests(unittest.TestCase):
    def setUp(self):
        self.cats = cp.load_categories(ROOT / 'categories.example.yaml')
        self.cards = cp.parse_deck(ROOT / 'examples/sample.md', self.cats)

    def test_parse(self):
        self.assertEqual(len(self.cards), 5)
        self.assertEqual(self.cards[1].id, 'ELE-001')
        self.assertEqual(len(self.cards[1].answer), 4)

    def test_slots(self):
        for n in (4, 5):
            ss = cp.slots(n)
            self.assertEqual(len(ss), n)
            for s in ss:
                self.assertEqual(sorted((s.w, s.h)), [216, 360])
                self.assertGreaterEqual(s.x, 0)
                self.assertLessEqual(s.x + s.w, cp.W)
                self.assertGreaterEqual(s.y, 0)
                self.assertLessEqual(s.y + s.h, cp.H)
                self.assertEqual(s.back().back(), s)
            for i, s in enumerate(ss):
                for t in ss[i + 1:]:
                    self.assertTrue(
                        s.x + s.w <= t.x or t.x + t.w <= s.x
                        or s.y + s.h <= t.y or t.y + t.h <= s.y
                    )

    def test_grouped(self):
        groups = list(cp.batches(self.cards, self.cats, 5, True))
        self.assertEqual(len(groups), 4)
        self.assertTrue(all(len({c.prefix for c in g}) == 1 for g in groups))
        self.assertEqual([c.id for c in groups[1]], ['ELE-001', 'ELE-002'])

    def test_missing_config(self):
        with TemporaryDirectory() as tmp:
            with self.assertRaisesRegex(ValueError, 'Copy categories.example.yaml'):
                cp.load_categories(Path(tmp) / 'categories.yaml')

    def test_duplicate(self):
        with TemporaryDirectory() as tmp:
            p = Path(tmp) / 'duplicate.md'
            t = (ROOT / 'examples/sample.md').read_text(encoding='utf-8')
            p.write_text(t + '\n---\n' + t, encoding='utf-8')
            with self.assertRaisesRegex(ValueError, 'Duplicate'):
                cp.parse_deck(p, self.cats)

    def test_pdf(self):
        with TemporaryDirectory() as tmp:
            args = SimpleNamespace(
                layout=5,
                group_by_category=False,
                indicator='color',
                crop_marks='ticks',
                back_x=0,
                back_y=0,
            )
            p = Path(tmp) / 'out.pdf'
            self.assertEqual(cp.make_pdf(p, self.cards, self.cats, args), 1)
            self.assertTrue(p.read_bytes().startswith(b'%PDF'))
            args.group_by_category = True
            self.assertEqual(cp.make_pdf(p, self.cards, self.cats, args), 4)
            args.layout = 4
            args.group_by_category = False
            self.assertEqual(cp.make_pdf(p, self.cards, self.cats, args), 2)


if __name__ == '__main__':
    unittest.main()
