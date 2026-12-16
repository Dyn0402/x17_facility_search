#!/usr/bin/env python3
"""
dashboard.py -- the data behind the neutron-facility dashboard on the site
(dylan-neff.web.cern.ch/facilities/neutron-facilities.html).

    PY=~/PycharmProjects/nTof_x17/.venv/bin/python
    $PY survey/catalogue.py          # first, if the catalogue or a model changed
    $PY survey/dashboard.py          # -> survey/out/dashboard.csv and the site's data/facilities-survey.json

The catalogue (catalogue.py: verdict, status, reason, source) and the model reach (out/triage.csv)
are read as they are.  This file adds what the page needs on top: where each facility is, the flux
the crude headline is computed from, how far we have looked into it (EFFORT), the links, the next
step and a dated log.  **Keep it updated:** when a facility is studied further, edit its EXTRA entry
(effort, links, next, updated), add a LOG line, rerun, then rebuild and deploy the site.

The headline, "X17 per day*", is deliberately the crudest number there is:

    X17/day = (neutrons/s on the n_TOF capsule) × <P> × X17/IPC × 86400

  * the n_TOF capsule: 500 bar ³He, Ø2 cm × 8 cm, beam along its axis (survey_yield.CELLS);
    neutrons/s = particle flux at the experiment position × π cm² (the full beam over the
    capsule face), or the facility's own n/s into the capsule where that is what is known;
  * <P>: IPC pairs per entering neutron folded over the source spectrum (survey_yield);
    cold/thermal neutrons are all absorbed and give 4.8e-11;
  * X17/IPC = 1.5e-3 (ATOMKI ⁴He, PRC 104 044003), the same at every E_n;
    not the 2.5e-2 of the old n_TOF rate table, which is unsourced (docs/X17_IPC_NORMALISATION.md);
  * no acceptance, trigger, background, dead time or rate limit.  It ranks raw production only.
    The model reach (out/triage.csv) is the figure of merit; the page shows both.

"Days to ATOMKI" restates the model reach as time: the reach is a Fisher/Asimov 3σ limit at a fixed
(throttled) beam rate, so it falls as 1/√T and

    days = 50 × (ρ_50d / 1.5e-3)²

(background-dominated; no systematic floor in the models, so it is a statistics-only time). Absolute days are
optimistic: for Birmingham, a floating background shape gives ~19 d (big plastics) and ~50 d (as built) against 6.7 d.
"""
from __future__ import annotations

import json
import math
import sys
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import survey_yield as Y                                     # noqa: E402

OUT = HERE / 'out'
SITE = Path.home() / 'PycharmProjects/dylan-cern-site'
SITE_JSON = SITE / 'data' / 'facilities-survey.json'

CAPSULE = 'n_TOF capsule 500 bar × 8 cm'
A_CAP = math.pi * 1.0 ** 2          # cm², Ø2 cm capsule face
X17_IPC = 1.5e-3                    # ATOMKI ⁴He
DAY = 86400.0
REACH_DAYS = 50.0                   # the model reach is quoted for one 50-day cycle
WINDOW_EN = 2.75                    # MeV: E* ≤ 22.1 MeV, θ_min ≥ 99°
A_PF1B_SPOT = 19.6                  # cm², the Ø5 cm spot R_max is quoted for (survey_absorbed)

G = Y.E_GRID
SPECTRA = {
    'thermal': ('cold/thermal, all absorbed', Y.mono(e0=2.53e-8, width=1e-9)),
    'epithermal': ('1/E, 0.5 eV–10 keV', Y.epithermal()),
    'keV': ('near-threshold ⁷Li(p,n), kT ≈ 25 keV', Y.maxwell_flux()),
    'li7pn': ('thick ⁷Li(p,n), E_p 2.6 MeV, ≤ 0.85 MeV', Y.li7pn_thick()),
    'fission': ('²³⁵U fission (Watt)', Y.watt()),
    'dd': ('D-D, 2.45 MeV', Y.mono()),
    'tpn2': ('³H(p,n), 2.0 MeV', Y.mono(e0=2.0)),
    'dt': ('D-T, 14.1 MeV', Y.mono(e0=14.1, width=0.2)),
    'backn': ('Back-n ES#1, measured per decade', Y.per_decade(fr=Y.BACKN)),
    'ntof': ('n_TOF, isolethargic to 45 MeV', Y.per_decade(fr=Y.NTOF)),
    'nfs': ('NFS d(40)+Be', Y.nfs()),
    'wnr': ('LANSCE WNR 30° (estimated split)', Y.per_decade(fr=Y.WNR)),
    'bepn': ('⁹Be(p,n) 30 MeV (guess)', Y.per_decade(fr={(0.1, 1.0): 0.30, (1.0, 10.0): 0.55, (10.0, 28.0): 0.15})),
}


def fold(key):
    f = SPECTRA[key][1]
    p = f * Y.pairs_per_neutron(G, CAPSULE)
    tot = float(np.trapezoid(p, G))
    m = G <= WINDOW_EN
    return tot, float(np.trapezoid(p[m], G[m])) / tot


P = {k: fold(k) for k in SPECTRA}

# --------------------------------------------------------------------------- #
# How far each facility has been looked into.  The page draws these as 0-4 pips.
EFFORT = {
    1: 'Catalogued: status and a literature number',
    2: 'Scaled model: survey_absorbed / survey_fast reach',
    3: 'Dedicated study: analytic write-up',
    4: 'Geant4 study: full-apparatus simulation, write-up and slides',
}

# Per catalogue key.  beam: how the headline is computed —
#   flux  n/cm²/s at the experiment position (particle flux, whole spectrum) × π cm²
#   rate  n/s into the capsule
#   pairs IPC pairs/day in the capsule (from a study)
#   bound (op, ref, factor): no number of its own; ≤ / ≈ another row × factor
# sites: (name, lat, lon); scen: other scenarios shown in the detail panel; study_days: [(label, days to ATOMKI)]
# for a study that quotes days but has no model row in out/triage.csv.
# The page ranks and sizes markers by days to ATOMKI and quotes the reach for a 2-week run, ρ50 × √(50/14).
EXTRA = {
    # ---- cold / thermal
    'ill_pf1b': dict(beam=('rate', 1.2e11 * A_CAP / A_PF1B_SPOT, 'thermal'),
                     geom='R_max 1.2e11 absorbed n/s on a Ø5 cm spot (survey_absorbed), scaled to the capsule face',
                     sites=[('ILL', 45.2073, 5.6929)], effort=4,
                     effort_note='Geant4 campaign of the whole apparatus on PF1B: rate walls, backgrounds, reach. Verdict in: feasible, ×3.2 short of the ⁸Be level in one 50-day cycle.',
                     links=[('The ILL study', 'ill.html'), ('Feasibility slides', '../notes/ill-x17-feasibility.html'),
                            ('3D: the ILL beams', 'ill-beams-3d.html')],
                     next='Closed unless the detector changes (Micromegas occupancy ÷10, 10 µs DAQ) or polarisation is used.',
                     contact='ILL contacts during the study', updated='2026-10-20'),
    'ill_fipps': dict(beam=('rate', 1.8e8, 'thermal'), geom='1.8e8 n/s into the capsule (ill/FACILITY.md)',
                      sites=[('ILL', 45.2073, 5.6929)], effort=3,
                      effort_note='Covered in the ILL study as the alternative beam.',
                      links=[('The ILL study', 'ill.html')], next='None: ×600 below PF1B.', updated='2026-10-20'),
    'frm2_mephisto': dict(beam=('rate', 1.091e11 * A_CAP / A_PF1B_SPOT, 'thermal'), geom='expected ≈ PF1B',
                          sites=[('FRM II', 48.2660, 11.6760)], effort=2,
                          next='Nothing until the reactor restarts; it would reach the same walls as PF1B.'),
    'ess_anni': dict(beam=('rate', 1.364e11 * A_CAP / A_PF1B_SPOT, 'thermal'), geom='2.5e10 capture flux at 5 MW (simulated)',
                     sites=[('ESS', 55.7339, 13.2500)], effort=2, next='Watch: ESS users from 2028.'),
    'nist_ngc': dict(beam=('rate', 4.418e10 * A_CAP / A_PF1B_SPOT, 'thermal'), sites=[('NIST NCNR', 39.1340, -77.2170)],
                     effort=2),
    'sns_fnpb': dict(beam=('rate', 5.455e9 * A_CAP / A_PF1B_SPOT, 'thermal'), sites=[('SNS', 35.9310, -84.3100)], effort=2),
    'jparc_nop': dict(beam=('bound', '≲', 'sns_fnpb', 1.0), sites=[('J-PARC MLF', 36.4500, 140.6040)], effort=1),
    'hfir': dict(beam=('bound', '≲', 'ill_pf1b', 1.0), sites=[('HFIR', 35.9180, -84.3040)], effort=1),
    'psi_sinq': dict(beam=('bound', '≲', 'ill_pf1b', 1.0), sites=[('PSI', 47.5360, 8.2230)], effort=1),
    'carr': dict(beam=('rate', 5.455e9 * A_CAP / A_PF1B_SPOT, 'thermal'), sites=[('CIAE', 39.7300, 116.0300)], effort=2),
    'cmrr': dict(beam=('bound', '≲', 'ill_pf1b', 1.0), sites=[('CAEP', 31.5000, 104.7000)], effort=1),
    'opal': dict(beam=('bound', '≲', 'ill_pf1b', 1.0), sites=[('ANSTO', -34.0510, 150.9810)], effort=1),
    'hanaro': dict(beam=('bound', '≲', 'ill_pf1b', 1.0), sites=[('KAERI', 36.4250, 127.3700)], effort=1),
    'jrr3': dict(beam=('bound', '≲', 'ill_pf1b', 1.0), sites=[('JAEA Tokai', 36.4600, 140.5930)], effort=1),
    'lansce_lujan': dict(beam=('bound', '≲', 'sns_fnpb', 1.0), sites=[('LANSCE', 35.8740, -106.3240)], effort=1),
    'isis': dict(beam=('bound', '≲', 'sns_fnpb', 1.0), sites=[('ISIS', 51.5720, -1.3150)], effort=1),
    'mitr': dict(beam=('bound', '≲', 'ill_pf1b', 1.0), sites=[('MIT', 42.3600, -71.0940)], effort=1),
    'murr': dict(beam=('bound', '≲', 'ill_pf1b', 1.0), sites=[('MURR', 38.9400, -92.3300)], effort=1),
    'brr': dict(beam=('bound', '≲', 'ill_pf1b', 1.0), sites=[('Budapest', 47.4900, 18.9700)], effort=1),
    'lvr15': dict(beam=('bound', '≲', 'ill_pf1b', 1.0), sites=[('Řež', 50.1800, 14.3100)], effort=1),
    'kur': dict(beam=None, sites=[('KURNS', 34.3900, 135.3500)], effort=1),
    'trigas': dict(beam=('bound', '≈', 'ill_pf1b', 0.01),
                   sites=[('Mainz', 49.9910, 8.2370), ('Pavia', 45.2010, 9.1370), ('Ljubljana', 46.0420, 14.4880),
                          ('Vienna', 48.2000, 16.3700)], effort=1),
    'pik': dict(beam=None, sites=[('PNPI', 59.5600, 30.1000)], effort=1),
    'ra10': dict(beam=('bound', '≲', 'ill_pf1b', 1.0), sites=[('Ezeiza', -34.8500, -58.5200)], effort=1),
    'closed_reactors': dict(beam=None, sites=[('BER II', 52.4100, 13.1300), ('Orphée', 48.7100, 2.1500),
                                              ('JEEP II', 59.9700, 11.0500), ('FiR-1', 60.1900, 24.8300),
                                              ('LENS', 39.1700, -86.5200)], effort=1),
    # ---- epithermal
    'bnct_reactor': dict(beam=('flux', 1e9, 'epithermal'), geom='1e9 n/cm²/s epithermal (IAEA design floor)',
                         sites=[('THOR', 24.7900, 120.9900), ('RA-6', -41.1300, -71.4000), ('LVR-15', 50.1800, 14.3100),
                                ('MITR', 42.3600, -71.0940)], effort=2,
                         next='Only after the fast candidates: ×3.6 per neutron, not ×100.'),
    'bnct_accel': dict(beam=('flux', 1e9, 'epithermal'), geom='1e9 n/cm²/s epithermal (moderated)',
                       sites=[('Southern Tohoku', 37.3900, 140.3600), ('Helsinki', 60.1900, 24.9500),
                              ('Tsukuba', 36.0800, 140.1100), ('Xiamen', 24.4800, 118.0900),
                              ('BINP Novosibirsk', 54.8500, 83.1000)], effort=2,
                       next='The unmoderated source behind the moderator is the real prize: see Birmingham.'),
    # ---- fast pulsed
    'ntof_ear2': dict(beam=('flux', 1e7 * 19290 / DAY, 'ntof'), geom='1e7 n/cm²/pulse, 19 290 pulses/day (average)',
                      sites=[('CERN n_TOF', 46.2340, 6.0460)], effort=4,
                      effort_note='Where the apparatus ran in 2026: data on disk, full Geant4 of the setup, analysis under way.',
                      links=[('The n_TOF campaign', '../x17/'), ('Analysis board', '../x17/analysis.html')],
                      next='The 2026 data analysis.', contact='home facility', updated='2026-10-20'),
    'ntof_ear1': dict(beam=('flux', 8e5 * 19290 / DAY, 'ntof'), geom='8e5 n/cm²/pulse at 185 m',
                      sites=[('CERN n_TOF', 46.2340, 6.0460)], effort=2),
    'ntof_near': dict(beam=None, sites=[('CERN n_TOF', 46.2340, 6.0460)], effort=1),
    'ganil_nfs': dict(beam=('flux', 3.518e8 / 50.0, 'nfs'), geom='3.5e8 n/s through the 50 cm² NFS spot at 50 µA',
                      sites=[('GANIL', 49.2120, -0.3640)], effort=4,
                      effort_note='Gate-2 fold, Geant4 X17 / IPC / beam campaigns incl. a forced-collision background run; reach with accidentals. ×2.2 short of ATOMKI (all E*), ×20 in the ATOMKI window.',
                      links=[('The GANIL/NFS study', 'ganil-nfs.html'),
                             ('Feasibility slides', '../notes/ganil-nfs-x17-feasibility.html')],
                      next='Cosmic veto and coincidence-window scan; ask GANIL about the current at 440 kHz.',
                      contact='question for GANIL drafted, not sent', updated='2026-10-19'),
    'csns_backn': dict(beam=('flux', 1.8e7 * 1.85, 'backn'), geom='1.8e7 n/cm²/s per 100 kW, 185 kW, Φ50 mm',
                       sites=[('CSNS', 22.9600, 113.9000)], effort=2),
    'lansce_wnr': dict(beam=('flux', 5e6 / 0.85, 'wnr'), geom='5e6 n/cm²/s above 1 MeV; split below 1 MeV estimated', est='the spectrum below 1 MeV and the beam size are estimates',
                       sites=[('LANSCE', 35.8740, -106.3240)], effort=3,
                       effort_note='Dedicated study, no new Geant4: LANL per-angle yield (Nowicki 2017), 1.8 µs micropulses in 2.5 %-duty macropulses, time-of-flight window 0.2–2.75 MeV, singles and correlated events re-weighted from the N5 + N4 Geant4 runs. 4FP90L at 10 m: 8.4e-4 in 50 d (×1.8 past ATOMKI), statistics-limited.',
                       g4=[('Study: 4FP90L, 10 m, ToF 0.2–2.75 MeV', '90L_10m', ('lansce_wnr/out/wnr_reach.csv', {'gate': '0.2-2.75'})),
                           ('Study: 4FP90L, 10 m, 100 Hz upgrade', '90L_10m_100Hz', ('lansce_wnr/out/wnr_reach.csv', {'gate': '0.2-2.75'})),
                           ('Study: 4FP30R ICE-II, ~10 m', '30R_10m', ('lansce_wnr/out/wnr_reach.csv', {'gate': '0.2-2.75'}))],
                       links=[('slide note', 'https://dylan-neff.web.cern.ch/notes/lansce-wnr-x17-feasibility.html')],
                       next='Ask LANSCE: 90L beam time, room at 7–10 m, collimator and dump, γ flash at 90°, the current in 2027–28; Geant4 the γ flash in the Micromegas.',
                       contact='email drafted, not sent', updated='2026-10-21'),
    'gelina': dict(beam=('flux', 2.5e13 / (4 * math.pi * 1e6), 'ntof'), geom='2.5e13 n/s isotropic, 10 m (upper bound)', est='isotropic upper bound at 10 m',
                   sites=[('JRC Geel', 51.2177, 4.9739)], effort=2),
    'nelbe': dict(beam=('flux', 2.5e4, 'fission'), geom='2.5e4 n/cm²/s at the target', sites=[('HZDR', 51.0640, 13.9490)],
                  effort=2),
    'rpi': dict(beam=('bound', '≲', 'gelina', 1.0), sites=[('RPI', 42.7300, -73.6800)], effort=1),
    'kurns_linac': dict(beam=('bound', '≲', 'gelina', 1.0), sites=[('KURNS', 34.3900, 135.3500)], effort=1),
    'jparc_annri': dict(beam=('bound', '≲', 'csns_backn', 1.0), sites=[('J-PARC MLF', 36.4500, 140.6040)], effort=1),
    'iren': dict(beam=None, sites=[('JINR', 56.7400, 37.1900)], effort=1),
    # ---- fast CW
    'frm2_medapp': dict(beam=('flux', 3.2e8, 'fission'), geom='3.2e8 n/cm²/s at the irradiation position (field up to 20 × 30 cm)',
                        sites=[('FRM II', 48.2660, 11.6760)], effort=4,
                        effort_note='Dedicated study with its own Geant4 beam background (fission neutrons + reactor γ, re-weighted from broad-band runs N5/G5/G6): 4.2e-4 in 50 d, ×3.6 past ATOMKI; γ-limited, beam throttled ×0.3.',
                        g4=[('Geant4 soft-beam (standard filters, γ/n = 1)', 'medapp_std'), ('Geant4, γ/n = 3', 'medapp_g3')],
                        links=[('slide note', 'https://dylan-neff.web.cern.ch/notes/frm2-medapp-x17-feasibility.html')],
                        next='Ask FRM II: restart date, space for the arms in MEDAPP/NECTAR, γ field at the cell, beam time.',
                        contact='email drafted, not sent', updated='2026-10-20'),
    'birmingham': dict(beam=('flux', 4.8e12 / 4e4, 'li7pn'), geom='> 3e13 n/s, target shielded, capsule 2 m away (realistic)', est='the 0° yield (×2 the 4π average) is an estimate; no collimated port exists yet',
                       scen=[('unshielded, 1 m', ('flux', 4.8e12 / 1e4, 'li7pn'))],
                       sites=[('Birmingham', 52.4500, -1.9300)], effort=4,
                       effort_note='Full Geant4 study (27 Oct): five ³He targets, the room, a simulated shield wall, DREAM, quenched scintillator loads, pile-up. 30 bar cell (87 L ³He): 5.5e-4 in 50 d, 6.7 d to ATOMKI at 30 mA (big plastics; statistics only, ~19 d with a floating background shape, ~50 d as built; the room/wall term rests on 1-3 MC events, 10 Nov), with +10 cm Pb + 10 cm borated PE on the wall exit; 1 bar balloon 247 d, n_TOF capsule 58 d. Room return and wall leakage dominate; MM occupancy from neutron recoils is the open risk. Target engineering plan (29 Oct, he3_target/): build C is under-sized for a pressure code but the code-sized version costs ~8 % in days; baseline 30 bar R 4 Al-lined CFRP, 62 L ³He, ~7 d (est), PED Cat I; closed cryopump fill/recovery loop; ³He not consumed (borrow it); gas mildly tritiated (~1 MBq).',
                       g4=[('Study: 30 bar cell, room + Pb/PE wall (Geant4, 27 Oct)', 'c30', ('birmingham/out/geant/combo/dashboard_reach.csv', {})),
                           ('Study: n_TOF capsule', 'cap500', ('birmingham/out/geant/combo/dashboard_reach.csv', {})),
                           ('Study: 1 bar mylar balloon R 10', 'bal10', ('birmingham/out/geant/combo/dashboard_reach.csv', {})),
                           ('Geant4 soft-beam, beam only (20 Oct)', 'bham_28_2m_pb5')],
                       links=[('target + background (Geant4)', 'https://dylan-neff.web.cern.ch/notes/birmingham-target-geant.html'),
                              ('first study', 'https://dylan-neff.web.cern.ch/notes/birmingham-x17-feasibility.html'),
                              ('³He target engineering', 'https://dylan-neff.web.cern.ch/notes/he3-target-engineering.html')],
                       next='Ask Birmingham: the real wall, room and where a port and a dump could go; pressure-systems and RPA rules for a ³He cell. Ask ISIS/ILL for a ³He loan; n_TOF for the capsule maker. Geant4: code-sized 30 bar R 4 cell, 200 bar R 2 tube with a Ø4 cm beam, a stepped lined collimator.',
                       contact='email drafted, not sent', updated='2026-10-29'),
    'saraf': dict(beam=('flux', 1e10 / 2500, 'keV'), geom='LiLiT, ~1e10 n/sr/s, capsule 0.5 m away', est='LiLiT yield into the forward cone estimated (~1e10 n/sr/s)',
                  scen=[('Phase II, d(40) 5 mA', ('flux', 100 * 3.518e8 / 50.0, 'nfs'))],
                  sites=[('SARAF', 31.9050, 34.6990)], effort=2),
    'franz': dict(beam=('flux', 7e10 / 2500, 'keV'), geom='~7e10 n/s forward (design), 0.5 m', est='design current; the 2 MeV stage is not built', sites=[('Frankfurt', 50.1730, 8.6300)],
                  effort=4,
                  effort_note='Dedicated study with the shared Geant4 soft-beam background (N5/G5/G6 re-weighted to near-threshold ⁷Li(p,n), thin Li, duty factor): 3.3e-4 in 50 d at the design 20 mA DC, 0.5 m, ties Birmingham; at today\'s licence (< 5 % duty) 2.2e-3. Not yet run at 2 MeV.',
                  g4=[('Study: design 20 mA DC, 2.0 MeV, thin Li, 0.5 m', 'franz_2000_thin_pb0', ('franz/out/franz_reach.csv', {'scen': 'design', 'dist_m': 0.5})),
                      ('Study: licence (10 mA × 5 % duty), 2.0 MeV, 0.5 m', 'franz_2000_thin_pb0', ('franz/out/franz_reach.csv', {'scen': 'licence', 'dist_m': 0.5}))],
                  links=[('slide note', 'https://dylan-neff.web.cern.ch/notes/franz-x17-feasibility.html')],
                  next='Ask FRANZ: 2 MeV and neutrons yet? the path to DC; the Li target as built; hall space 0.5–1 m downstream; 2.2 MeV possible?',
                  updated='2026-10-21'),
    'lenos': dict(beam=('bound', '≈', 'birmingham', 1.0), sites=[('LNL', 45.3530, 11.9480)], effort=1,
                  next='Ask LNL whether LENOS is still planned.'),
    'bepn_cyc': dict(beam=('flux', 1e13 / 1e4, 'bepn'), geom='1e13 n/sr/s at 1 mA (guess), 1 m', est='the ⁹Be(p,n) thick-target yield and spectrum are guesses; no table found',
                     sites=[('NPI Řež', 50.1800, 14.3600), ('KURNS', 34.3900, 135.3500), ('Southern Tohoku', 37.3900, 140.3600),
                            ('Kansai BNCT', 34.8500, 135.6000)], effort=4,
                     effort_note='Dedicated study: ENDF/B-VIII.0 thick-Be beam model (checked to 1 % on two published yields) + Geant4 soft-beam background re-weighted. NPI Řež TR-24, 18 MeV, 0°, 2 m: 8.7e-4 in 50 d (×1.7 past ATOMKI), DREAM-limited by fast-neutron legs; ×2.6 behind Birmingham.',
                     g4=[('Study: NPI TR-24, 18 MeV, 0°, 2 m', 'npi18_0_2m', ('bepn_cyclotron/out/bepn_reach.csv', {})),
                         ('Study: KURNS HM-30, 30 MeV / 1 mA, 130°, 2 m', 'kur30_130_2m', ('bepn_cyclotron/out/bepn_reach.csv', {}))],
                     links=[('slide note', 'https://dylan-neff.web.cern.ch/notes/bepn-cyclotron-x17-feasibility.html')],
                     next='Ask NPI: is the high-power Be converter running, at what current at 18 MeV, and is there a port through the TR-24 vault wall? Or the U-120M H⁻ current on the collimated thick-Be station.',
                     updated='2026-10-21'),
    'dd_gen': dict(beam=('flux', 3e11 / (4 * math.pi * 250 ** 2), 'dd'), geom='3e11 n/s, shielded, 2.5 m',
                   scen=[('unshielded, 1 m', ('flux', 3e11 / (4 * math.pi * 1e4), 'dd'))],
                   sites=[('Phoenix, Madison', 43.0700, -89.3600)], effort=2,
                   next='Ask Phoenix/SHINE about D-D above 1e12 n/s.'),
    'dt_gen': dict(beam=('flux', 4.6e13 / (4 * math.pi * 1e4), 'dt'), geom='4.6e13 n/s, 1 m',
                   sites=[('SHINE, Janesville', 42.6800, -89.0200), ('FNG Frascati', 41.8200, 12.6700)], effort=2),
    'maria_conv': dict(beam=None, sites=[('NCBJ Świerk', 52.1000, 21.3500)], effort=1),
    # ---- fast mono, low current
    'demokritos': dict(beam=('pairs', 504.0, 'tpn2'), geom='³H(p,n) at 2 MeV, lab flux, capsule 1.7 cm from the target, per µA',
                       study_days=[('Study: ³H(p,n) 2 MeV, lab flux, 1 µA, capsule 1.7 cm', 12600.0)],
                       sites=[('Demokritos', 37.9990, 23.8170)], effort=3,
                       effort_note='Neutron route: analytic study, closed (34 years to 3σ). The proton route p + ³H has a Geant4 study.',
                       links=[('Why the neutron beams are closed', '../notes/demokritos-neutron-beam.html'),
                              ('Proton route (Geant4)', '../notes/demokritos-x17-feasibility.html')],
                       next='Neutrons: none. Protons: systematics at S/B ≈ 1 %.', updated='2026-10-19'),
    'lnl_cn': dict(beam=('bound', '≲', 'demokritos', 4.0), sites=[('LNL', 45.3530, 11.9480)], effort=4,
                   effort_note='Geant4 study of the proton route, ⁷Li(p,e⁺e⁻)⁸Be (not neutrons): the ATOMKI ratio at 3σ in 1.0 d (big plastics) / 17 d (as built) at 1 µA; as built needs the liquid scintillators repaired.',
                   links=[('The LNL study', 'lnl.html'), ('3D: the arms around a Li target', 'lnl-setup-3d.html'),
                          ('The lithium target: what stopped LNL 2023–24', '../notes/lnl-lithium-target.html'),
                          ('Target options: Li on diamond', '../notes/lnl-target-options.html'),
                          ('Target design, open questions (interactive)', 'lnl-target.html'),
                          ('3D: the photographed beam line in the arms', 'lnl-beamline.html'),
                          ('Target designs in Geant4: dome vs window', '../notes/lnl-target-shapes.html'),
                          ('All target designs compared (slides)', '../notes/lnl-target-compare.html'),
                          ('His ogive in Al with a Cu liner (slides)', '../notes/lnl-cu-liner.html')],
                   next='Design review 11 Nov (lnl/target/TARGET_REVIEW.md), a proposal not yet agreed with Pierfrancesco: nobody deposits Li in a beam pipe and we do not need it '
                        '(LNL already rolls 20 µm Li and presses it on Cu); the Al ogive + Cu patch + masked evaporated Li stacks three new steps for ×1.0–1.7 as built; '
                        'a 20 µm Li film half turned to LiOH by residual water puts 52 % of the γ₀ on the 441 keV resonance at 1.10 MeV, so use 10–12 µm; drop Be (no supplier), '
                        'the Mo stops (x-rays, 19–45 %/arm/µA) and the diamond (nothing gained at 1 W). Proposed instead: a one-piece Al end cap with a flat 45° face, '
                        '0.4–0.5 mm, a flat Cu stop and pressed Li (not yet in Geant4). '
                        'Target days corrected 10 Nov (reference fit, background shape floating, MC-safe; FEASIBILITY_SIM §19): the as-built days of the target shapes '
                        'were a Monte Carlo artefact. Cu ogive 6 d (liquid repaired) / 11 d (liquid as at n_TOF) as built, 1.4 d big plastics; Al ogive + Cu liner '
                        '4.4 / 8.7 d and 0.43 d; 1 µA, the documented current at 1.0–1.1 MeV; the pulsed beam is a cross-check. '
                        'Proposal for Pierfrancesco (Geant4 L12, 4 Nov): keep his ogive, make it in Al 6061-T6 0.35–0.4 mm, put ≥ 12 µm Cu (along the beam) only over the tip '
                        '(r ≤ 8–10 mm) and 20 µm Li through a mask r ≤ 4 mm, both laid from the beam axis: σ68 10.5° (his Cu ogive 18.5°), 0.43 d/µA (his 1.5), EPC 3 % (22 %), '
                        '590 legs/s (1630). Price: Cu K x-rays in the MM, 12 %/arm/µA through 0.3 mm Al, 2.5 % through 0.4 mm. Line-of-sight Li removes the flank 17.64 MeV problem. '
                        'Geant4 PIXE: Mo K ×2 the earlier estimate (the Mo designs\' MM occupancies were ×2 low). Ask the spot size and the thin-film lab. '
                        'Earlier, Geant4 L11 (27 Oct, big plastics, 1.10 MeV, days per µA to 3σ at ATOMKI): Pierfrancesco\'s ogive in Be 300 µm + Mo liner is the fastest target '
                        'on the table (0.18 d; Al 300 + Mo 0.38; Cu 1.4, vs 3.2 for his Cu hemisphere); our 45° window matches the flat design once its Ø20 end piece is Be instead '
                        'of Al (0.22 d); a wide adapter is worse (0.40): the tube can only be made lighter, not moved out of view. The Be+Mo hemisphere rescues his cup (0.37). '
                        'The ogive\'s flank Li gives ×2.2 γ₀ per proton but 28 % of it at 17.64 MeV (69 % at 1.03 MeV): settle the Li on the flank / a mask and the spot size with him. '
                        'Earlier (L10):  the 45° Ø20 diamond window (200–300 µm, Ti rings, Mo 8 µm) gives 0.31 d/µA '
                        '(big plastics), Pierfrancesco\'s Cu hemisphere 3.2 d/µA (every lepton crosses the shell; EPC 46 % of B): build the window. '
                        '(All days: reference fit, 1 µA, 10 Nov.) '
                        'DREAM copes with the single-arm output prescaled (P 5–10 at 1 µA); the scintillators do not saturate (478 keV below threshold). '
                        'Watch the window\'s Mo K x-rays in the MM (16 %/arm/µA, est.) and fluorine at the Li/stop interface at 1.10 MeV. '
                        'Ask the grey flange material and how the Mo is cleaned; bench-test H blistering and Li adhesion. '
                        'His 27 Oct CAD sketch is a pointed 200 µm ogive (better than the hemisphere, still Cu): ask its material, the Ø50 mount, and the beam spot (441 keV on the flank).',
                   updated='2026-11-11'),
    'mono_labs': dict(beam=('bound', '≈', 'demokritos', 1.0),
                      sites=[('PTB', 52.2950, 10.4600), ('NPL', 51.4250, -0.3420), ('TUNL', 36.0010, -78.9400),
                             ('Ohio Edwards', 39.3240, -82.1000), ('PKU', 39.9900, 116.3100), ('Tohoku FNL', 38.2550, 140.8450),
                             ('Kyushu', 33.5970, 130.2180), ('AIST', 36.0600, 140.1300)], effort=1),
    'amande': dict(beam=('pairs', 504.0 * 5.9e8 * 3 / (4 * math.pi) / 2.9e6, 'tpn2'),
                   geom='5.9e8 n/s into 4π (Ti-T, 2 MeV), ×3 forward at 0°, scaled from the Demokritos 1.7 cm geometry',
                   est='forward factor ×3 and the 1.7 cm geometry are estimates; routine running is half the maximum yield',
                   study_days=[('Scaled from Demokritos: 12 600 d / 49 (est.)', 12600.0 / (5.9e8 * 3 / (4 * math.pi) / 2.9e6))],
                   sites=[('Cadarache', 43.6870, 5.7620)], effort=2,
                   effort_note='Quick look (2026-10-22): scaled from the Demokritos neutron study. ×~50 the Demokritos lab flux, '
                               'so ~260 d to 3σ (12 600 d / 49) at the maximum yield with the capsule at the target: closed, '
                               'like every mono-energetic lab source. As a proton machine (2 MV Tandetron, Ti-T, Li) it is on '
                               'the proton dashboard.',
                   links=[('Proton dashboard', 'proton-facilities.html#map/irsn_amande'),
                          ('Why mono-energetic neutron beams are closed', '../notes/demokritos-neutron-beam.html')],
                   next='Neutrons: none. Protons: ask ASNR the DC current at 0.9-1.1 MeV and Ti-T availability.',
                   updated='2026-10-22'),
    'licorne': dict(beam=('bound', '≲', 'demokritos', 1.0), sites=[('IJCLab', 48.6990, 2.1730)], effort=1),
    # ---- high energy, future
    'high_e_qmn': dict(beam=None, sites=[('TSL', 59.8400, 17.6500), ('iThemba', -34.0240, 18.7180), ('RCNP', 34.8210, 135.5220)],
                       effort=1),
    'isis_chipir': dict(beam=None, sites=[('ISIS', 51.5720, -1.3150), ('LANSCE', 35.8740, -106.3240)], effort=1),
    'ifmif_dones': dict(beam=None, sites=[('Granada', 37.0600, -3.7600)], effort=1),
    'nephir': dict(beam=('bound', '≈', 'ganil_nfs', 1.0), sites=[('LNL', 45.3530, 11.9480)], effort=1),
    'csns2': dict(beam=('flux', 1.8e7 * 5.0, 'backn'), geom='500 kW', sites=[('CSNS', 22.9600, 113.9000)], effort=2),
    'ess_fast': dict(beam=None, sites=[('ESS', 55.7339, 13.2500)], effort=1),
    'minerva': dict(beam=None, sites=[('SCK CEN', 51.2180, 5.0900)], effort=1),
}

# 2026-11-09: six dedicated studies, no new Geant4 (shared engine, beam-only; expect ~×1.7 worse with a room, as at Birmingham).
# The first g4 row is what ranks a facility, so a real beam goes before a hypothetical one.  Rule for now: only existing beams, no outreach.
_NOTE = 'https://dylan-neff.web.cern.ch/notes/'
_NO = 'not contacted (hold, 2026-11-09)'
EXTRA['bnct_accel'].update(effort=3, updated='2026-11-09', contact=_NO,
    sites=EXTRA['bnct_accel']['sites'] + [('Nagoya', 35.1540, 136.9640)],
    effort_note='Dedicated study (engine, no own Geant4): moderated Li port with its real contamination (ESTIMATE) 1.3e-3, 39 d, DREAM-limited; a bare Li target is ×2.5 better but hospital machines keep it inside the moderator.',
    g4=[('Study: moderated Li port, 1e9, 40 cm', 'mod_li_iaea_iaea1e9_40cm_cell', ('bnct_accel/out/bnct_reach.csv', {})),
        ('Study: bare Nagoya class 15 mA, 2 m, 5 cm Pb (BSA off, hypothetical)', 'nagoya_28_15_2m_pb5', ('bnct_accel/out/bnct_reach.csv', {}))],
    links=[('slide note', _NOTE + 'bnct-accel-x17-feasibility.html')],
    next='Only if a research Li machine (Nagoya NUANS) can run without the moderator.')
EXTRA['bnct_reactor'].update(effort=3, updated='2026-11-09', contact=_NO,
    effort_note='Dedicated study (engine; sub-keV by a proxy below the N5 edge): LVR-15 measured beam 1.05e-3, 25 d; ×10 on the sub-keV background gives ~3e-3.',
    g4=[('Study: LVR-15 BNCT beam, 35 cm from exit', 'lvr15', ('reactor_fast/out/rf_reach.csv', {'variant': 'subkev'})),
        ('Study: THOR 1 MW, design values', 'thor_1mw', ('reactor_fast/out/rf_reach.csv', {'variant': 'subkev'}))],
    links=[('slide note', _NOTE + 'reactor-fast-x17-feasibility.html')],
    next='Backup: LVR-15 is the operating one. Geant4 N5 extended below 1 keV would settle it.')
EXTRA['tapiro'] = dict(beam=('flux', 1.64e8, 'fission'), geom='ESTIMATE: 1.6e8 n/cm²/s at 2.7 m through an open channel that does not exist', est='source calculated (Rosa 2009), view factor 0.5 estimated, no such channel exists',
    sites=[('ENEA Casaccia', 42.0449, 12.3024)], effort=3, updated='2026-11-09', contact=_NO,
    effort_note='Concept in the engine: open core-view channel + 5 cm Pb 4.8e-4, 5.1 d; needs a reactor modification, so not an existing beam.',
    g4=[('Study: open channel + 5 cm Pb (concept)', 'tapiro_open_pb5', ('reactor_fast/out/rf_reach.csv', {'variant': 'subkev'}))],
    links=[('slide note', _NOTE + 'reactor-fast-x17-feasibility.html')], next='Enquiry on hold.')
EXTRA['saraf'].update(effort=3, updated='2026-11-09', contact=_NO,
    effort_note='Dedicated study (engine): near threshold was the wrong operating point. Thick Li at 4 MeV, 1 mA, 1 m would give 3.5e-4; no such beam today.',
    g4=[('Study: LiLiT as ran, 1.925 MeV, 1.5 mA, 0.5 m', 'lilit_1925_pb0', ('saraf/out/saraf_reach.csv', {'scen': 'as_ran', 'dist_m': 0.5})),
        ('Study: thick Li, 4 MeV, 1 mA, 1 m (no such beam today)', 'lilit_4000_pb0', ('saraf/out/saraf_reach.csv', {'scen': 'phaseI', 'dist_m': 1.0}))],
    links=[('slide note', _NOTE + 'saraf-x17-feasibility.html')], next='Watch Phase II commissioning.')
EXTRA['lenos'].update(effort=3, updated='2026-11-09', contact=_NO,
    effort_note='Dedicated study: no high-current LENOS will exist at Legnaro, its RFQ goes to Caserta. CN today: 1.1e-2 at 3.3 µA.',
    g4=[('Study: CN 3.3 µA, 3.0 MeV thin-stop Li, 20 cm', 'cn_3000_thin', ('lnl_neutrons/out/lnl_neutrons_reach.csv', {'scen': 'authorised', 'D_cm': 20, 'variant': 'base'})),
        ('Study: LENOS design, 7.3e10 n/s forward, 20 cm (will not be built)', 'lenos_20cm', ('lnl_neutrons/out/lnl_neutrons_other_reach.csv', {}))],
    links=[('slide note', _NOTE + 'lnl-neutrons-x17-feasibility.html')], next='Nothing unless LNL plans a mA source.')
EXTRA['nephir'].update(effort=3, updated='2026-11-09', contact=_NO,
    effort_note='NEPIR phase 0 is ≤ 1 µA at 70 MeV, far above the window; SPES has a pit-floor crack. A hypothetical 35 MeV port gives 2.1e-3.',
    g4=[('Study: hypothetical SPES 35 MeV, 750 µA on Be, 130°, 2 m', 'spes35_130_2m', ('lnl_neutrons/out/lnl_neutrons_other_reach.csv', {}))],
    links=[('slide note', _NOTE + 'lnl-neutrons-x17-feasibility.html')], next='Nothing for X17.')
EXTRA['anthem_caserta'] = dict(beam=None, sites=[('Caserta', 41.0730, 14.3330)], effort=3, updated='2026-11-09', contact=_NO,
    effort_note='Engine on the design Be source. The published 1.7e-4 assumes a bare 30 mA view; shown here at 1-3 mA. Add ~×1.7 for the room. Only one target + BSA is described; a 36 m² research room exists on the plan.',
    g4=[('Study: 1 mA, 0°, 2 m (bare view, hypothetical)', 'anthem1_0_2m', ('lnl_neutrons/out/lnl_neutrons_other_reach.csv', {})),
        ('Study: 3 mA, 0°, 2 m (bare view, hypothetical)', 'anthem3_0_2m', ('lnl_neutrons/out/lnl_neutrons_other_reach.csv', {}))],
    links=[('slide note', _NOTE + 'lnl-neutrons-x17-feasibility.html')], next='Revisit when built: does the research branch get a target, and are physics users allowed?')
EXTRA['dd_gen'].update(effort=3, updated='2026-11-09', contact=_NO,
    effort_note='Dedicated study (engine + ESTIMATE terms): 3e11 n/s at 35 cm behind a shadow shield 6.5e-4, 9.5 d; correlated background at 2.45 MeV unresolved. No user programme: a machine would have to be bought, out of scope.',
    g4=[('Study: 3e11 n/s, 50 cm', 'phoenix_3e11_50cm_shadow_full', ('dd_sources/out/dd_reach.csv', {})),
        ('Study: 3e11 n/s, 35 cm', 'phoenix_3e11_35cm_shadow_full', ('dd_sources/out/dd_reach.csv', {}))],
    links=[('slide note', _NOTE + 'dd-sources-x17-feasibility.html')], next='Closed unless an existing 3e11 n/s machine can be used.')
EXTRA['csns_backn'].update(effort=3, updated='2026-11-09', contact=_NO,
    effort_note='Dedicated time-of-flight study: the wall is one DREAM readout per 25 Hz pulse. Today 3.0e-3; 9.4e-4 at ES#2 with an untested whole-window readout and a small flash.',
    g4=[('Study: ES#2, 185 kW, today\'s DAQ', 'backn_es2_185', ('pulsed_white/out/pw_reach.csv', {})),
        ('Study: ES#2, whole-window readout (untested mode)', 'backn_es2_185_fw', ('pulsed_white/out/pw_reach.csv', {}))],
    links=[('slide note', _NOTE + 'pulsed-white-x17-feasibility.html')], next='Bench-test a ~150-sample beam-synchronous DREAM readout; Geant4 the flash with Pb.')
EXTRA['gelina'].update(effort=3, updated='2026-11-09', contact=_NO, beam=('flux', 3.4e13 / (4 * math.pi * 1e6), 'ntof'),
    geom='3.4e13 n/s isotropic, 10 m (upper bound)',
    effort_note='Dedicated time-of-flight study: 10 m upper bound 3.0e-3 with a 0.87 µs flash cut, 1.2e-3 with no flash loss; below WNR.',
    g4=[('Study: 10 m, upper bound, 0.87 µs flash cut', 'gelina_10m', ('pulsed_white/out/pw_reach.csv', {})),
        ('Study: 10 m, upper bound, no flash loss', 'gelina_10m_nf', ('pulsed_white/out/pw_reach.csv', {}))],
    links=[('slide note', _NOTE + 'pulsed-white-x17-feasibility.html')], next='None: dominated by WNR.')
EXTRA['lansce_wnr']['est'] += '; 9 Nov caveat: the measured 0.87 µs chamber recovery, not applied in this study, would move 8.4e-4 to 1.8e-3 (pulsed_white/)'
EXTRA['lansce_wnr']['updated'] = '2026-11-09'

EXTRA['birmingham']['next'] = 'FOCUS of the neutron route (decision 2026-11-09). Next (10 Nov): a biased room/wall Geant4 run and a x50-100 IPC run. ' + EXTRA['birmingham']['next']
EXTRA['birmingham']['updated'] = '2026-11-10'
for _k, _t in (('bepn_cyc', 'Shortlisted backup (2026-11-09). '), ('bnct_reactor', 'Shortlisted backup, LVR-15 (2026-11-09). '), ('lansce_wnr', 'Shortlisted backup (2026-11-09), to restate with the flash cut. '), ('csns_backn', 'Shortlisted backup (2026-11-09), needs a new DREAM readout. ')):
    EXTRA[_k]['next'] = _t + EXTRA[_k]['next']
    EXTRA[_k]['updated'] = '2026-11-09'
EXTRA['lnl_cn']['next'] = 'Note: in Feb 2026 the LNL director raised replacing AN2000 and CN with one machine (lnl/NOTE_CN_AN2000_REPLACEMENT.md). ' + EXTRA['lnl_cn']['next']

# Beam-time calls (PACs), checked 2026-11-13; the full list is on the funding page's Timeline tab (funding/schemes.py BEAM).
_FUND = ('Beam-time calls (all facilities)', 'funding.html#tl')
for _k, _t in (('lnl_cn', 'BEAM TIME: LNL PAC call open, proposals by 15 Dec 2026 (moved from 10 Dec) (PAC 25-29 Jan 2027; CN and AN2000 accepted; next call probably ~a year later). '),
               ('birmingham', 'BEAM TIME: no PAC; direct request to the facility (energy@contacts.bham.ac.uk); beam paid by the NNUF access scheme (UK applicant; next round not announced). '),
               ('ganil_nfs', 'Beam time: GANIL PAC once a year (2 Oct 2026 closed, PAC 23-24 Nov 2026); next ~1 Oct 2027. '),
               ('ill_pf1b', 'Beam time: ILL rounds mid-Feb (expected 2027) and 15 Sep; EBTA yearly from 2027. '),
               ('ntof_ear2', 'Beam time: INTC 10-11 Feb, 19-20 May, 3-4 Nov 2027 (deadlines ~4-6 weeks before). '),
               ('lansce_wnr', 'Beam time: yearly call, ~Feb 2027 for the 2027 cycle. ')):
    EXTRA[_k]['next'] = _t + EXTRA[_k].get('next', '')
    EXTRA[_k].setdefault('links', []).append(_FUND)
for _k in ('lnl_cn', 'birmingham'):
    EXTRA[_k]['updated'] = '2026-11-13'

# 2026-11-18: emailed Pierfrancesco about a short test-run proposal for this call (lnl/FACILITY.md, PAC call).
EXTRA['lnl_cn']['next'] = ('TEST RUN (18 Nov): emailed Pierfrancesco proposing a short test-run request to this PAC (one Micromegas module + a scintillator layer on a '
                           '⁷Li(p,γ) target: detector and trigger in the beam environment, backgrounds and rates, the Li target), as a step before the full proposal; '
                           'asked whether a test request fits the PAC, whether he would be local contact / co-proponent, and what period the allocation covers. ') + EXTRA['lnl_cn']['next']
EXTRA['lnl_cn']['updated'] = '2026-11-18'

# 2026-11-18 (evening): Pierfrancesco's answer; the feasibility study is being written in the new repo lnl_x17.
EXTRA['lnl_cn']['next'] = ('PROPOSAL (18 Nov): Pierfrancesco says ask for an X17 feasibility study, ~8 days, measuring in H2 2027 (he makes the informal contact; '
                           'co-proponents Massimi, Mengoni, Gervino, Gustavino, Cosentino). Set-up: two opposite arms (MM A + B, 2 SiPM walls, small plastics), '
                           'AN2000 for the 441 keV calibration. Scaling estimate: 5 d at 1.10 MeV give an expected 90 % limit of 1.5-1.8 x R(ATOMKI), 0.8-0.9 x with two '
                           'liquid cells. Draft, plan and page in repo lnl_x17; submit by 9 Dec. ') + EXTRA['lnl_cn']['next'].split('TEST RUN (18 Nov)')[0] + \
                          'TEST RUN (18 Nov)' + EXTRA['lnl_cn']['next'].split('TEST RUN (18 Nov)', 1)[1]
# 2026-12-16: the two LNL pages merged into one (lnl-test-items.html; lnl-feasibility.html redirects)
EXTRA['lnl_cn']['links'] = [('Two-arm test and Phase 2: plan, reach, items, budget, 3D model (interactive)', 'lnl-test-items.html')] + EXTRA['lnl_cn']['links']

# 2026-11-19: the two-arm run simulated (lnl_x17 sim2arm).
EXTRA['lnl_cn']['next'] = ('GEANT4 TWO ARMS (19 Nov): 5 d at 1.10 MeV, 11 um Li: expected 90 % limit 0.9-1.2 x R(ATOMKI) with liquid cells, '
                           '1.8 x without (MEG II 2.07 x); an ATOMKI-size signal at 0.7-1.4 sigma. Plan: vertical cosmic nights before the beam, '
                           'horizontal arms for the beam, 441 keV one day. ') + EXTRA['lnl_cn']['next']
EXTRA['lnl_cn']['updated'] = '2026-11-19'
EXTRA['lnl_cn']['links'] = [('Two-arm run simulated (note)', 'https://dylan-neff.web.cern.ch/notes/lnl-two-arm-run.html')] + EXTRA['lnl_cn']['links']

# 2026-11-20: the two-arm run redone with the BUILT Cu hemisphere (lnl_x17 sim2arm, run L18).
EXTRA['lnl_cn']['next'] = ('CORRECTED (20 Nov): the 19 Nov two-arm numbers used the Cu ogive (not built). With the built Cu hemisphere '
                           '(R 11 mm, 300 um): 5 d at 1.10 MeV, 11 um Li give an expected 90 % limit of 2.35 x R(ATOMKI) with liquid cells, '
                           '3.1 x as at n_TOF, 4.3 x without (MEG II 2.07 x); a lighter Al end piece ~0.6-0.8 x (estimate). The holder decides '
                           'whether slot 1 is a physics limit or a feasibility test. ') + EXTRA['lnl_cn']['next']
EXTRA['lnl_cn']['updated'] = '2026-11-20'

# 2026-11-25: the lighter Al holder simulated in two arms (lnl_x17 sim2arm/R10_AL_OGIVE.md).
EXTRA['lnl_cn']['next'] = ('25 Nov: the lighter Al end piece (Al ogive + Cu liner) simulated in two arms from its own x30 tables: '
                           '0.88 x R(ATOMKI) in 5 d with liquid cells, 1.19 x as at n_TOF, 1.70 x without (21 d to 3 sigma); '
                           'the 0.6-0.8 x scaling was optimistic. The PAC proposal (deadline 10 Dec) is drafted on Overleaf. ') + EXTRA['lnl_cn']['next']
EXTRA['lnl_cn']['updated'] = '2026-11-25'

# 2026-11-25: the CN instead of AN2000 (lnl_x17 slot1_feasibility/CN_BEAM.md).
EXTRA['lnl_cn']['next'] = ('CN, NOT AN2000 (25 Nov): AN2000 is probably not available. The allocation is 8 days: the proposal asks 8 CN working days at 1 uA '
                           '(8 h of beam each assumed): 46 h at 1.10 MeV give 3.8 x R(ATOMKI) with the built hemisphere (2.35 x with 24-hour days), '
                           'one day of H2+ at 0.883 MV for the 441 keV calibration (else 1.10 MeV). 4 uA (an ask) would give 1.7 x (2.0 x with the L19 external conversions, 26 Nov). ') + EXTRA['lnl_cn']['next']
EXTRA['lnl_cn']['updated'] = '2026-11-25'

# 2026-11-25 (later): the call schedules only to July, so the run moves to June-July 2027.
EXTRA['lnl_cn']['next'] = ('JUNE-JULY 2027 (25 Nov): the Jan 2027 call allocates beam from 20 Feb to 30 Jul 2027 (the call page prints 2026; Pierfrancesco confirmed). '
                           'The proposal now asks for the 8 CN working days in June or July 2027, not H2 2027: both arms on cosmics by 14 May, install from 14 Jun, beam ~5-14 Jul (lnl_x17 slot1_feasibility/PLAN.md 5). ') + EXTRA['lnl_cn']['next']

# 2026-11-26 (evening): the CN runs 24/24; the request counts beam days (lnl_x17 slot1_feasibility/CN_BEAM.md top).
EXTRA['lnl_cn']['next'] = ('BEAM DAYS (27 Nov): 18 h of CN beam each; 2.8 x R(ATOMKI) in the run, 260 beam days to 3 sigma (lnl_x17 planning/two_arm_estimates.py). ') + EXTRA['lnl_cn']['next']
EXTRA['lnl_cn']['next'] = ('BEAM DAYS (26 Nov): the CN can run 24/24 incl. weekends (Pierfrancesco). Counted at 80 % operator efficiency (19.2 h of beam per beam day), '
                           'the 8 beam days give 5.9 beam days at 1.10 MeV: 2.75 x R(ATOMKI) with the built hemisphere and liquid cells (was 4.3 x for 8 working days of 8 h), '
                           '244 beam days to 3 sigma; ~1.3 x at 4 uA. ') + EXTRA['lnl_cn']['next']
# 2026-12-03: PF's proposal review.
EXTRA['lnl_cn']['next'] = ('PF REVIEW (3 Dec): request now 9 beam days (+1 for the accelerator energy calibration); cosmics one week in his lab, no beam time; '
                           'H2+ possible but at the CN limit (15 deg line test planned). Open: 9 beam days or 7 weekdays + a weekend; his new target. ') + EXTRA['lnl_cn']['next']
EXTRA['lnl_cn']['updated'] = '2026-12-03'
# 2026-12-09: INFN sign-off (lnl_x17 correspondence/2026-12-09_cosentino_go_ahead.md).
EXTRA['lnl_cn']['next'] = ('SUBMIT (9 Dec): the INFN co-proponents decided to submit (Gigi Cosentino). Digitizers from INFN groups, PMTs/HV/cables to be sourced, '
                           'DREAM loan to be signed by the LNL director (all unconfirmed). Pierfrancesco is ill, so Dylan submits by 10 Dec 23:59 CET. ') + EXTRA['lnl_cn']['next']
EXTRA['lnl_cn']['updated'] = '2026-12-09'
# 2026-12-10: submitted (lnl_x17 correspondence/2026-12-10_indico_submission.md).
EXTRA['lnl_cn']['next'] = ('SUBMITTED (10 Dec): Indico abstract #34 for the Jan 2027 PAC (25-29 Jan), 9 CN beam days; Dylan submitted for Pierfrancesco, who is ill. ') + EXTRA['lnl_cn']['next']
EXTRA['lnl_cn']['updated'] = '2026-12-10'

# A dated log for the page; newest first.
LOG = [
    ('2026-12-10', 'LNL slot 1: the proposal is submitted to the January 2027 LNL PAC (Indico abstract #34, 15 authors, 9 CN beam days). Dylan submitted it for Pierfrancesco, who is ill and could not; a note on the form says so (lnl_x17 correspondence/2026-12-10_indico_submission.md).', 'lnl_cn'),
    ('2026-12-10', 'LNL slot 1, X17 lifetime (runs TAU1/TAU2): at the ATOMKI τ = 4.9 ps the built Cu hemisphere reaches 3σ in 32 days instead of 267 days for a prompt decay; the Al ogive 23 instead of 32. The proposal numbers (prompt) are conservative. The hemisphere could also separate 4.9 ps from prompt at 3σ in ~80 live days (lnl_x17 lifetime/X17_LIFETIME_PLAN.md §6.1, §7.1).', 'lnl_cn'),
    ('2026-12-10', 'LNL slot 1: the proposal is final. Every co-proponent has answered or signed off; Mengoni gave his affiliation (Bologna University and INFN) on 10 Dec. The deadline moved to 15 Dec 2026, 23:59 CET. Dylan submits on Indico for Pierfrancesco, who is ill.', 'lnl_cn'),
    ('2026-12-09', 'LNL slot 1: the INFN co-proponents decided to submit the proposal (Gigi Cosentino, 9 Dec). They expect to find the digitizers among INFN groups and the PMTs, HV and cables somehow; the DREAM loan agreement needs the LNL director to sign. Pierfrancesco is ill, so Dylan submits by 10 Dec, 23:59 CET.', 'lnl_cn'),
    ('2026-12-03', 'LNL slot 1: Pierfrancesco reviewed the proposal. The request is now 9 beam days, one for the energy calibration of the accelerator; the 5.9 beam days at 1.10 MeV and the reach are unchanged. Cosmic rays are measured for a week in his laboratory before the beam time, using no beam time. H2+ at 0.883 MV is possible but at the limit of the CN; a one-day test on the 15 deg line is planned (lnl_x17 correspondence/2026-12-03_mastinu_proposal_review/).', 'lnl_cn'),
    ('2026-11-27', 'LNL slot 1: a beam day is now simply 18 h of CN beam (Dylan; was 24 h at 80 % = 19.2 h). The 8 beam days are 144 h; 106 h (5.9 beam days) at 1.10 MeV with the arms opposite give 2.8 x R(ATOMKI) (3.6 / 4.8 x as at n_TOF / no liquid), 260 beam days to 3 sigma. The proposal body may take 5 pages (LNL submission page), so the figures are full width and the references a standard list.', 'lnl_cn'),
    ('2026-11-26', 'LNL slot 1: Pierfrancesco says the CN can run 24 hours a day, weekends included. The request is now 8 beam days (24 h at 80 % operator efficiency, 19.2 h of beam): 5.9 beam days at 1.10 MeV give 2.75 x R(ATOMKI) with the built Cu hemisphere (3.5 / 4.6 x as at n_TOF / no liquid), 244 beam days to 3 sigma. Also: spot below 5 mm FWHM, 70 L of liquid scintillator, a BaF2 or NaI(Tl) γ monitor (lnl_x17 correspondence/2026-11-26_mastinu_cn_answers.md).', 'lnl_cn'),
    ('2026-11-26', 'LNL slot 1: the external conversions of the ⁸Be γ rays in the built Cu hemisphere simulated at 100 times the statistics (run L19, 3e10 γ, 6,000 clean condor jobs). They rested on 2 MC events; now 352. Their opening-angle shape is signal-like, so the 46 h at 1.10 MeV give 4.3 x R(ATOMKI) (was 3.8 x). A Li film known only to ±50 % moves this between 6.9 x and 3.55 x; an uneven film that turns into LiOH can reach the 441 keV resonance (lnl_x17 sim2arm/EPC_L19.md, slot1_feasibility/LI_THICKNESS.md).', 'lnl_cn'),
    ('2026-11-26', 'LNL slot 1: proposal and plan reworked with run L19 and the Li film study: 46 h limit 4.3 / 5.5 / 7.2 x R(ATOMKI), 6.9-3.6 x for a film 0.5-1.5 x as thick, the 441 keV day ~70 beam pairs of which a third external conversions (also the in-beam film thickness from the 1.10 MeV / 441 keV yield ratio). Checks: 4 uA 2.0 x, a 2.5 x cosmic rate 4.7 x. Open: the Al holder external conversions (2 MC events) and the Geant4 model of the opposite-arm conversions (lnl_x17 R13, R14).', 'lnl_cn'),
    ('2026-11-25', 'LNL: the January 2027 call allocates beam from 20 Feb to 30 Jul 2027 (Pierfrancesco confirmed; the call page prints 2026), so the slot-1 proposal asks for June or July 2027 instead of the second half of 2027. The plan moves forward by about ten weeks: both arms on cosmics by 14 May, installation at LNL from 14 Jun, the 8 working days from about 5 Jul (lnl_x17 slot1_feasibility/PLAN.md 5).', 'lnl_cn'),
    ('2026-11-25', 'LNL: AN2000 is probably not available, so the slot-1 proposal moves to the CN. The CN starts at 0.8 MV, so the 441 keV calibration needs an H2+ beam at 0.883 MV (two 0.441 MeV protons); it is requested as one conditional day. The allocation is 8 days and the CN runs on working days, mainly daytime: with 8 h of beam per day the run has 46 h at 1.10 MeV, so the expected limit is 3.8 x R(ATOMKI) with the built hemisphere (2.35 x with 24-hour days, 1.7 x at 4 uA) (lnl_x17 slot1_feasibility/CN_BEAM.md).', 'lnl_cn'),
    ('2026-11-25', 'LNL: the lighter target holder (Al ogive + Cu liner) simulated in two arms from its own Geant4 tables (x30 run L13): 5 d at 1.10 MeV give an expected 90 % limit of 0.88 x R(ATOMKI) with liquid cells, 1.19 x as at n_TOF, 1.70 x without; 21 d to 3 sigma. The earlier scaling (0.6-0.8 x) was optimistic. The PAC proposal was audited against the LNL call and rebuilt around three figures (1 abstract page + 4 pages).', 'lnl_cn'),
    ('2026-11-20', 'LNL: Pierfrancesco confirms the Cu hemisphere can be used (an engineering thesis on the holder is requested) and the liquid scintillator exists (cans to remake). The proposal now assumes two 2 cm liquid cells: 2.35 x R(ATOMKI) in 5 d. To study: thicker cells and wider ones from ~60 L that could replace the big plastics (lnl_x17 slot1_feasibility/LIQUID_CELLS.md).', 'lnl_cn'),
    ('2026-11-20', 'LNL: the two-arm reach redone with the Cu hemisphere that is built (R 11 mm, 300 um; new Geant4 run L18, x30 statistics). The 19 Nov numbers had used the Cu ogive of the 27 Oct sketch by mistake. The 300 um wall costs x6 in running time: 5 d at 1.10 MeV give 2.35 x R(ATOMKI) with liquid cells, about MEG II (2.07 x), not below the ATOMKI ratio. A lighter Al end piece would give ~0.6-0.8 x (estimate). The feasibility page has a new Predictions tab (Geant4 predictions of every observable, 3D Geant4 events).', 'lnl_cn'),
    ('2026-11-19', 'LNL: the two-arm feasibility run simulated (Geant4 reference fit on one arm pair, Cu hemisphere): 5 d at 1.10 MeV give an expected 90 % limit of 0.9-1.2 x R(ATOMKI) with liquid cells, 1.8 x without; an ATOMKI-size signal would show at 0.7-1.4 sigma. The old cosmic sample missed inclined muons (x57 too few for side arms); new run L15. Plan: vertical cosmic nights before the beam, horizontal arms for the beam.', 'lnl_cn'),
    ('2026-11-18', 'LNL: Pierfrancesco answered: propose an X17 feasibility study (~8 days, H2 2027) rather than a detector test. New repo lnl_x17 with the plan for two beam slots, the PAC proposal draft (LNL rules: 1-page abstract + 5 pages) and an interactive page for the first beam time. Two opposite arms on AN2000; expected 90 % limit in 5 days ~1.5 x ATOMKI (0.8 x with liquid cells), a scaling estimate.', 'lnl_cn'),
    ('2026-11-18', 'LNL: PAC call re-checked (deadline 10 Dec 2026, PAC 25-29 Jan 2027, CN and AN2000; the allocation period is not stated, last cycle beam started right after the PAC). Emailed Pierfrancesco proposing a short test-run request with a single Micromegas module and a scintillator layer on a Li target, as proof of concept for the full experiment and the funding proposals.', 'lnl_cn'),
    ('2026-11-13', 'Beam-time calls collected for the studied facilities (funding page, Timeline tab: a Beam time lane and a table). LNL: PAC call open, deadline 10 Dec 2026, PAC 25-29 Jan 2027, CN and AN2000 accepted. Birmingham: no PAC, access by direct request, beam paid by the NNUF access scheme (next round not announced). GANIL ~1 Oct 2027; ILL ~mid-Feb 2027; INTC Feb/May/Nov 2027; LANSCE ~Feb 2027; JRC Geel ~Feb 2027.', 'lnl_cn,birmingham,ganil_nfs,ill_pf1b,ntof_ear2,lansce_wnr,gelina'),
    ('2026-11-11', 'LNL target decks, the target page and the budget brought in line with the buildability review: every deck has a dated "where this stands" slide, the flat Al end cap at 45° is the proposal (days an estimate from the 45° window until Geant4 run L14 lands), the Cu ogive and the Cu-plated Al ogive are the fallbacks, Be / Mo / diamond and the thin-film chamber marked dropped; the budget lines are now end caps + Li metal + a fast valve (+3.5 k€). Runs L13 (as built, larger Monte Carlo) and L14 (the cap) are on lxplus.', 'lnl_cn'),
    ('2026-11-11', 'LNL target designs reviewed for buildability (lnl/target/TARGET_REVIEW.md; literature search on how Li targets are made at LNL and elsewhere). No laboratory deposits Li, Cu or Ti inside the beam pipe, and it is not needed: LNL already rolls Li to 20 µm and presses it on Cu. The Al ogive + Cu liner + masked evaporated Li needs three steps LNL has not shown, for ×1.0–1.7 as built (×2.4–3.5 only with big plastics). New: once half of a 20 µm Li film is LiOH the beam reaches the 441 keV resonance inside it (52 % of the γ₀ at 1.10 MeV), so 10–12 µm is the safe thickness. Be shells have no supplier, the Mo stops fail on x-rays at 1 µA, the diamond buys nothing at 1.1 W. Proposed: a one-piece Al end cap with a flat 45° face, a flat Cu stop and pressed Li (ray-trace only; Geant4 to do).', 'lnl_cn'),
    ('2026-11-10', 'LNL target shapes: the as-built days were a Monte Carlo artefact (a statistics-only fit on thin Monte Carlo). With the reference fit (background shape floating, made MC-safe), 1 µA, 1.10 MeV: the Cu ogive needs 6 d with the liquid scintillators repaired and 11 d with the liquid as it ran at n_TOF, as built, and 1.4 d with big plastics; the Al ogive with a Cu liner 4.4 / 8.7 d and 0.43 d. The ranking of the designs is unchanged. The documented current at 1.0–1.1 MeV is 1 µA on both machines; the pulsed beam is a cross-check.', 'lnl_cn'),
    ('2026-11-10', 'Birmingham: the days are statistics only (as for every facility here). With the LNL reference background-shape uncertainty (floating shape, fit in θ × |y| × n_down × E_sum) the 30 bar cell at 30 mA needs ~19 d with big plastics and ~50 d as built, against 6.7 and 30 d; the dashboard value stays 6.7 d, so the ranking is like for like but absolute days are optimistic (×1.7 to ×2.8). The room/wall background rests on 1-3 Monte Carlo events (one as-built room event weighs ~5,000× the IPC in the window and is removed only by an assumed 0.3 ns time-of-flight cut). Next: a biased room/wall run and a ×50-100 IPC run (birmingham/TARGET_GEANT.md §10).', 'birmingham'),
    ('2026-11-09', 'Neutron-route decision after the survey of all realistic options: focus on Birmingham (5.5e-4, 6.7 d, full Geant4), the only existing beam near the ATOMKI strength in days. Backups: NPI Řež cyclotron, LVR-15, LANSCE WNR, CSNS Back-n. Only existing beams count for now.', 'birmingham,bepn_cyc,bnct_reactor,lansce_wnr,csns_backn'),
    ('2026-11-09', 'Six more dedicated looks, all with the shared Geant4 engine and no new Geant4 (beam-only: expect about ×1.7 worse with a room). Existing beams: LVR-15 1.05e-3 (25 d), CSNS Back-n 3.0e-3 today, GELINA 3.0e-3, LNL CN 1.1e-2. Not existing beams: ANTHEM Caserta (6.6e-4 to 1.3e-3 at 1-3 mA, estimate; a research room exists on paper but no target is described for it), SARAF thick Li at 4 MeV 3.5e-4, TAPIRO open channel 4.8e-4, dedicated D-D 6.5e-4 (would have to be bought), bare-target BNCT 5.1e-4. A flash correction would move WNR from 8.4e-4 to 1.8e-3. Birmingham stays the lead.', 'bnct_accel,bnct_reactor,tapiro,saraf,lenos,nephir,anthem_caserta,dd_gen,csns_backn,gelina,lansce_wnr'),
    ('2026-11-04', 'LNL target, compromise design for Pierfrancesco (Geant4 run L12 + a Geant4 PIXE check): his ogive in Al 0.35–0.4 mm with ≥ 12 µm of Cu only where the beam stops (r ≤ 8–10 mm) and the Li masked to r ≤ 4 mm, both coated from the beam axis. The leptons see the Al: σ68 10.5° against 18.5° for his Cu ogive, 0.33 d/µA against 1.13 (big plastics, 1.10 MeV), shell conversion 3 % against 22 %. The cost is Cu K x-rays in the Micromegas, which a 0.4 mm wall cuts to 2.5 % per arm per µA. Line-of-sight Li removes the 17.64 MeV problem on the ogive\'s flank. Mo K x-ray yields are ×2 the earlier estimate.', 'lnl_cn'),
    ('2026-10-27', 'LNL target designs, Geant4 run L11: Pierfrancesco\'s CAD ogive simulated in full (exact profile; vertices on the tip and the flank). In Be 300 µm + Mo it is the fastest target on the table, 0.15 d/µA (big plastics, 1.10 MeV), σ68 7°; in Al 300 µm + Mo 0.26 d; in Cu 0.94 d (×2.6 better than his hemisphere, EPC 23 %). His cup in Be + Mo: 0.29 d. The 45° window on a Be end piece reaches the flat design\'s 0.22 d; a wide adapter is worse (0.37) because a tilted window\'s tube can only be made lighter, not moved out of the arms\' view. The ogive\'s flank Li doubles γ₀ per proton but puts 28–69 % of it at 17.64 MeV.', 'lnl_cn'),
    ('2026-10-27', 'LNL: practical check of every target design (TARGET_OPTIONS §21, ESTIMATE): 1 bar margins, heat, cost and lead time. The 45° diamond window (300 µm, not 200) and an Al ogive ≥ 0.3 mm are cheap (1–12 k€) and quick (3–14 weeks); the Be variants need 9–35 k€, 3–6 months and safety approval. The flat target\'s simulated 0.4 mm CFRP chamber would buckle (~0.35 bar): it needs ~1 mm.', 'lnl_cn'),
    ('2026-10-27', 'LNL: material check for the ogive shell (TARGET_OPTIONS §20, ESTIMATE). Be 0.3 mm + Mo holds 1 bar with ×20 margin and traces at σ68 ~6° (best traced), but it is a custom Be-shop part (~5–25 k€, months) and needs LNL safety approval; Al 6061-T6 0.3–0.4 mm + Mo is the cheap in-house version at the window\'s level (7.4–7.9°); 0.2 mm Al buckles at 1.8 bar, Ti runs too hot.', 'lnl_cn'),
    ('2026-10-27', 'LNL: Pierfrancesco\'s CAD sketch analysed (3D tab on the target page). He keeps the 200 µm shell idea but draws a pointed ogive (Ø50 × 63 mm) instead of a hemisphere: traced, 40 % less material per lepton than the Geant4 hemisphere and no flange in the arms\' view, still ~5× the diamond window in Cu (clean in Be/Al). The beam spot spills onto the grazing flank: at 1.03 MeV 42 % of protons cross the 441 keV resonance and the 17.64 MeV line becomes most of γ₀. No diamond window in the sketch; questions sent back.', 'lnl_cn'),
    ('2026-10-27', 'LNL target designs in Geant4 (run L10, both detectors, 1.03/1.10 MeV): the 45° diamond window reaches 3σ at the ATOMKI ratio in 0.27 d per µA (big plastics; σ68 9.1°), Pierfrancesco\'s 200 µm Cu hemisphere in 2.4 d (σ68 22°, external conversion in the Cu is half the background). DREAM copes with the single-arm trigger prescaled; even the big plastics do not saturate. New: the window\'s Mo K x-rays load the Micromegas; fluorine at the Li/backing interface sits on the 872 keV resonance at 1.10 MeV.', 'lnl_cn'),
    ('2026-10-26', 'LNL: Pierfrancesco\'s photographed beam line modelled inside the arms (3D page; ray-trace on the Geant4 legs, est.). The target stays at the detector centre; no accepted lepton crosses the steel tube, valve, tees or flanges (the nearest steel is ~17 cm back); the Cu cup itself costs 9° of σ68, the grey flange 0.2°. A Ø20 diamond window in thin Ti rings matches the design (0.21 d/µA) and is safe at 1 bar. The floor stand clashes with the bottom arm.', 'lnl_cn'),
    ('2026-10-24', 'LNL target, Pierfrancesco\'s two shapes (ray-trace on the Geant4 legs, est.): a 200 µm Cu dome puts ≥ 1.4 % X₀ on every lepton (σ68 ~14°, 0.40 vs 0.22 d/µA); Be or Al + Mo domes match the design. The 45°-tilted diamond end window matches it (0.21 d/µA) if the last ~40 mm of tube is thin Al/CFRP, not steel. The LN₂ trap goes upstream, not around the target.', 'lnl_cn'),
    ('2026-10-23', 'LNL target, Pierfrancesco follow-ups: Geant4 of Li on Cu substrates. A 25 µm Cu foil matches the diamond design (0.21 vs 0.22 d/µA) but caps the current at ~5 µA and blisters in 1–3 weeks; machined Cu ≥ 100 µm costs ×1.6–1.9. The Li stays thin (20 µm) and the beam stops in the backing: a stopping-thick Li film is 77 % 441 keV.', 'lnl_cn'),
    ('2026-10-23', 'LNL target design page (interactive): Li 20 µm / Mo 8 µm / CVD diamond 50–100 µm, built up layer by layer; no water needed at LNL (a Cu arm to the flange keeps the film at 56 °C at 4 µA); open questions, answers to Pierfrancesco, dropped ideas.', 'lnl_cn'),
    ('2026-10-22', 'LNL target options (after Pierfrancesco): 20 µm metallic Li gives ×8 the ⁸Be rate per proton; a diamond backing keeps it below 150 °C to ~270 µA (dry clamp); no backing line reaches the 13–18 MeV window; Geant4 L9 of the target assembly. Open: H blistering and Li adhesion on diamond, residual water.', 'lnl_cn'),
    ('2026-10-22', 'Headline metric is now days of beam to the ATOMKI strength (3σ, statistics only): it sizes the map markers and orders the ranking and the table. The reach is quoted for a 2-week run (the write-ups keep 50 days, one ILL cycle). Studied = blue centre and black ring.', ''),
    ('2026-10-22', 'AMANDE (ASNR Cadarache) added: the strongest mono-energetic lab field found (5.9e8 n/s, Ti-T 2 MeV) is still ~260 d to 3σ on the capsule (TARGET); it is a proton-route candidate instead. "Studied" is now a ring around the dot, not a verdict: ILL PF1B and GANIL/NFS are MARGINAL, n_TOF EAR2 is DUTY, Demokritos is TARGET.', 'amande,ill_pf1b,ganil_nfs,ntof_ear2,demokritos'),
    ('2026-10-22', 'LNL lithium target study: the LNL 2023–24 ⁸Be run used LiF at 1.03 MeV, where ¹⁹F makes 2.5–3.5×10³ E0 pairs per ⁸Be pair (the overload ATOMKI/Hanoi warned of); strip targets run at 400–700 °C per µA. MX17 spec: Li₂O on a cooled clamped disk; its 3D fit is unbiased (< 0.06 R_ATOMKI) by a drifting target.', 'lnl_cn'),
    ('2026-10-29', 'Birmingham ³He target engineering plan (he3_target/FEASIBILITY_PLAN.md): days ≈ 33·σ68/L of ³He in the beam, so walls are second order; build C re-sized to a pressure code costs ~8 %. Baseline 30 bar R 4 Al-lined CFRP cell (62 L, ~7 d est, PED Cat I) with a closed cryopump fill/recovery loop; fallback 10 bar (21 d est); a 200 bar R 2 tube to simulate. The gas is not consumed and can be borrowed; it picks up ~1 MBq of tritium.', 'birmingham'),
    ('2026-10-27', 'Birmingham: full Geant4 of the target, room and shield wall. The ³He in the beam sets the rate (no capsule, no balloon); the 30 bar cell reaches 5.5e-4 in 50 d (6.7 d to ATOMKI) once the wall has Pb + borated PE on its exit; the room return and wall leakage, not the target, load DREAM, the scintillators and the Micromegas.', 'birmingham'),
    ('2026-10-21', 'Three more dedicated studies on the shared Geant4 soft-beam background: FRANZ 3.3e-4 at its design 20 mA DC (ties Birmingham; licence 5 % duty 2.2e-3; 2 MeV not yet reported), NPI Řež ⁹Be(p,n) 18 MeV 8.7e-4 (DREAM-limited by fast neutrons), LANSCE WNR 4FP90L at 10 m 8.4e-4 (ToF, statistics-limited; operating).', 'franz,bepn_cyc,lansce_wnr'),
    ('2026-10-20', 'FRM II MEDAPP and Birmingham HF-ADNeF: dedicated studies with their own Geant4 soft-beam background. Both pass ATOMKI in 50 d: MEDAPP 4.2e-4 (reactor off), Birmingham 3.3e-4 (needs a shielded port).', 'frm2_medapp,birmingham'),
    ('2026-10-20', 'Days to the ATOMKI strength added beside the 50-day reach: days = 50 × (reach / 1.5e-3)², statistics only.', ''),
    ('2026-10-20', 'Dashboard started: 59 catalogue rows, crude X17/day for each, effort levels.', ''),
    ('2026-10-20', 'World survey: thermal class closed by the rate walls, pulsed white sources by duty; FRM II MEDAPP and Birmingham HF-ADNeF on the potential list.', 'ill_pf1b,frm2_medapp,birmingham'),
    ('2026-10-19', 'GANIL/NFS: Geant4 reach with beam backgrounds, ×2.2 short of ATOMKI (all E*).', 'ganil_nfs'),
    ('2026-10-19', 'Demokritos: neutron beams on ³He closed (34 years to 3σ); proton route Geant4.', 'demokritos'),
    ('2026-10-12', 'LNL proton route: ATOMKI ratio at 3σ in ~8 days at 1 µA (Geant4).', 'lnl_cn'),
    ('2026-10-08', 'ILL PF1B: Geant4 verdict, ×3.2 short of the ⁸Be level per 50-day cycle.', 'ill_pf1b'),
]

# The facilities hub (facilities/index.html): which catalogue rows get a card in its list, and by which
# route (neutron = ³He(n,e⁺e⁻), proton = p-induced pairs).  Order is the order shown.
HUB = [
    dict(key='lnl_cn', routes=['proton'], page='lnl.html'),
    dict(key='frm2_medapp', routes=['neutron'], page='../notes/frm2-medapp-x17-feasibility.html'),
    dict(key='birmingham', routes=['neutron'], page='../notes/birmingham-x17-feasibility.html'),
    dict(key='franz', routes=['neutron'], page='../notes/franz-x17-feasibility.html'),
    dict(key='lansce_wnr', routes=['neutron'], page='../notes/lansce-wnr-x17-feasibility.html'),
    dict(key='bepn_cyc', routes=['neutron'], page='../notes/bepn-cyclotron-x17-feasibility.html'),
    dict(key='ganil_nfs', routes=['neutron'], page='ganil-nfs.html'),
    dict(key='demokritos', routes=['neutron', 'proton'], page='../notes/demokritos-x17-feasibility.html'),
    dict(key='ill_pf1b', routes=['neutron'], page='ill.html'),
    dict(key='ntof_ear2', routes=['neutron'], page='../x17/'),
]

# Proton route: the studied rows for the hub's mini-dashboard.  The POTENTIAL rows are appended from the proton
# survey (survey/proton/proton_dashboard.py), which also writes the full proton dashboard data.
PROTON = [
    dict(key='lnl_cn', name='LNL Legnaro (AN2000 / CN)', reaction='⁷Li(p,e⁺e⁻)⁸Be, E_p 0.44–1.2 MeV',
         headline='ATOMKI ratio at 3σ in 1.0 d (big plastics) / 17 d (as built, liquid scintillators repaired) at 1 µA (Geant4)', verdict='POTENTIAL', effort=4, updated='2026-11-10',
         status='researched; Geant4 done; target designed (Li/Mo/diamond, no water); questions to LNL, budget and beam-time request next'),
    dict(key='demokritos', name='NCSR Demokritos 5.5 MV tandem', reaction='p + ³H, proton route',
         headline='Geant4 study; systematics at S/B ≈ 1 %', verdict='POTENTIAL', effort=4, updated='2026-10-19',
         status='Geant4 feasibility written; neutron route closed'),
]

CLASS_LABEL = {'cold/thermal': 'Cold / thermal', 'epithermal': 'Epithermal', 'fast pulsed': 'Fast, pulsed white',
               'fast CW': 'Fast, continuous', 'fast mono low-current': 'Fast, mono-energetic (µA)',
               'high-E': 'High energy (≫ 10 MeV)', 'future': 'Future / no beam yet'}


def headline(beam):
    """(x17/day, n/s on the capsule, IPC pairs/day, fraction of pairs from E_n ≤ 2.75 MeV, spectrum key)."""
    kind, val, spec = beam
    p, win = P[spec]
    if kind == 'pairs':
        pairs = val
        n = pairs / DAY / p
    else:
        n = val * A_CAP if kind == 'flux' else val
        pairs = n * p * DAY
    return dict(x17=pairs * X17_IPC, n_cap=n, ipc_day=pairs, win=win, spectrum=spec, spectrum_label=SPECTRA[spec][0])


def main():
    cat = pd.read_csv(HERE / 'facilities.csv')
    tri = pd.read_csv(OUT / 'triage.csv')
    missing = set(cat.key) - set(EXTRA)
    assert not missing, f'no EXTRA entry for {missing}'
    rows, flat = {}, []
    for r in cat.itertuples():
        e = EXTRA[r.key]
        d = dict(key=r.key, name=r.facility, site=r.site, kind=r.kind, beam=r.beam, cls=r.cls,
                 cls_label=CLASS_LABEL.get(r.cls, r.cls), status=r.status, number=r.number, verdict=r.verdict,
                 reason=r.reason, source=r.source, effort=e['effort'], effort_label=EFFORT[e['effort']],
                 effort_note=e.get('effort_note', ''), links=[dict(t=t, href=h) for t, h in e.get('links', [])],
                 next=e.get('next', ''), contact=e.get('contact', 'not contacted'), est=e.get('est', ''), updated=e.get('updated', '2026-10-20'),
                 geom=e.get('geom', ''), studied=e['effort'] >= 3, sites=[dict(name=n, lat=la, lon=lo) for n, la, lo in e['sites']])
        b = e['beam']
        if b and b[0] != 'bound':
            d.update(headline(b))
            d['scen'] = [dict(label=lab, **headline(sb)) for lab, sb in e.get('scen', [])]
        else:
            d.update(x17=None, scen=[])
        # model reach (best-throttle 50-day X17/IPC at 3σ, big plastics), every scenario the triage has
        t = tri[tri.key == r.key]
        d['reach'] = [dict(model=m.model, soft=_f(m.rho_soft), soft_flat=_f(m.rho_soft_flat), all=_f(m.rho_all),
                           floor=_f(m.rho_floor)) for m in t.itertuples() if isinstance(m.model, str) and m.model]
        d['reach'] = [x for x in d['reach'] if x['soft'] is not None]
        if e.get('g4'):                    # a dedicated Geant4 study replaces the scaled model at the top
            d['reach'] = [dict(model=lab, soft=_f(g4_reach(k, 'rho3', src=src)), soft_flat=None,
                               all=_f(g4_reach(k, 'rho3', 'all E*', src=src)),
                               floor=_f(g4_reach(k, 'rho3_floor', src=src))) for lab, k, *src in e['g4']] + d['reach']
        if e.get('study_days'):            # a study quotes days, not a model reach: ρ50 = ATOMKI × √(days / 50)
            d['reach'] = [dict(model=lab, soft=X17_IPC * math.sqrt(dd / REACH_DAYS), soft_flat=None, all=None, floor=None)
                          for lab, dd in e['study_days']] + d['reach']
        for x in d['reach']:
            x['days'] = days_to(x['soft'])
            x['days_flat'] = days_to(x['soft_flat'])
        rows[r.key] = d
    for k, d in rows.items():              # bounds after every computed row exists
        b = EXTRA[k]['beam']
        if b and b[0] == 'bound':
            ref = rows[b[2]]
            d['bound'] = dict(op=b[1], ref=b[2], ref_name=ref['name'])
            d['x17'] = ref['x17'] * b[3]
            d['win'] = ref.get('win')
        flat.append(dict(key=k, name=d['name'], verdict=d['verdict'], effort=d['effort'], x17_per_day=d['x17'],
                         bound=d.get('bound', {}).get('op', ''), n_capsule=d.get('n_cap'), ipc_per_day=d.get('ipc_day'),
                         frac_window=d.get('win'), spectrum=d.get('spectrum'),
                         reach_50d=d['reach'][0]['soft'] if d['reach'] else None,
                         days_to_atomki=d['reach'][0]['days'] if d['reach'] else None))
    sys.path.insert(0, str(HERE / 'proton'))
    import proton_dashboard                                  # noqa: E402
    proton = PROTON + [p for p in proton_dashboard.build(SITE / 'data' / 'facilities-proton.json')
                       if p['key'] not in {q['key'] for q in PROTON}]
    doc = dict(generated=date.today().isoformat(), x17_ipc=X17_IPC, capsule='500 bar ³He, Ø2 cm × 8 cm, beam along the axis',
               window_En=WINDOW_EN, atomki=1.5e-3, effort_levels=EFFORT, log=[dict(date=a, text=b, keys=[k for k in c.split(',') if k]) for a, b, c in LOG],
               hub=HUB, proton=proton,
               facilities=list(rows.values()))
    OUT.mkdir(exist_ok=True)
    pd.DataFrame(flat).sort_values(['days_to_atomki', 'x17_per_day'], ascending=[True, False]).to_csv(OUT / 'dashboard.csv', index=False,
                                                                          float_format='%.3g')
    SITE_JSON.parent.mkdir(parents=True, exist_ok=True)
    SITE_JSON.write_text(json.dumps(doc, ensure_ascii=False, separators=(',', ':'), allow_nan=False, default=_json), encoding='utf-8')
    print(pd.DataFrame(flat).sort_values(['days_to_atomki', 'x17_per_day'], ascending=[True, False]).to_string(index=False))
    print('->', SITE_JSON)


_G4 = None


_STUDY = {}


def g4_reach(key, col, signal='E* ≤ 22 MeV', src=()):
    """50-day big-plastics value from the soft-source Geant4 analysis (survey/soft_sim/soft_reach.py), or,
    with src = (csv relative to the repo, {column: value}), from a facility study's own reach table."""
    global _G4
    if src:
        path, sel = src[0]
        if path not in _STUDY:
            _STUDY[path] = pd.read_csv(HERE.parent / path)
        t = _STUDY[path]
        m = (t.key == key) & (t.hw == 'big plastics') & (t.days == 50)
        if 'signal' in t:
            m &= t.signal == signal
        elif signal != 'E* ≤ 22 MeV':
            return None
        for c, v in sel.items():
            m &= t[c] == v
        q = t[m]
        return float(q[col].iloc[0]) if len(q) else None
    if _G4 is None:
        _G4 = pd.read_csv(HERE / 'soft_sim' / 'out' / 'soft_reach.csv')
    q = _G4[(_G4.key == key) & (_G4.hw == 'big plastics') & (_G4.days == 50) & (_G4.signal == signal)]
    return float(q[col].iloc[0]) if len(q) else None


def days_to(rho):
    """Days for the 3σ reach to come down to ATOMKI's 1.5e-3 (reach ∝ 1/√T)."""
    return None if rho is None else REACH_DAYS * (rho / X17_IPC) ** 2


def _f(x):
    return None if x is None or not math.isfinite(float(x)) else float(x)


def _json(o):
    if isinstance(o, (np.floating, np.integer)):
        return o.item()
    raise TypeError(type(o))


if __name__ == '__main__':
    main()
