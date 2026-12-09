#!/usr/bin/env python3
"""cosmic_esum_thickness.py -- how well the summed arm energy separates cosmic muons from X17 pairs, against the
thickness of the back plate (trigger_scint/TRIGGER_OPTIONS.md §8.8, 2026-12-09).

    LNL_SEL=<dir with sel_v3 tables> ~/PycharmProjects/nTof_x17/.venv/bin/python lnl/sim/cosmic_esum_thickness.py

Inputs: the LNL Geant4 tables L4_cosmic[_bigP]_sel.npz and L1_X17_m16.8[_bigP]_sel.npz (sel_v3, per-arm layer energies;
fetch with lnl/sim/fetch_sel.sh, ~0.5 GB).  bigP = 75 x 75 x 5 cm plates, no LS, 20 SiPM bars.
Arm energy = SiPM + plastic.  For other thicknesses the MUON plastic deposit is scaled by T/5 (a muon's deposit goes
with its path); the X17 energies are kept at their 5 cm values (conservative above 5 cm; the T = 2 cm X17 row is
crude).  Response: E(1 + c N) + a sqrt(E) N' per arm.  Rows are two-arm events before the MM pointing and TOF vetoes.
"""
import os
from pathlib import Path
import numpy as np

D = Path(os.environ.get("LNL_SEL", Path(__file__).resolve().parent / "sel_v3"))
MU = 60.0 / (300.0 * 300.0)              # s of live time per generated muon (as lnl_geant.MU_LIVE_S)
rng = np.random.default_rng(3)


def ld(f):
    z = np.load(D / f, allow_pickle=True)
    return {k: z[k] for k in ("E1", "E2", "E_plast_a", "E_sipm_a", "cnt_n_generated")}


def resp(E, a, cc):
    return E * (1 + cc * rng.normal(size=E.shape)) + a * np.sqrt(np.clip(E, 0, None)) * rng.normal(size=E.shape)


def as_simulated():
    for hw in ("bigP", None):
        suf = f"_{hw}" if hw else ""
        c, x = ld(f"L4_cosmic{suf}_sel.npz"), ld(f"L1_X17_m16.8{suf}_sel.npz")
        days = c["cnt_n_generated"] * MU / 86400
        print(f"\n== {'big plates 75x75x5' if hw else 'as built (2 cm + LS)'}: two-arm cosmics/day {len(c['E1'])/days:.0f}")
        for nm, z in (("X17", x), ("cosmic", c)):
            print(f"  {nm:6s} Esum pct 5/16/50/84/95: {np.round(np.percentile(z['E1'] + z['E2'], [5, 16, 50, 84, 95]), 1)}")


def thickness_scan():
    c, x = ld("L4_cosmic_bigP_sel.npz"), ld("L1_X17_m16.8_bigP_sel.npz")
    days = c["cnt_n_generated"] * MU / 86400
    for T in (2, 5, 6, 8):
        for name, a, cc in (("ideal", 0, 0), ("calibrated a=0.20 c=5%", 0.20, 0.05), ("poor a=0.35 c=15%", 0.35, 0.15)):
            ec = c["E_sipm_a"] + c["E_plast_a"] * T / 5
            ex = x["E_sipm_a"] + x["E_plast_a"] * (T / 5 if T < 5 else 1)
            Ec, Ex = resp(ec, a, cc).sum(1), resp(ex, a, cc).sum(1)
            out = []
            for lo, hi in ((13, 17), (14, 19)):
                fx, fc = np.mean((Ex > lo) & (Ex < hi)), np.mean((Ec > lo) & (Ec < hi))
                out.append(f"{lo}-{hi}: X17 {fx*100:4.1f} %, cosmics {fc*100:5.2f} % ({fc*len(Ec)/days:6.0f}/d)")
            print(f"T={T} cm {name:24s} cosmic median {np.median(Ec):5.1f} | " + " | ".join(out))


if __name__ == "__main__":
    as_simulated()
    thickness_scan()
