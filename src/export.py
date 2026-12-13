# -*- coding: utf-8 -*-
"""Xuất data.py + syn.py thành JSON cho engine.js."""
import json, pathlib, sys
ROOT = pathlib.Path(__file__).parent; sys.path.insert(0, str(ROOT))
from data import DRUGS, TIM_MACH, TUONG_TAC
from syn import SYN, CO
from hdlich import HDLICH, PHA
from tdp import TDP
def data():
    syn = []
    for s in SYN:
        x = dict(s)
        x['them'] = [list(t) + ([None] if len(t) == 3 else []) for t in s['them']]
        syn.append(x)
    return dict(DRUGS=DRUGS, SYN=syn, CO=CO, TIM_MACH=TIM_MACH, TUONG_TAC={a+'|'+b: v for (a, b), v in TUONG_TAC.items()}, HDLICH=HDLICH, PHA=PHA, TDP=TDP)
if __name__ == '__main__':
    (ROOT/'data.json').write_text(json.dumps(data(), ensure_ascii=False))
    print('data.json ok')
