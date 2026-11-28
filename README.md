# Dice Roll Simulator

Roll tabletop expressions such as `2d6`, `1d20+4`, or `3d8-2`. The CLI returns each die and the modified total as JSON. Uses Python's system random source by default; tests inject a seeded generator for repeatable fixtures.

```powershell
py -3.12 .\dice_roll_simulator.py "2d6+3"
py -3.12 -m unittest discover -s tests -v
```

Bounds: 1–1,000 dice, 1–1,000,000 sides, and a modifier from −100,000 to 100,000. This is a tabletop utility, not a gambling service.
