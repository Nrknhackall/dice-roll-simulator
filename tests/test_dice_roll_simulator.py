import random
import unittest
from dice_roll_simulator import MAX_DICE, parse, roll

class DiceTests(unittest.TestCase):
    def test_parse_plain(self): self.assertEqual(parse("2d6"),(2,6,0))
    def test_parse_positive_modifier(self): self.assertEqual(parse("1D20 + 4"),(1,20,4))
    def test_parse_negative_modifier(self): self.assertEqual(parse("3d8-2"),(3,8,-2))
    def test_seeded_roll_reproducible(self): self.assertEqual(roll("4d6+1",random.Random(7)),roll("4d6+1",random.Random(7)))
    def test_roll_bounds(self):
        r=roll("20d10-3",random.Random(2)); self.assertEqual(len(r["rolls"]),20); self.assertTrue(all(1<=x<=10 for x in r["rolls"]))
    def test_modifier_in_total(self):
        r=roll("1d1+5",random.Random(1)); self.assertEqual(r["total"],6)
    def test_zero_count_rejected(self):
        with self.assertRaises(ValueError): parse("0d6")
    def test_count_cap(self):
        with self.assertRaises(ValueError): parse(f"{MAX_DICE+1}d6")
    def test_zero_sides_rejected(self):
        with self.assertRaises(ValueError): parse("2d0")
    def test_invalid_syntax_rejected(self):
        for expression in ("2d6*3","d20","2d6+","2d6+1+2"):
            with self.subTest(expression=expression), self.assertRaises(ValueError): parse(expression)

if __name__=="__main__": unittest.main()
