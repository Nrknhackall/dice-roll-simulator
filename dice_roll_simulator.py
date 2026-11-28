"""Parse and simulate bounded tabletop dice expressions."""
from __future__ import annotations
import argparse
import json
import random
import re

EXPR=re.compile(r"^(\d+)\s*[dD]\s*(\d+)(?:\s*([+-])\s*(\d+))?$")
MAX_DICE=1000
MAX_SIDES=1_000_000
MAX_MODIFIER=100_000

def parse(expression:str)->tuple[int,int,int]:
    match=EXPR.fullmatch(expression.strip())
    if not match: raise ValueError("use NdM, NdM+K, or NdM-K notation")
    count,sides=int(match.group(1)),int(match.group(2)); sign=match.group(3); mod=int(match.group(4) or 0)*( -1 if sign=="-" else 1)
    if not 1<=count<=MAX_DICE: raise ValueError(f"dice count must be between 1 and {MAX_DICE}")
    if not 1<=sides<=MAX_SIDES: raise ValueError(f"sides must be between 1 and {MAX_SIDES}")
    if abs(mod)>MAX_MODIFIER: raise ValueError(f"modifier must be between -{MAX_MODIFIER} and {MAX_MODIFIER}")
    return count,sides,mod

def roll(expression:str,rng=None)->dict:
    count,sides,modifier=parse(expression); source=rng or random.SystemRandom()
    values=[source.randint(1,sides) for _ in range(count)]
    return {"expression":expression.strip(),"rolls":values,"modifier":modifier,"total":sum(values)+modifier}

def main():
    parser=argparse.ArgumentParser(description="Roll a bounded NdM±K tabletop dice expression.")
    parser.add_argument("expression"); args=parser.parse_args()
    try: result=roll(args.expression)
    except ValueError as exc: print(json.dumps({"ok":False,"error":str(exc)})); return 2
    print(json.dumps({"ok":True,**result},indent=2)); return 0

if __name__=="__main__": raise SystemExit(main())
