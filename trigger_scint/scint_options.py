#!/usr/bin/env python3
"""scint_options.py -- the scintillator stack behind the SiPM wall: options, performance and cost (2026-12-09).

    ~/PycharmProjects/nTof_x17/.venv/bin/python trigger_scint/scint_options.py [--quick]
        -> out/scint_options.csv, _scan.csv, _resolution.csv, _gamma.csv, _cost.csv,
           out/figures/scint_options.png (+ .csv);  --post: cost table and figure only

Written for trigger_scint/SCINT_OPTIONS.md.  Three parts, all for the LNL kinematics (18.15 MeV pairs).

1. LEPTONS (Geant4 library, re-used).  Run T1 (MX17_Full_Geant `trigger_plastics`, 1M X17 pairs) recorded, for each
   lepton, the energy deposited in a 78 x 120 x 10 cm PVT slab behind the SiPM wall inside every centred sub-slab
   |u| < W/2, |v| < L/2, depth < T (trig_reduce.py).  The cumulative deposit against depth C(t) is therefore a Geant4
   depth profile with scattering, bremsstrahlung and backscatter.  A stack of layers is cut out of it in PVT-equivalent
   depth (electron density: LAB 0.869, acrylic 1.158 of PVT per cm):
       dead front wall d0 | active layer A1 | dead gap g | active back layer A2
       E_A1 = C(d0 + A1) - C(d0),  E_A2 = C(d0 + A1 + g + A2) - C(d0 + A1 + g).
   T1 is the 3He case (20.6 MeV).  For LNL every lepton of an LNL Geant4 pair (sel_v3: X17 16.8, E1 18.15, E1 15.1;
   opposite arms) takes the depth profile of a T1 lepton of the same kinetic energy (+-0.25 MeV).  The front material
   is then that of the ILL cell, not of the LNL target; `validate()` compares with the LNL Geant4 5 cm plates.
   Seams between bars: a straight-line estimate (see `seam_loss`), rough.
2. COSMIC MUONS (straight lines).  cos^2 zenith flux through two opposite arms; path length in every layer;
   2.0 MeV/cm of PVT-equivalent with a 12 % spread.  Showers, stopping muons and knock-on electrons are not there.
   `validate()` compares with the Geant4 run L4 (75 x 75 x 5 cm plates).
3. GAMMAS: gamma_toy.run() for each option's box (PVT-equivalent depth), photons from the target.

FIGURE OF MERIT (a scaling estimate, statistics only).  Horizontal pair, pointing cut, 125-160 deg, no E_sum cut,
pairs per day from lnl_x17 sim2arm/TWO_ARM_STUDY.md section 2 (as-built trigger): X17 22; pairs at 18.15 MeV 701
(E1 443 + M1 80 + 14 % of the external conversions); pairs at 15.1 MeV 1966 (847 + 86 %); cosmics ~105.
For each option the E_sum window is chosen to minimise  days ~ B / S^2,
    S = 22 eps_X,   B = 701 eps_18 + 1966 eps_15 + N_cos f_cos,
with the efficiencies counted over pairs whose two leptons cross the Micromegas active areas.  N_cos is taken per
unit of 18.15 MeV pairs and x1.5 for a wall-only trigger (Geant4 R11: cosmics grow faster than the pairs).
"""
from __future__ import annotations

import csv
import glob
import os
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
OUT = HERE / "out"
WORK = Path(os.environ.get("WORK_DATA", "/media/ucla/work")) / "x17_facility_search"
T1_DIR = Path(os.environ.get("TRIG_T1", WORK / "trig_T1" / "G1_X17"))      # EOS: ill/trig/T1/G1_X17/parts
SEL_DIR = Path(os.environ.get("LNL_SEL", WORK / "sel_v3"))                   # lnl/sim/fetch_sel.sh
COS_DIR = Path(os.environ.get("LNL_SEL_COSMIC", WORK / "lnl_sel_v3"))

F_LAB, F_ACR = 0.869, 1.158            # electron density relative to PVT, per cm
T_GRID = np.array([0, 1, 2, 3, 4, 5, 6, 8, 10], float)
W_CM = [30, 40, 50, 60, 70, 78]
L_CM = [30, 40, 50, 60, 70, 80, 100, 120]
WALL_THR = 0.35                         # MeV, the wall-only PAIR threshold (daq_trigger/PLAN.md 3.4)
RES_A, RES_C = 0.20, 0.05               # "calibrated" response: a sqrt(E) (+) c E per arm (lnl_calo)
ANCHOR = dict(S=22.0, b18=701.0, b15=1966.0, cos=105.0)
FACE_REAL = 58.0                        # cm, the planned face behind the wall (lnl_x17 test_items, 2" PMTs)
DW_MM = 195.0                           # drift-gas entry -> slab face, for the lepton's lateral angle


# ------------------------------------------------------------------------------------------------ options
# face (W, L) is the T1 sub-slab used.  T1 has the long ILL cell as its source (sigma 43 mm along the beam) and its slab
# sits at ~41 cm, so its 70 x 70 cm sub-slab is the stand-in for "a face that covers the shadow of the SiPM wall", which
# is what the planned 58 x 58 cm face does for the point-like LNL source (lnl_x17 LIQUID_CELLS.md section 3).
# Depths in cm of the real material.
def opt(key, name, face, d0, A1, g=0.0, A2=0.0, seams=None, trig="wall", note=""):
    return dict(key=key, name=name, face=face, d0=d0, A1=A1, g=g, A2=A2, seams=seams, trig=trig, note=note)


OPTIONS = [
    opt("plast2", "4 small plastics 2 x 2 (40 x 60 x 2 cm), as budgeted", (40, 60), 0.0, 2.0),
    opt("plate2", "one 70 x 60 x 2 cm PVT plate", (70, 60), 0.0, 2.0),
    opt("lab2", "thin LAB cell 2 cm, 3 mm window", (70, 70), 0.3 * F_ACR, 2.0 * F_LAB),
    opt("lab5", "LAB 5 cm, 3 mm window (four arms from 70 L)", (70, 70), 0.3 * F_ACR, 5.0 * F_LAB),
    opt("lab8_10", "LAB 8 cm, 10 mm window, 2 bars (plan of 4 Dec)", (70, 70), 1.0 * F_ACR, 8.0 * F_LAB,
        seams=(2, 2.0 * F_ACR)),
    opt("lab8_3", "LAB 8 cm, 3 mm window, 2 bars (10 mm seam walls)", (70, 70), 0.3 * F_ACR, 8.0 * F_LAB,
        seams=(2, 2.0 * F_ACR)),
    opt("lab8_one", "LAB 8 cm, 3 mm window, one cell per arm (ribs)", (70, 70), 0.3 * F_ACR, 8.0 * F_LAB),
    opt("tubes", "LAB in 7 square acrylic tubes 80 x 80 x 3 mm", (70, 70), 0.3 * F_ACR, 7.4 * F_LAB,
        seams=(7, 0.6 * F_ACR)),
    opt("lab5_p2", "LAB 5 cm + 2 cm PVT plate behind (tail + veto)", (70, 70), 0.3 * F_ACR, 5.0 * F_LAB,
        g=0.5 * F_ACR, A2=2.0),
    opt("lab8_p2", "LAB 8 cm (one cell) + 2 cm PVT plate behind (veto)", (70, 70), 0.3 * F_ACR, 8.0 * F_LAB,
        g=0.5 * F_ACR, A2=2.0),
    opt("pvt5", "PVT plate 5 cm", (70, 70), 0.0, 5.0),
    opt("pvt6", "PVT plate 6 cm", (70, 70), 0.0, 6.0),
    opt("pvt8", "PVT plate 8 cm", (70, 70), 0.0, 8.0),
    opt("pvt3x2", "three 2 cm PVT plates, read separately", (70, 70), 0.0, 4.0, g=0.0, A2=2.0),
]


# ------------------------------------------------------------------------------------------------ leptons
def load_library():
    """Every T1 lepton that crosses its Micromegas active area: ke, wall energy, C(t) for the faces in use, geometry."""
    faces = sorted({o["face"] for o in OPTIONS} | {(78, 80), (50, 50), (60, 60)})
    acc = {k: [] for k in ("ke", "wall", "gu", "eu", *faces)}
    files = sorted(glob.glob(str(T1_DIR / "*.npz")))
    if not files:
        sys.exit(f"no T1 tables in {T1_DIR} (rsync lxplus:/eos/experiment/ntof/data/x17/ill/trig/T1/G1_X17/parts/)")
    for f in files:
        z = np.load(f)
        for p in ("em", "ep"):
            g = z[f"{p}_gap_uv"]
            ok = (np.abs(g[:, 0]) < 199.7) & (np.abs(g[:, 1]) < 180.0)
            acc["ke"].append(z[f"{p}_ke"][ok])
            acc["wall"].append(z[f"{p}_sipm"][ok].sum(1))
            acc["gu"].append(g[ok, 0])
            acc["eu"].append(z[f"{p}_ent_uv"][ok, 0])
            grid = z[f"{p}_grid"]
            for fc in faces:
                c = grid[ok][:, W_CM.index(fc[0]), L_CM.index(fc[1]), :]
                acc[fc].append(np.concatenate([np.zeros((len(c), 1), np.float32), c], 1))
    lib = {k: np.concatenate(v) for k, v in acc.items()}
    order = np.argsort(lib["ke"])
    return {k: v[order] for k, v in lib.items()}


def cum(C, t):
    """C(t) by linear interpolation along depth, for an array of profiles C[n, 9] and a scalar or array t."""
    t = np.broadcast_to(np.clip(np.asarray(t, float), 0, 10), (len(C),))
    i = np.clip(np.searchsorted(T_GRID, t, side="right") - 1, 0, len(T_GRID) - 2)
    w = (t - T_GRID[i]) / (T_GRID[i + 1] - T_GRID[i])
    r = np.arange(len(C))
    return C[r, i] * (1 - w) + C[r, i + 1] * w


def seam_loss(lib, idx, o, C):
    """Energy lost in the dead walls between bars: a straight-line estimate.

    Bars run along v; the n bars split the face in u.  The lepton enters at u_ent with lateral slope
    tan = (u_ent - u_MM) / DW and goes straight down to its penetration depth zp (95 % of its deposit).  If it crosses
    a seam at depth zc it loses 2 MeV/cm x the seam's PVT-equivalent thickness / sin(angle to the wall), at most the
    energy it still had at zc.  Scattering is ignored, so this is a rough number."""
    n, s_eq = o["seams"]
    w = o["face"][0] / n
    u0 = lib["eu"][idx] / 10.0
    tan = (lib["eu"][idx] - lib["gu"][idx]) / DW_MM
    tot = C[:, -1]
    zp = np.zeros(len(C))
    for j in range(len(T_GRID) - 1, 0, -1):                 # smallest grid depth holding 95 % of the deposit
        zp = np.where(C[:, j] >= 0.95 * tot, T_GRID[j], zp)
    zp = zp / F_LAB
    u1 = u0 + tan * zp
    lo, hi = np.minimum(u0, u1), np.maximum(u0, u1)
    edges = (np.arange(1, n) - n / 2) * w
    loss = np.zeros(len(C))
    sin = np.clip(np.abs(tan) / np.sqrt(1 + tan * tan), 0.2, 1.0)
    for e in edges:
        cross = (lo < e) & (hi > e) & np.isfinite(u0)
        zc = np.where(cross, (e - u0) / np.where(tan == 0, 1e-9, tan), 0.0) * F_LAB + o["d0"]
        rem = tot - cum(C, np.clip(zc, 0, 10))
        loss += np.where(cross, np.minimum(2.0 * s_eq / sin, rem), 0.0)
    return loss


def stack_energies(lib, idx, o):
    """(wall, E_A1, E_A2) per lepton for option o."""
    C = lib[o["face"]][idx]
    a, b = o["d0"], o["d0"] + o["A1"]
    e1 = cum(C, b) - cum(C, a)
    e2 = np.zeros(len(C))
    if o["A2"] > 0:
        c0 = b + o["g"]
        e2 = cum(C, c0 + o["A2"]) - cum(C, c0)
    if o["seams"]:
        e1 = np.clip(e1 - seam_loss(lib, idx, o, C), 0, None)
    return lib["wall"][idx], e1, e2


def draw(lib, ke, rng):
    """Index of a library lepton with the wanted kinetic energy (+-0.25 MeV)."""
    i = np.searchsorted(lib["ke"], ke + rng.uniform(-0.25, 0.25, len(ke)))
    return np.clip(i + rng.integers(-20, 21, len(ke)), 0, len(lib["ke"]) - 1)


def lnl_pairs(name):
    z = np.load(SEL_DIR / name, allow_pickle=True)
    opp = np.isin(z["a1"] * 10 + z["a2"], (1, 10, 23, 32))
    return z["em_ke"][opp], z["ep_ke"][opp], (z["E1"] + z["E2"])[opp]


def resp(E, rng, a=RES_A, c=RES_C):
    return E * (1 + c * rng.normal(size=E.shape)) + a * np.sqrt(np.clip(E, 0, None)) * rng.normal(size=E.shape)


def pair_response(lib, o, kem, kep, rng, n=400_000):
    """Measured E_sum, trigger flag and back-layer energies for LNL pairs with the lepton energies (kem, kep)."""
    j = rng.integers(0, len(kem), n)
    out = []
    for ke in (kem[j], kep[j]):
        idx = draw(lib, ke, rng)
        wall, e1, e2 = stack_energies(lib, idx, o)
        out.append((wall, e1, e2))
    (w1, a1, b1), (w2, a2, b2) = out
    if o["trig"] == "wall":
        trig = (w1 > WALL_THR) & (w2 > WALL_THR)
    else:                                                    # as built: wall AND plastic > 1 MeV in both arms
        trig = (w1 > WALL_THR) & (w2 > WALL_THR) & (a1 > 1.0) & (a2 > 1.0)
    esum = resp(w1 + a1 + b1, rng) + resp(w2 + a2 + b2, rng)
    true = w1 + a1 + b1 + w2 + a2 + b2
    return dict(esum=esum, true=true, trig=trig, back1=b1, back2=b2, front1=a1, front2=a2)


# ------------------------------------------------------------------------------------------------ cosmics
X_MM, X_WALL, X_CAL = 21.9, 34.9, 37.4                    # cm from the beam axis: Micromegas, SiPM wall, stack front
MM_HALF = (18.0, 19.97)                                    # along the beam (y), across (z or the other transverse)
WALL_HALF = (25.0, 25.0)
I0 = 0.0083                                                # vertical muon intensity, /cm2/s/sr (sea level, all muons)


def box_path(p, d, x0, x1, hy, hz):
    """Path length of the lines p + t d inside the box x0 < x < x1, |y| < hy, |z| < hz."""
    lo = np.full(len(p), -np.inf)
    hi = np.full(len(p), np.inf)
    for ax, (a, b) in enumerate(((x0, x1), (-hy, hy), (-hz, hz))):
        with np.errstate(divide="ignore", invalid="ignore"):
            t1, t2 = (a - p[:, ax]) / d[:, ax], (b - p[:, ax]) / d[:, ax]
        lo = np.maximum(lo, np.minimum(t1, t2))
        hi = np.minimum(hi, np.maximum(t1, t2))
    return np.clip(hi - lo, 0, None)


def cosmic_sample(n, rng, vertical=False, R=90.0):
    """Muon lines through a disk of radius R normal to their direction (as run L15), weight cos^2(zenith).

    Returns points, directions and the live time in days the n muons stand for.  Arms sit at x = +-X; the zenith is z
    for the horizontal pair and x for the vertical pair."""
    cz = rng.uniform(0, 1, n)                                # uniform in solid angle over the upper hemisphere
    ph = rng.uniform(0, 2 * np.pi, n)
    sz = np.sqrt(1 - cz * cz)
    d = -np.column_stack([sz * np.cos(ph), sz * np.sin(ph), cz])          # downward, zenith = +z
    wgt = cz ** 2
    ref = np.where(np.abs(d[:, 2:3]) < 0.9, [[0, 0, 1.0]], [[1.0, 0, 0]])
    e1 = np.cross(d, ref)
    e1 /= np.linalg.norm(e1, axis=1, keepdims=True)
    e2 = np.cross(d, e1)
    r, a = R * np.sqrt(rng.uniform(0, 1, n)), rng.uniform(0, 2 * np.pi, n)
    p = (r * np.cos(a))[:, None] * e1 + (r * np.sin(a))[:, None] * e2
    if vertical:                                             # zenith along x: swap x and z
        p, d = p[:, [2, 1, 0]], d[:, [2, 1, 0]]
    rate = I0 * 2 * np.pi * np.pi * R * R                    # muons/s through the disk if the weight were 1
    live_days = n / rate / 86400
    return p, d, wgt, live_days


def at_x(p, d, x):
    with np.errstate(divide="ignore", invalid="ignore"):
        t = (x - p[:, 0]) / d[:, 0]
    return p + t[:, None] * d


def cosmic_pairs(n, rng, vertical, point_deg=15.0):
    """Muons that cross both Micromegas active areas and both walls; flags the pointing cut."""
    p, d, wgt, days = cosmic_sample(n, rng, vertical)
    ok = np.abs(d[:, 0]) > 1e-6
    chords = []
    for s in (-1, 1):
        q = at_x(p, d, s * X_MM)
        ok &= (np.abs(q[:, 1]) < MM_HALF[0]) & (np.abs(q[:, 2]) < MM_HALF[1])
        w = at_x(p, d, s * X_WALL)
        ok &= (np.abs(w[:, 1]) < WALL_HALF[0]) & (np.abs(w[:, 2]) < WALL_HALF[1])
        chords.append(q)
    p, d, wgt = p[ok], d[ok], wgt[ok]
    cosang = []
    for q in chords:
        q = q[ok]
        u = q / np.linalg.norm(q, axis=1, keepdims=True)
        cosang.append(np.abs((u * d).sum(1)))
    point = (np.minimum(*cosang) > np.cos(np.radians(point_deg)))
    return p, d, wgt, point, days


def cosmic_energies(p, d, o, rng, back_over=5.0):
    """E_sum (measured) of the muon in option o, and the largest back-layer deposit of the two arms."""
    real = o.get("real") or ((FACE_REAL, FACE_REAL) if o["face"][0] >= 70 and o["face"][1] >= 70 else o["face"])
    hw, hl = real[1] / 2, real[0] / 2                        # half sizes along the beam (y) and across (z)
    fl = lambda m: np.exp(rng.normal(0, 0.12, len(m)))
    esum = np.zeros(len(p))
    back = np.full(len(p), np.inf)
    cx = np.abs(d[:, 0])
    for s in (-1, 1):
        def layer(a_eq, b_eq, extra=0.0):
            # PVT-equivalent depths a..b behind the stack front; real thickness is not needed for the energy
            x0, x1 = X_CAL + a_eq, X_CAL + b_eq
            if s < 0:
                x0, x1 = -x1, -x0
            return box_path(p, d, x0, x1, hw + extra, hl + extra)
        a, b = o["d0"], o["d0"] + o["A1"]
        e1 = 2.0 * layer(a, b) * fl(p)
        e2 = np.zeros(len(p))
        if o["A2"] > 0:
            c0 = b + o["g"]
            e2 = 2.0 * layer(c0, c0 + o["A2"], back_over) * fl(p)
            back = np.minimum(back, e2)
        wall = 2.0 * 0.3 / cx * fl(p)
        esum += resp(wall + e1 + e2, rng)
    return esum, (back if o["A2"] > 0 else np.zeros(len(p)))


# ------------------------------------------------------------------------------------------------ figure of merit
def window_scan(x, e18, e15, cos_esum, cos_w, n_cos):
    """Choose [lo, hi] minimising B / S^2.  x, e18, e15: E_sum of triggered pairs with their per-pair efficiencies
    folded in as (array, norm).  Returns the best window and its efficiencies."""
    best = None
    for lo in np.arange(6.0, 16.01, 0.25):
        for hi in np.arange(lo + 1.5, 22.01, 0.5):
            ex = np.sum((x[0] > lo) & (x[0] < hi)) / x[1]
            if ex < 0.02:
                continue
            e8 = np.sum((e18[0] > lo) & (e18[0] < hi)) / e18[1]
            e5 = np.sum((e15[0] > lo) & (e15[0] < hi)) / e15[1]
            fc = float(np.sum(cos_w[(cos_esum > lo) & (cos_esum < hi)]) / max(np.sum(cos_w), 1e-30))
            B = ANCHOR["b18"] * e8 + ANCHOR["b15"] * e5 + n_cos * fc
            fom = B / (ANCHOR["S"] * ex) ** 2
            if best is None or fom < best["fom"]:
                best = dict(lo=lo, hi=hi, eps_x=ex, eps_18=e8, eps_15=e5, f_cos=fc, B=B, fom=fom,
                            b_cos=n_cos * fc)
    return best


# ------------------------------------------------------------------------------------------------ gammas
G_LINES = [(0.478, "7Li(p,p'g) 0.478"), (6.13, "19F(p,ag) 6.13"), (15.1, "8Be g1 ~15"), (17.64, "8Be g0 17.6-18.15")]
G_THR = [0.1, 0.5, 1.0, 2.5]


def solid_angle_frac(side, dist):
    a = side / 2
    return 4 * np.arctan(a * a / (dist * np.sqrt(dist * dist + 2 * a * a))) / (4 * np.pi)


def gamma_table(rng, n):
    """P(E_dep > thr) per photon from the target entering the stack's face, and singles per arm per 1e6 photons/s
    emitted (isotropic).  gamma_toy's PVT box with the option's PVT-equivalent active depth; walls are ignored."""
    import gamma_toy as gt
    om = solid_angle_frac(FACE_REAL, X_CAL)
    rows = []
    for o in OPTIONS:
        depth = o["A1"] + o["A2"]
        face, side2 = (FACE_REAL, FACE_REAL) if o["face"][0] >= 70 and o["face"][1] >= 70 else o["face"]
        omo = om * face * side2 / FACE_REAL ** 2
        for Eg, lab in G_LINES:
            dep = gt.run(Eg, (face, side2, depth), n, rng, "beam")
            r = dict(key=o["key"], line=lab, E_gamma=Eg, depth_pvt_eq=round(depth, 2), omega_frac=round(omo, 4))
            for t in G_THR:
                r[f"p_gt_{t:g}"] = float(np.mean(dep > t))
                r[f"hz_per_1e6_gt_{t:g}"] = 1e6 * omo * r[f"p_gt_{t:g}"]
            rows.append(r)
    return rows


def resolution_scan(lib, kx, k18, k15, cos_h, rng, n_pair):
    """Relative days against the energy response, for the one-cell 8 cm LAB and the 5 cm LAB."""
    global RES_A, RES_C
    keep = RES_A, RES_C
    rows = []
    for key in ("lab8_one", "lab5", "pvt5"):
        o = next(x for x in OPTIONS if x["key"] == key)
        p, d, w, point, days = cos_h
        for a, c, lab in ((0.10, 0.03, "100 pe/MeV, 3 %"), (0.20, 0.05, "25 pe/MeV, 5 %"), (0.32, 0.05, "10 pe/MeV, 5 %"),
                          (0.20, 0.10, "25 pe/MeV, 10 %"), (0.35, 0.15, "8 pe/MeV, 15 % (poor)"), (0.50, 0.20, "4 pe/MeV, 20 %")):
            RES_A, RES_C = a, c
            rx, r18, r15 = (pair_response(lib, o, k[0], k[1], rng, n_pair) for k in (kx, k18, k15))
            es, _ = cosmic_energies(p[point], d[point], o, rng)
            f = lambda r: (r["esum"][r["trig"]], len(r["trig"]))
            b = window_scan(f(rx), f(r18), f(r15), es, w[point], ANCHOR["cos"] * 1.5)
            rows.append(dict(key=key, a=a, c=c, response=lab, lo=b["lo"], hi=b["hi"], eps_x=b["eps_x"], eps_15=b["eps_15"],
                             f_cos=b["f_cos"], fom=b["fom"]))
    RES_A, RES_C = keep
    return rows


def write_csv(path, rows):
    with open(path, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]))
        w.writeheader()
        for r in rows:
            w.writerow({k: (f"{v:.5g}" if isinstance(v, float) else v) for k, v in r.items()})


# ------------------------------------------------------------------------------------------------ depth and coverage
def depth_coverage_scan(lib, kx, k18, k15, cos_h, rng, n_pair):
    """Relative days against the depth (full coverage) and against the coverage (T1 sub-slab), LAB behind a 3 mm window,
    and PVT plates against thickness."""
    p, d, w, point, days = cos_h
    rows = []
    cases = [("LAB depth", (70, 70), 0.3 * F_ACR, D * F_LAB, D) for D in (2, 3, 4, 5, 6, 7, 8, 10)]
    cases += [("PVT thickness", (70, 70), 0.0, float(T), T) for T in (2, 3, 4, 5, 6, 8)]
    cases += [("coverage, LAB 8 cm", fc, 0.3 * F_ACR, 8 * F_LAB, fc[0]) for fc in ((50, 50), (60, 60), (70, 70), (78, 80))]
    cases += [("coverage, LAB 5 cm", fc, 0.3 * F_ACR, 5 * F_LAB, fc[0]) for fc in ((50, 50), (60, 60), (70, 70), (78, 80))]
    cases += [("acrylic window mm, LAB 8 cm", (70, 70), wmm / 10 * F_ACR, 8 * F_LAB, wmm) for wmm in (0, 2, 3, 4, 5, 6, 8, 10)]
    for name, fc, d0, a1, x in cases:
        o = opt("scan", "scan", fc, d0, a1)
        rx, r18, r15 = (pair_response(lib, o, k[0], k[1], rng, n_pair) for k in (kx, k18, k15))
        es, _ = cosmic_energies(p[point], d[point], o, rng)
        f = lambda r: (r["esum"][r["trig"]], len(r["trig"]))
        b = window_scan(f(rx), f(r18), f(r15), es, w[point], ANCHOR["cos"] * 1.5)
        rows.append(dict(scan=name, x=x, t1_face=f"{fc[0]} x {fc[1]}", pvt_eq_cm=a1, lo=b["lo"], hi=b["hi"], eps_x=b["eps_x"],
                         eps_15=b["eps_15"], f_cos=b["f_cos"], fom=b["fom"]))
    return rows


# ------------------------------------------------------------------------------------------------ cost
# EUR (low, central, high), no labour, no VAT.  Sources in SCINT_OPTIONS.md section 6.
C_CELL = {"cell": (300, 800, 2000),        # one glued cast-acrylic cell per arm, 3 mm window on ribs, end windows, riser
          "bar": (350, 625, 1250),         # one acrylic bar (lnl_x17 test_items: 4 bars = 2500, 1000-5000)
          "tube": (60, 120, 250)}          # one 80 x 80 x 3 mm extruded tube, 0.6 m, two glued end windows
C_WRAP_M2 = (60, 150, 300)
C_HOUSING = (300, 800, 2000)               # per arm
C_LIQ_LUMP = (700, 1400, 2300)             # grease, nitrogen kit, filling kit, storage: once
C_TRAY = (100, 200, 300)                   # retention tray per arm
C_LAB_PER_L = (3, 15, 100)                 # extra LAB with fluors: bulk ~2 EUR/L, reagent grade ~100 EUR/L, no small-lot quote
C_PMT = (300, 600, 1200)                   # economy 2" tube + base (costs.PMT_ECON); a fast 2" is ~2200, a 3" ~3300
C_CHAN = (0, 1400, 2200)                   # HV + digitizer channel for a PMT beyond the 8 already planned
N_BORROWED = 8
LITRES_HAVE = 70.0

HW = {  # key: (kind, pieces per arm, PMTs per arm, litres per arm, plate (W, L, T) or None)
    "plast2": ("borrow", 4, 4, 0, None),
    "plate2": ("pvt", 1, 2, 0, (70, 60, 2)),
    "lab2": ("cell", 1, 2, 6.7, None),
    "lab5": ("cell", 1, 2, 16.8, None),
    "lab8_10": ("bar", 2, 4, 26.9, None),
    "lab8_3": ("bar", 2, 4, 26.9, None),
    "lab8_one": ("cell", 1, 2, 26.9, None),
    "tubes": ("tube", 7, 7, 23.0, None),
    "lab5_p2": ("cell", 1, 4, 16.8, (70, 60, 2)),
    "lab8_p2": ("cell", 1, 4, 26.9, (70, 60, 2)),
    "pvt5": ("pvt", 1, 2, 0, (58, 58, 5)),
    "pvt6": ("pvt", 1, 2, 0, (58, 58, 6)),
    "pvt8": ("pvt", 1, 2, 0, (58, 58, 8)),
    "pvt3x2": ("pvt", 3, 6, 0, (58, 58, 2)),
}


def cost(key, n_arms, raw=None):
    """(low, central, high) EUR for n_arms arms.  raw: EUR/cm3 of the raw plates for all three (else costs.RAW_PER_CM3)."""
    import costs as cm
    kind, npc, npmt, litres, plate = HW[key.replace("+veto", "")]
    out = []
    for k in range(3):
        c = 0.0
        if kind in ("cell", "bar", "tube"):
            c += n_arms * (npc * C_CELL[kind][k] + 1.1 * C_WRAP_M2[k] + C_HOUSING[k] + C_TRAY[k]) + C_LIQ_LUMP[k]
            c += max(0.0, n_arms * litres + 8.0 - LITRES_HAVE) * C_LAB_PER_L[k]      # 8 L: prototype, risers, losses
        if plate is not None:
            keep = cm.RAW_PER_CM3
            if raw is not None:
                cm.RAW_PER_CM3 = (raw, raw, raw)
            n_plate = npc if kind == "pvt" else 1
            c += n_arms * n_plate * cm.piece_cost_diy(*plate, 2, None, k)["total"]
            cm.RAW_PER_CM3 = keep
        n = n_arms * npmt
        c += max(0, n - N_BORROWED) * (C_PMT[k] + C_CHAN[k])
        out.append(c)
    return tuple(out)


def cost_table(rows):
    out = []
    for r in rows:
        key = r["key"]
        kind, npc, npmt, litres, plate = HW[key.replace("+veto", "")]
        d = dict(key=key, name=r["name"], pmts_per_arm=npmt, litres_per_arm=litres,
                 days_rel_h=float(r["days_rel_h"]), days_rel_v=float(r["days_rel_v"]))
        for n in (2, 4):
            if key.startswith("plast2") and n == 4:
                d.update({f"cost{n}_lo": float("nan"), f"cost{n}": float("nan"), f"cost{n}_hi": float("nan"),
                          f"cost{n}_tne": float("nan"), f"pmts_bought{n}": 0})
                continue
            lo, mid, hi = cost(key, n)
            d.update({f"cost{n}_lo": lo, f"cost{n}": mid, f"cost{n}_hi": hi, f"cost{n}_tne": cost(key, n, raw=0.262)[1],
                      f"pmts_bought{n}": max(0, n * npmt - N_BORROWED)})
        out.append(d)
    return out


def figure(ct):
    """One row per option: relative beam days, then the cost for two and for four arms."""
    sys.path.insert(0, str(HERE.parent / "ill"))
    import figstyle as fs
    import matplotlib.pyplot as plt
    import pandas as pd
    fs.use()
    short = {"plast2": "4 small plastics per arm (budgeted)", "plate2": "PVT plate 70 × 60 × 2 cm", "lab2": "LAB 2 cm cell",
             "lab8_10": "LAB 8 cm, 10 mm window, 2 bars", "tubes": "LAB in 7 square tubes", "lab8_3": "LAB 8 cm, 3 mm window, 2 bars",
             "lab8_one": "LAB 8 cm, 3 mm window, one cell", "lab5": "LAB 5 cm, 3 mm window, one cell",
             "lab5_p2": "LAB 5 cm + PVT 2 cm behind", "lab8_p2": "LAB 8 cm + PVT 2 cm behind", "pvt3x2": "three PVT 2 cm plates",
             "pvt8": "PVT plate 8 cm", "pvt6": "PVT plate 6 cm", "pvt5": "PVT plate 5 cm"}
    rows = [d for d in ct if "+veto" not in d["key"]]
    rows.sort(key=lambda d: (-d["days_rel_h"], -(d["cost2"] if np.isfinite(d["cost2"]) else 0)))
    y = np.arange(len(rows))
    col = ["#555555" if d["key"] == "plast2" else ("#0072B2" if d["litres_per_arm"] > 0 else "#D55E00") for d in rows]
    fig, axes = plt.subplots(1, 3, figsize=(12.0, 5.6), sharey=True, gridspec_kw=dict(width_ratios=[1.0, 1.25, 1.25]))
    ax = axes[0]
    for yi, d, c in zip(y, rows, col):
        ax.plot([d["days_rel_h"], d["days_rel_v"]], [yi, yi], color=c, lw=1.0, alpha=0.6)
        ax.plot(d["days_rel_h"], yi, "o", color=c, ms=6)
        ax.plot(d["days_rel_v"], yi, "o", mfc="white", mec=c, ms=6)
        ax.text(max(d["days_rel_h"], d["days_rel_v"]) * 1.12, yi, f"{d['days_rel_h']:.2f}", va="center", fontsize=8, color=c)
    ax.set_xscale("log")
    ax.set_xlim(0.8, 12)
    ax.set_xticks([1, 2, 4, 8])
    ax.set_xticklabels(["1", "2", "4", "8"])
    ax.set_yticks(y)
    ax.set_yticklabels([short[d["key"]] for d in rows], fontsize=8.5)
    ax.set_xlabel("relative beam days to 3σ")
    ax.set_title("Performance")
    for ax, n in zip(axes[1:], (2, 4)):
        for yi, d, c in zip(y, rows, col):
            if not np.isfinite(d[f"cost{n}"]):
                ax.text(1.2, yi, "only 8 plastics exist", va="center", fontsize=8, color=c)
                continue
            lo, mid, hi = (max(d[f"cost{n}{k}"] / 1e3, 0.3) for k in ("_lo", "", "_hi"))
            ax.plot([lo, hi], [yi, yi], color=c, lw=1.4, alpha=0.6)
            ax.plot(mid, yi, "s", color=c, ms=6)
            if d["cost%d_tne" % n] > d[f"cost{n}"] * 1.02:
                ax.plot(d["cost%d_tne" % n] / 1e3, yi, marker="|", color=c, ms=11, mew=1.8)
            lab = f"{d[f'cost{n}'] / 1e3:.0f}" if d[f"cost{n}"] > 0 else "0 (borrowed)"
            nb = d[f"pmts_bought{n}"]
            ax.text(hi * 1.12, yi, lab + (f"  (+{nb} PMTs)" if nb else ""), va="center", fontsize=8, color=c)
        ax.set_xscale("log")
        ax.set_xlim(0.25, 3000)
        ax.set_xticks([1, 3, 10, 30, 100])
        ax.set_xticklabels(["1", "3", "10", "30", "100"])
        ax.set_xlabel(f"cost, {n} arms [k€]")
        ax.set_title("Two arms (slot 1)" if n == 2 else "Four arms (slot 2)")
    for ax in axes:
        ax.grid(True, axis="x", alpha=0.3)
        ax.set_ylim(-0.6, len(rows) - 0.4)
    fig.suptitle("Scintillator behind the SiPM wall: beam days and cost of each option (scaling estimate, statistics only)\n"
                 "days: filled = horizontal pair, open = vertical pair.  cost: square = central, line = range, tick = plates at the TNE price, "
                 "+N PMTs = bought beyond the 8 borrowed", fontsize=9.5)
    fig.tight_layout()
    (OUT / "figures").mkdir(exist_ok=True)
    fs.save(fig, OUT / "figures" / "scint_options", data=pd.DataFrame(ct))


def validate(lib, rng):
    print("\n== validation 1: transplant of the T1 depth profiles to LNL, 78 x 80 x 5 cm PVT, against LNL Geant4 (bigP)")
    o = opt("v", "v", (78, 80), 0.0, 5.0)
    for nm, f in (("X17 16.8", "L1_X17_m16.8_bigP_sel.npz"), ("E1 15.1", "L2_E1_15.1_bigP_sel.npz")):
        kem, kep, es_g4 = lnl_pairs(f)
        r = pair_response(lib, o, kem, kep, rng, 200_000)
        # the LNL tables are triggered pairs with a plastic leg above ~1.67 MeV in both arms
        m = r["trig"] & (r["front1"] > 1.67) & (r["front2"] > 1.67)
        q = [5, 16, 50, 84, 95]
        print(f"  {nm:9s} true E_sum pct {q}: library {np.round(np.percentile(r['true'][m], q), 2)}   "
              f"LNL Geant4 {np.round(np.percentile(es_g4, q), 2)}")
    print("== validation 2: straight-line cosmics, 75 x 75 x 5 cm plates at 41 cm, vertical pair, against Geant4 L4")
    global X_CAL
    keep, X_CAL = X_CAL, 41.0
    p, d, w, point, days = cosmic_pairs(4_000_000, rng, True)
    o = dict(opt("v", "v", (78, 80), 0.0, 5.0), real=(75, 75))
    es, _ = cosmic_energies(p, d, o, np.random.default_rng(1))
    X_CAL = keep
    q = [5, 16, 50, 84, 95]
    wq = lambda v: [float(np.interp(x / 100, np.cumsum(w[np.argsort(v)]) / w.sum(), np.sort(v))) for x in q]
    print(f"  toy: {np.sum(w) / days:.0f} two-arm muons/day (MM + walls), E_sum pct {np.round(wq(es), 1)}")
    try:
        c = np.load(COS_DIR / "L4_cosmic_bigP_sel.npz", allow_pickle=True)
        vert = np.isin(c["a1"] * 10 + c["a2"], (1, 10, 23, 32))
        e = (c["E1"] + c["E2"])
        print(f"  Geant4 L4 bigP (all pairs, ideal energies): E_sum pct {np.round(np.percentile(e, q), 1)};"
              f" opposite pairs {np.round(np.percentile(e[vert], q), 1)} (n = {vert.sum()})")
    except FileNotFoundError:
        print("  (no L4 table here)")


def post():
    """Cost table and figure from out/scint_options.csv."""
    sys.path.insert(0, str(HERE))
    with open(OUT / "scint_options.csv") as f:
        rows = list(csv.DictReader(f))
    ct = cost_table(rows)
    write_csv(OUT / "scint_options_cost.csv", ct)
    k = lambda v: "   -" if not np.isfinite(v) else f"{v / 1e3:5.1f}"
    print(f"{'option':16s} days_h days_v | 2 arms: lo  mid   hi  (TNE) bought | 4 arms: lo  mid   hi  (TNE) bought")
    for d in ct:
        print(f"{d['key']:16s} {d['days_rel_h']:5.2f} {d['days_rel_v']:5.2f}  |  {k(d['cost2_lo'])} {k(d['cost2'])} {k(d['cost2_hi'])} ({k(d['cost2_tne'])}) "
              f"{d['pmts_bought2']:3d}  |  {k(d['cost4_lo'])} {k(d['cost4'])} {k(d['cost4_hi'])} ({k(d['cost4_tne'])}) {d['pmts_bought4']:3d}")
    figure(ct)


def main():
    if "--post" in sys.argv:
        return post()
    quick = "--quick" in sys.argv
    rng = np.random.default_rng(20261209)
    OUT.mkdir(exist_ok=True)
    lib = load_library()
    print(f"library: {len(lib['ke'])} leptons in the Micromegas active area, median ke {np.median(lib['ke']):.1f} MeV")
    validate(lib, rng)

    kx = lnl_pairs("L1_X17_m16.8_bigP_sel.npz")
    k18 = lnl_pairs("L2_E1_18.15_bigP_sel.npz")
    k15 = lnl_pairs("L2_E1_15.1_bigP_sel.npz")
    n_mu = 2_000_000 if quick else 20_000_000
    cos = {v: cosmic_pairs(n_mu, rng, v) for v in (False, True)}
    for v, (p, d, w, point, days) in cos.items():
        print(f"cosmics {'vertical' if v else 'horizontal'} pair: {w.sum() / days:.0f}/day through MM + walls, "
              f"{w[point].sum() / days:.0f}/day after an ideal 15 deg pointing cut")

    n_pair = 100_000 if quick else 400_000
    rows, crow = [], []
    for o in OPTIONS:
        if o["key"] == "plast2":
            o = dict(o, trig="asbuilt")
        rx = pair_response(lib, o, kx[0], kx[1], rng, n_pair)
        r18 = pair_response(lib, o, k18[0], k18[1], rng, n_pair)
        r15 = pair_response(lib, o, k15[0], k15[1], rng, n_pair)
        # cosmic normalisation per unit of the anchor's 18.15 MeV pairs: x1.5 for a wall-only trigger (R11)
        n_cos = ANCHOR["cos"] * (1.5 if o["trig"] == "wall" else 1.0)
        res, nopoint = {}, {}
        for v in (False, True):
            p, d, w, point, days = cos[v]
            es_all, back_all = cosmic_energies(p, d, o, rng)
            res[v] = (es_all[point], back_all[point], w[point])
            nopoint[v] = (es_all, back_all, w, days)
        # a wall-only trigger accepts more pairs than the as-built one: efficiencies are per MM pair, so the common
        # acceptance is inside eps.  The anchor's rates are for the as-built trigger; rel. days are taken to a reference.
        trigx, trig18, trig15 = rx["trig"], r18["trig"], r15["trig"]
        for veto in ((False, True) if o["A2"] > 0 else (False,)):
            def sel(r, t):
                m = t.copy()
                if veto:                                    # punch-through veto: both back layers above 1 MeV
                    m &= ~((r["back1"] > 1.0) & (r["back2"] > 1.0))
                return (r["esum"][m], len(t))
            for v in (False, True):
                es, back, w = res[v]
                wv = np.where(back > 1.0, 0.0, w) if veto else w
                nc = n_cos * (8.4 if v else 1.0)             # vertical pair: 246 against 29 per day in Geant4
                b = window_scan(sel(rx, trigx), sel(r18, trig18), sel(r15, trig15), es, wv * (w.sum() / max(w.sum(), 1e-30)), nc)
                # f_cos must be relative to all pointing muons, not to the vetoed ones
                fc = float(np.sum(wv[(es > b["lo"]) & (es < b["hi"])]) / w.sum())
                B = ANCHOR["b18"] * b["eps_18"] + ANCHOR["b15"] * b["eps_15"] + nc * fc
                b.update(f_cos=fc, B=B, fom=B / (ANCHOR["S"] * b["eps_x"]) ** 2, b_cos=nc * fc)
                ea, ba, wa, dys = nopoint[v]
                wva = np.where(ba > 1.0, 0.0, wa) if veto else wa
                inwin = (ea > b["lo"]) & (ea < b["hi"])
                b["cos_np_frac"] = float(np.sum(wva[inwin]) / wa.sum())
                b["cos_np_day"] = float(np.sum(wva[inwin]) / dys)
                if not v:
                    row = dict(key=o["key"] + ("+veto" if veto else ""), name=o["name"] + (", veto used" if veto else ""),
                               acc_trig=float(trigx.mean()),
                               contain_med=float(np.median((rx["true"] / (kx[0].mean() + kx[1].mean()))[trigx])),
                               esum_peak=float(np.median(rx["esum"][trigx])),
                               esum_w68=float(np.diff(np.percentile(rx["esum"][trigx], [16, 84]))[0]),
                               punch_both=float(np.mean((rx["back1"] > 1.0) & (rx["back2"] > 1.0) & trigx) / max(trigx.mean(), 1e-9)),
                               lo=b["lo"], hi=b["hi"], eps_x=b["eps_x"], eps_18=b["eps_18"], eps_15=b["eps_15"],
                               f_cos_h=b["f_cos"], bcos_h=b["b_cos"], B_h=b["B"], fom_h=b["fom"],
                               cos_nopoint_frac_h=b["cos_np_frac"], cos_nopoint_day_h=b["cos_np_day"])
                else:
                    row.update(lo_v=b["lo"], hi_v=b["hi"], eps_x_v=b["eps_x"], f_cos_v=b["f_cos"], bcos_v=b["b_cos"],
                               B_v=b["B"], fom_v=b["fom"],
                               cos_nopoint_frac_v=b["cos_np_frac"], cos_nopoint_day_v=b["cos_np_day"])
            rows.append(row)
            print(f"{row['key']:14s} acc {row['acc_trig']:.3f} contain {row['contain_med']:.2f} peak {row['esum_peak']:.1f} "
                  f"w68 {row['esum_w68']:.1f} | win {row['lo']:.1f}-{row['hi']:.1f} eX {row['eps_x']:.3f} e18 {row['eps_18']:.3f} "
                  f"e15 {row['eps_15']:.4f} fcos {row['f_cos_h']:.4f} | fom_h {row['fom_h']:.3f} fom_v {row['fom_v']:.3f} | punch {row['punch_both']:.3f} "
                  f"cos no-point in window h {row['cos_nopoint_day_h']:.0f}/d v {row['cos_nopoint_day_v']:.0f}/d", flush=True)
    ref = next(r for r in rows if r["key"] == "lab8_one")
    for r in rows:
        r["days_rel_h"] = r["fom_h"] / ref["fom_h"]
        r["days_rel_v"] = r["fom_v"] / ref["fom_h"]
    write_csv(OUT / "scint_options.csv", rows)
    rs = resolution_scan(lib, kx, k18, k15, cos[False], rng, n_pair)
    for key in ("lab8_one", "lab5", "pvt5"):
        f0 = next(r for r in rs if r["key"] == key and r["a"] == 0.20 and r["c"] == 0.05)["fom"]
        for r in rs:
            if r["key"] == key:
                r["days_rel"] = r["fom"] / f0
                print(f"resolution {key:9s} {r['response']:24s} window {r['lo']:.1f}-{r['hi']:.1f} eps_x {r['eps_x']:.3f} "
                      f"eps_15 {r['eps_15']:.4f} days x{r['days_rel']:.2f}")
    write_csv(OUT / "scint_options_resolution.csv", rs)
    vs = depth_coverage_scan(lib, kx, k18, k15, cos[False], rng, n_pair)
    for r in vs:
        r["days_rel"] = r["fom"] / ref["fom_h"]
        print(f"scan {r['scan']:28s} x {r['x']:4} T1 face {r['t1_face']:8s} window {r['lo']:.1f}-{r['hi']:.1f} eps_x {r['eps_x']:.3f} "
              f"eps_15 {r['eps_15']:.4f} f_cos {r['f_cos']:.4f} days x{r['days_rel']:.2f}")
    write_csv(OUT / "scint_options_scan.csv", vs)
    sys.path.insert(0, str(HERE))
    g = gamma_table(rng, 20_000 if quick else 200_000)
    write_csv(OUT / "scint_options_gamma.csv", g)
    for r in g:
        if r["key"] in ("plate2", "lab5", "lab8_one", "pvt8"):
            print(f"gamma {r['key']:9s} {r['line']:20s} Hz/arm per 1e6 g/s: " + "  ".join(f">{t:g}: {r[f'hz_per_1e6_gt_{t:g}']:.0f}" for t in G_THR))
    print("\n-> out/scint_options.csv, scint_options_resolution.csv, scint_options_scan.csv, scint_options_gamma.csv")
    post()


if __name__ == "__main__":
    main()
