#!/usr/bin/env python3
"""plate_readout_7060.py -- a 70 x 60 x 2 cm plate read by 1, 2 or 4 PMTs: light, uniformity, timing (optics_toy
ray-trace) and cost (costs.py, in-house route, PMTs bought).  TRIGGER_OPTIONS.md §8.8 (2026-12-09).

    ~/PycharmProjects/nTof_x17/.venv/bin/python trigger_scint/plate_readout_7060.py   # ~10 min, prints the tables

PMTs on the 60 cm ends (fishtail guides), edges finished in-house (PVT_DIY / PS_DIY), emission at 3 depths.
Absolute pe/MeV are toy values, optimistic by ~1.5-2x: compare rows only.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
import numpy as np
import costs as C
import optics_toy as O

W, L, T = 600.0, 700.0, 20.0   # 60 cm wide ends (PMTs here), 70 cm long, 2 cm thick
rng = np.random.default_rng(7)
ALL = lambda P: np.ones(len(P), bool)

def layouts(pmt):
    dpc = O.PMTS[pmt][0]; a = np.pi * dpc**2 / 4
    g = lambda wid: min(1, a / (wid * T)) * O.GUIDE_T
    lo = lambda P: P[:, 0] < W / 2
    hi = lambda P: P[:, 0] >= W / 2
    return {
        "1 PMT, one 60 cm end (far end wrapped)": [(3, ALL, g(W))],
        "2 PMTs, both 60 cm ends": [(3, ALL, g(W)), (2, ALL, g(W))],
        "4 PMTs, 2 per 60 cm end (30 cm fishtails)": [(3, lo, g(W/2)), (3, hi, g(W/2)), (2, lo, g(W/2)), (2, hi, g(W/2))],
        "4 PMTs, one on each edge": [(3, ALL, g(W)), (2, ALL, g(W)), (1, ALL, g(L)), (0, ALL, g(L))],
    }

def evaluate(rd, pmt, mat, n_ph=3000, grid=(6, 7), z=(0.1, 0.5, 0.9)):
    _, ce, tts = O.PMTS[pmt]
    phot = O.PHOT_PER_MEV * mat["yield_rel"]
    pe, s5, offs = [], [], []
    for x in (np.arange(grid[0]) + .5) * W / grid[0]:
        for y in (np.arange(grid[1]) + .5) * L / grid[1]:
            res = [np.zeros(0) for _ in rd]
            for zf in z:
                rz = O.trace((W, L, T), (x, y, T*zf), n_ph, [(f, t) for f, t, _ in rd], rng,
                             att_mm=mat["att_mm"], r_tir=mat["r_tir"])
                res = [np.concatenate([a, b]) for a, b in zip(res, rz)]
            eff = [len(r) / (n_ph*len(z)) * g * O.QE * ce for r, (_, _, g) in zip(res, rd)]
            pe.append(sum(eff) * phot)
            s5.append(O.time_sigma(res, eff, 5.0, tts, rng, "edge", W*O.GUIDE_DISP*O.N_IDX/O.C_MM_NS, phot=phot))
    pe = np.array(pe)
    return pe.mean(), pe.std()/pe.mean(), pe.min()/pe.max(), np.nanmean(s5)

for matname in ("PVT_DIY", "PS_DIY"):
    for pmt in ('2"', '3"'):
        for name, rd in layouts(pmt).items():
            m, rms, mm, s = evaluate(rd, pmt, O.MATERIALS[matname])
            print(f"{matname:7s} {pmt:3s} {name:45s} {m:5.0f} pe/MeV  xy {rms*100:4.1f}%  min/max {mm:.2f}  sig_t(5MeV) {s*1e3:4.0f} ps", flush=True)


# ---------------------------------------------------------------- cost (central and range), four arms
W, L, T = 60, 70, 2
tubes = {"economy 2\"": C.PMT_ECON, "fast 2\"": C.PMT['2"'], "3\"": C.PMT['3"']}
for n in (1, 2, 4):
    base = [C.piece_cost_diy(W, L, T, n_pmt=n, pmt=None, k=k) for k in range(3)]
    print(f"n={n}: plate w/o PMTs per plate", [round(b['total']) for b in base],
          "parts(central)", {k: round(v) for k, v in base[1].items()})
    for name, p in tubes.items():
        per = [base[k]['total'] + n * p[k] for k in range(3)]
        print(f"   {name:11s} per plate {[round(x) for x in per]}  4 arms {[round(4*x/1e3,1) for x in per]} k")
