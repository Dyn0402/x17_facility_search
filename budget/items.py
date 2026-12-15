#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
items.py -- the MX17 hardware budget for a run away from n_TOF (LNL as the case).

    python budget/build_budget.py      # items.py -> budget/out/budget.html

This file is the single source of the numbers on the budget page. Edit an item
here, rebuild, recopy to the site (see budget/README.md).

Every item has one or more OPTIONS (borrow / buy variants). Each option has a
cost (low, central, high) in EUR, 2026, before VAT, no labour, and a confidence:

  confirmed  settled (e.g. a loan already agreed)
  quote    a quote or invoice we hold
  catalog  a public catalogue / distributor price was found (source given)
  model    the budgetary model in trigger_scint/costs.py (deck numbers)
  dylan    Dylan's own figure, to be checked
  guess    my estimate, no public price (CAEN, iseg, Wiener quote on request)
  unknown  no number yet

PRESETS pick one option per item:
  lean      borrow everything that can be borrowed; buy only what can't be
  self      self-sufficient: buy everything except the DREAM DAQ
  upgrade   self-sufficient + the big plastics and the full SiPM readout

Priorities:
  1 critical   no run without it
  2 needed     the run is degraded or risky without it
  3 upgrade    buys physics reach (X17/day, background rejection)
  4 optional   unproven or nice to have
"""
from __future__ import annotations

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "trigger_scint"))
import costs as CO  # noqa: E402

UPDATED = "2026-11-25"

# Open requests shown in a box at the top of the page (newest first). Remove an entry when its reply is folded in.
# CAEN offer 26OFC.01101 received 2026-11-02 (€108,960 ex VAT, addressed to INFN Legnaro): filed in quotes/ and folded
# into the prices below on 2026-11-03 (conf "quote").
# 2026-11-04: INFN Torino's old TNE / Hamamatsu quotes (quotes/infn_torino_scint_quotes.md) folded into costs.py.
WAITING = [
    dict(who="TNE (Scionix/Eljen Italy), via G. Gervino (INFN Torino)", since="2026-10-28",
         what="Quote for raw scintillator plates. Not answered yet; Gervino is chasing it. It settles the big-plate price: "
              "the plan is Pierfrancesco's ~€2k per 78 × 80 × 5 cm plate (raw slabs, our own preparation); TNE's 2024 "
              "milled EJ-200 is €0.26/cm³ (~€8.2k a plate), CERN's ~€0.5/cm³ the worst case.", ref="budget/quotes/infn_torino_scint_quotes.md"),
]

# Collaborator comments: the page's buttons POST to a Google Apps Script web app (feedback_apps_script.gs, bound to
# the Google Sheet below), which appends each comment to that sheet's "Comments" tab; the page GETs them back.
# Empty endpoint = comment buttons hidden.
FEEDBACK_SHEET = "https://docs.google.com/spreadsheets/d/1ruV_J7cC5FnxiLDSF9arRIFDGfyGPwVTUNxzKT8tqFE/edit"
FEEDBACK_ENDPOINT = "https://script.google.com/macros/s/AKfycby6urhEQy27p2JtRg2o4W60exJZgpk1ALF-YGcUrHJQE2rBKHbfvmI3SJwzo_kET3Gt/exec"   # the Apps Script /exec URL, after deploying


def _r(x, step=100):
    return int(round(x / step) * step)


def slabs(n, W, L, T, pmt, n_pmt, material, parts=("scint", "guides", "mech", "pmts")):
    """n slabs from costs.slab_cost, without HV and digitizer (separate items here)."""
    return tuple(_r(n * sum(CO.slab_cost(W, L, T, pmt, n_pmt, material, k)[p] for p in parts)) for k in range(3))


def times(n, c):
    return tuple(_r(n * v) for v in c)


FERS = CO.DAQ[[k for k in CO.DAQ if k.startswith("160 ch: FERS")][0]]
PETSYS = CO.DAQ[[k for k in CO.DAQ if k.startswith("160 ch: PETsys")][0]]
VX2745 = CO.DAQ[[k for k in CO.DAQ if k.startswith("160 ch: 3x VX2745")][0]]

# CAEN offer 26OFC.01101 of 2026-11-02 (quotes/caen_offer_26OFC01101_2026-11-02.md): list prices, no discount, ex VAT,
# to INFN Legnaro. A quoted price has no range (low = central = high). Valid 30 days (to about 2 Dec 2026).
def _q(p):
    return (p, p, p)


N1470 = _q(4780)                 # CAEN N1470 4 ch NIM HV, +-8 kV / 3 mA (WN1470X08AAC)
DT1471 = _q(6260)                # CAEN DT1471ET 4 ch 5.5 kV desktop, Ethernet, touchscreen
N1081B = _q(6980)                # CAEN programmable logic, double-width NIM
FIFO = _q(2290)                  # CAEN N625 quad linear fan-in/fan-out (LeCroy 428F class)
# 12-slot NIM bin: CAEN NIM8303/30 (5U, 300 W) EUR 5,110; the 7U NIM8301/30 is EUR 6,220; GANIL 2018 tender EUR 4,390
NIM_CRATE = (4390, 5110, 6220)
N979 = _q(3540)                  # CAEN 16-ch fast amplifier, 2 bridged outputs per channel (x2 gain on request, not in the offer)
V1730S = _q(14670)               # 16 ch 500 MS/s 14 bit VME, 640 kS/ch
# VME8004B 2U 4-slot crate EUR 3,680 + A4818 USB3-CONET adapter EUR 1,080 (the V1730S has an optical link, no bus controller
# needed). The A5818 PCIe card (4 links) is EUR 3,930 instead of the A4818; the 4U 8-slot VME8008B is EUR 4,890.
VME = _q(3680 + 1080)
A5202 = _q(5810)                 # FERS-5200 Citiroc, 64 ch, bias incl. (EUR 91/ch; the 2021 estimate was EUR 70/ch)
A5204 = _q(7000)                 # FERS-5200 Radioroc 2 + picoTDC, 64 ch
A5205 = _q(7000)                 # FERS-5200 Psiroc + picoTDC, 64 ch (not used in any option)
DT5215 = _q(8990)                # FERS TDlink concentrator, up to 128 boards
V1742_GANG = _q(9500)            # CAEN V1742 32+2 ch DRS4 5 GS/s (the cost model had EUR 14k)
V1742_5 = _q(5 * 9500 + 4890 + 1080)   # 5 x V1742 + VME8008B 8-slot crate + A4818 (one CONET link carries up to 8 boards)
DT5495 = _q(4510)                # CAEN DT5495 programmable logic unit PLUS (the unit only: mezzanines not in the offer)
N93B = _q(2720)                  # CAEN N93B dual timer, new
MICROCOAX = (2000, 4000, 8000)   # custom micro-coax -> FERS board for 160 ch, 4 walls (design with INFN + fab + flats)
MICROCOAX_320 = (2500, 5000, 10000)


def add(*cs):
    return tuple(sum(v) for v in zip(*cs))


# Per-detector status (2026-10-16, Dylan). Bench numbers: nTof_x17/mx_june_cosmic_qa (JUNE_RESULTS_SUMMARY.md,
# engineer_package/figures/FIGURE_GUIDE.md), 2026-07-14 recipe: chi2<1 + NClus=4 telescope tracks, hit within 5 mm.
# Letter -> bench number from nTof_x17_DAQ/run_config_beam.py (alias). n_TOF dead channels: sept26_prelim_analysis/STATUS.md.
MM_STATUS = [
    dict(arm="A", det="det3", state="good", label="good",
         plan="Keep. New aluminised-mylar drift window only.",
         bulk="Bulked by Stephan, 15 June 2026.",
         bench="92.9 % within 5 mm (22.3k tracks), spatially uniform; spark 3.9 % of crossings. HV-scan peak 81 % @ 490 V.",
         ntof="Best chamber at n_TOF; its 4 M1 cards were the clean CERN ones."),
    dict(arm="B", det="det2", state="fix", label="drift fix",
         plan="Fix the drift (easy) + new window.",
         bulk="Bulked by Arnaud, 12 June 2026. Giant pillars on parts of the detector.",
         bench="91.3 % within 5 mm, uniform across the active area; spark 7.4 %. HV-scan peak 78 % @ 490 V.",
         ntof="Noisy Italian M1 cards."),
    dict(arm="C", det="det6", state="rebulk", label="re-bulk (better of the two)",
         plan="Re-bulk at CEA + new window.",
         bulk="Bulked by Stephan, ~24 June 2026; lamination redone several times; a column of waves in the mesh, maybe a spot without pillar caps.",
         bench="57.8 % within 5 mm, patchy 40–90 % with a dead line near y ≈ 10 mm; fires on ~100 % of muons, so the loss is "
               "sparks (23 % of crossings). HV-scan peak 78.8 % @ 480 V. X plane (FEU 3) shows no drift-time development.",
         ntof="Noisy Italian M1 cards."),
    dict(arm="D", det="det7", state="rebulk", label="re-bulk (worst)",
         plan="Re-bulk at CEA + new window.",
         bulk="Bulked by Stephan, 22 June 2026 (batch of 3); one or two bubbles, pillars present but without caps.",
         bench="43.1 % within 5 mm with low bands (bottom edge dark); the most spark-limited, 33 % of crossings. HV-scan peak 64.1 % @ 440 V.",
         ntof="~130 of 512 X-plane channels dead (13.9 % of the area); noisy Italian M1 cards."),
]

GROUPS = [
    dict(id="mm", name="Micromegas detectors", icon="mm", color="#1f8a7a",
         ntof="Four 40 × 36 cm Micromegas TPCs (A–D), 30 mm drift, Ar/iC₄H₁₀, bulked at CEA in June 2026.",
         blurb="A is good, B needs its drift fixed, C and D need re-bulking. All four get new aluminised-mylar drift windows."),
    dict(id="mmro", name="Micromegas readout (DREAM)", icon="board", color="#2a78d6",
         ntof="Per detector 4 M1 multiplex cards → 2 FEUs (8 FEUs, 512 ch each), 64 cables, CEA's DREAM system.",
         blurb="The noisy M1 cards are the big item. DREAM itself is a loan with a €72k liability."),
    dict(id="hv", name="High voltage", icon="hv", color="#d03b3b",
         ntof="A CAEN mainframe (slots 5/7/9) driven by our own control software: MM drift + resist, plastic PMTs.",
         blurb="8 Micromegas channels (4 + / 4 −) and 8–16 PMT channels (all −)."),
    dict(id="sipm", name="SiPM walls", icon="wall", color="#3d6fb6",
         ntof="Four walls of 20 bars. Each bar end has 2 SiPM channels on their own micro-coax (320 in all); external boards "
              "summed them into ganged LEMO outputs, 4 bars per channel, 16 of 20 bars read. The bars are EJ-212, 3 × 26 × 500 mm: "
              "INFN Torino bought 88 (80 + 8 spares) at €175 each (TNE 2025, €15.4k; budget/quotes/infn_torino_scint_quotes.md).",
         blurb="Bias, and the readout path: the ganged LEMOs as n_TOF, or a custom micro-coax board into FERS per bar end "
               "(daq_trigger/SIPM_READOUT.md)."),
    dict(id="sipmdaq", name="Scintillator DAQ", icon="digi", color="#8a5cd6",
         ntof="n_TOF's own ADQ14 digitizers recorded the walls, plastics and LS. They stay at n_TOF.",
         blurb="Not optional elsewhere: we have nothing that records the scintillators. FERS on the walls is what scales "
               "(160 → 320 ch); one fast digitizer for the PMTs carries over in every path."),
    dict(id="back", name="Back scintillators", icon="slab", color="#d08a1c",
         ntof="Two borrowed 20 × 30 × 2 cm plastics per arm, one PMT each (8 PMTs).",
         blurb="Borrow the small ones again, or the big plates (×7 X17/day at LNL)."),
    dict(id="ls", name="Liquid scintillators", icon="ls", color="#7a7f8c",
         ntof="One 45 × 45 cm LS cell per arm. Pile-up made them unusable.",
         blurb="Not in the plan until proven."),
    dict(id="trig", name="Trigger logic", icon="nim", color="#eb6834",
         ntof="Dozens of BNC/LEMO splits → 6 linear FIFOs (4 × 428F wall sums, 2 plastic fan-outs) → 6 × CAEN N1081B "
              "→ DREAM; N93B gate. All rented from CERN; none of it comes with us.",
         blurb="As n_TOF, plus a prescaler, the DREAM busy veto and a trigger word. With FERS on the walls, M1 and the "
               "wall-sum FIFOs go and an N979 splits the PMTs (daq_trigger/PLAN.md, architecture D)."),
    dict(id="site", name="Integration & site", icon="truck", color="#5b6275",
         ntof="Supplied by n_TOF or CERN: mechanics, cabling, racks, computing, the beam line.",
         blurb="Things we got for free at CERN. Added by me: check what LNL provides."),
]


def opt(id, label, kind, cost, conf, note="", liability=None):
    return dict(id=id, label=label, kind=kind, cost=list(cost) if cost else None, conf=conf, note=note,
                liability=liability)


ITEMS = [
    # ------------------------------------------------------------------ Micromegas
    dict(id="rebulk", group="mm", icon="mm", priority=1, name="Re-bulk Micromegas C and D",
         qty="2 detectors (C, D)",
         ntof="C (det6) and D (det7), bulked by Stephan in June 2026, were spark-limited: bench efficiency 57.8 % and 43.1 %.",
         need="Re-laminate the mesh on C and D (D is the worse of the two). Labour by CEA; we cover materials and shipping.",
         options=[opt("cea", "CEA re-bulks C and D, we pay consumables + shipping", "buy", (1000, 3000, 5000), "dylan",
                      "Dylan: \"should be covered by CEA but expect a few thousand\".")],
         presets=dict(lean="cea", self="cea", upgrade="cea"),
         questions=["Does CEA invoice anything, or only materials? Lead time?",
                    "Re-bulk C too, or only D if time is short? C is the better of the two (57.8 % vs 43.1 % on the bench)."]),
    dict(id="driftfix", group="mm", icon="wrench", priority=1, name="Fix B's drift",
         qty="1 detector (B)",
         ntof="B (det2) ran at n_TOF; its drift needs fixing (Dylan: pretty easy).",
         need="Repair B's drift stage. B's amplification is good: 91.3 % on the bench.",
         options=[opt("fix", "Repair in house / at CEA", "buy", (0, 300, 1000), "guess")],
         presets=dict(lean="fix", self="fix", upgrade="fix"),
         questions=["What exactly is wrong with B's drift (short, leak, cathode contact)? Can it be combined with the new window?"]),
    dict(id="windows", group="mm", icon="mm", priority=2, name="New drift windows: aluminised mylar only, all four",
         qty="4 detectors",
         ntof="60 µm aluminised mylar window + a 9 µm Cu cathode on every detector.",
         need="Remake all four drift windows as aluminised mylar only, the aluminium being the cathode. Dropping the 9 µm Cu "
              "removes 0.063 % X₀ per crossing, three times the 60 µm mylar's 0.021 %. Scattering is the design driver at LNL (§15).",
         options=[opt("cea", "Remake 4 windows (mylar, frames, gluing)", "buy", (1000, 2500, 5000), "guess",
                      "Aluminised PET 50 µm is ~€290/m² from lab suppliers (Advent ES8008), ~0.7 m² for four windows; "
                      "most of the cost is frames, glue and labour.")],
         presets=dict(lean="cea", self="cea", upgrade="cea"),
         questions=["Who builds the windows (CEA)? Mylar thickness? Is the aluminium a good enough cathode (resistance, HV contact)?",
                    "Do it at the same time as the C/D re-bulk and B's drift fix, so each detector is opened once?"]),
    dict(id="gas", group="mm", icon="gas", priority=1, name="Gas: premixed Ar/iC₄H₁₀ bottles, regulators, flow",
         qty="~4–8 bottles + panel",
         ntof="Mixed on site from the n_TOF gas system (Ar/iC₄H₁₀; CF₄ also available). No mixer comes with us.",
         need="Assume we buy premixed argon–isobutane: bottles, 2 regulators, a 4-way flowmeter panel, bubblers.",
         options=[opt("buy", "Buy premixed Ar/iC₄H₁₀ 95/5 + panel", "buy", (2000, 3000, 4500), "catalog",
                      "CERN store (scraped 2026-09-29): SCEM 61.02.05.027.6, Ar/iC₄H₁₀ 95/5, 50 L bottle holding only "
                      "2.15 m³, CHF 262.50 (~€280), 30 working days lead time (pure Ar 50 L: 10.6 m³, CHF 77). 4 chambers "
                      "at 2–10 L/h for 4 weeks + flushing is 1.5–7 m³: 2–5 bottles (€560–1,400). Plus 2 two-stage "
                      "regulators (~£490 each, HPT601), 4 rotameters (€114 each, RS 198-2903), bubblers, tubing. Buying "
                      "at CERN means shipping flammable cylinders to Italy (ADR): an Italian supplier (SIAD, Sapio) is "
                      "simpler; their price is quote-only."),
                  opt("lnl", "LNL supplies bottles and panel", "borrow", (0, 500, 1500), "guess",
                      "We may still pay for the gas itself.")],
         presets=dict(lean="buy", self="buy", upgrade="buy"),
         questions=["SIAD / Sapio quote for Ar/iC₄H₁₀ 95/5 in Italy (CERN's 50 L bottle holds 2.15 m³ for CHF 262.50).",
                    "Flow rate per chamber at n_TOF (sets the bottle count: 2–10 L/h total assumed)?",
                    "LNL policy on flammable gas (isobutane) and on CF₄ in the hall?"]),
    # 2026-11-17: slow_control/SENSOR_OPTIONS.md §8 (and §7.5: the chambers, not the lines, were the main n_TOF water source).
    dict(id="gaslines", group="mm", icon="gas", priority=2, name="Low-permeation gas lines, parallel feed",
         qty="~30 m + ~30 fittings",
         ntof="Standard yellow/blue plastic pneumatic tube (PU assumed): 5–10 m in and out, 0.5 m jumpers chaining A → B → C → D.",
         need="Aluminium-barrier composite tube (Synflex 1300 type) near the arms, copper on fixed runs; feed the four "
              "chambers in parallel (manifold and needle valves are in the gas item). Removes tube permeation (~15 ppm/m "
              "for PU at 3–5 L/h, CERN).",
         options=[opt("synflex", "Synflex-type Al-barrier composite + copper, brass compression fittings", "buy", (250, 400, 700), "catalog",
                      "Synflex 1300 ~$0.94/ft list (Motion); annealed Cu 6 mm €3–6/m; brass compression with inserts €5–10 each (est.)."),
                  opt("pfa", "PFA throughout", "buy", (500, 750, 1000), "catalog",
                      "Versilon PFA 4×6 mm £8.7–10/m (Tubing International, RS); check it is not a moisture-diffusing grade."),
                  opt("ss", "Stainless + Swagelok", "buy", (1000, 1300, 1600), "catalog",
                      "SS ¼″ €8–15/m (est.), Swagelok unions €25–40 new.")],
         presets=dict(lean="synflex", self="synflex", upgrade="synflex"),
         questions=["Who has Synflex/Dekabon in stock at CERN or LNL (gas group, stores)? Fitting standard at the panel (6 mm or ¼″)?",
                    "Bench check: SHT85 before/after a 10 m coil of each candidate at 2 L/h."],
         added=True),
    # 2026-11-17: slow_control/SENSOR_OPTIONS.md (tiers §6; sourced prices in slow_control/research/).
    dict(id="slowctl", group="mm", icon="gas", priority=2, name="Slow control: environment and gas sensors (H₂O, O₂, T, p, flow)",
         qty="hall ×2, gas cells ×5, O₂ ×1, logger",
         ntof="Nothing logged. v moved 15 % with outdoor water vapour and hall temperature, read off a 5 km weather "
              "station and the ³He capsule gauge (slow_control/ENVIRONMENT_SENSORS.md).",
         need="Tier 1: a Raspberry Pi logger on the DAQ clock; hall T/RH/p; an SHT85 + BMP585 stainless cell at the inlet and "
              "after each chamber; Pt100s on the chambers; bottle gauges. Gas fixes: 3A dryer, warm bottles (lines: item gaslines). "
              "Tier 2: a galvanic trace-O₂ cell (no zirconia with isobutane), a FA510 water anchor, inlet + exhaust "
              "flow meters, a ⁵⁵Fe gain monitor.",
         options=[opt("t1", "Tier 1 + gas fixes (sensors, logger, dryer, warm bottles)", "buy", (2000, 2500, 3200), "catalog",
                      "Distributor prices (Pimoroni, DigiKey, RS, Yoctopuce, Opencircuit) in slow_control/research/A, B, D; "
                      "lines are the separate item gaslines."),
                  opt("t12", "Tier 1 + gas fixes + Tier 2 (O₂, water anchor, flow, ⁵⁵Fe monitor)", "buy", (5700, 8800, 12100), "catalog",
                      "O₂: AII GPR-12-333 DIY €0.8–1.2k or GPR-1500 / Ntron €2–2.6k (US list); FA510 €1,424 net (€0 if CERN "
                      "EP-DT lends its DRD1 gas monitor); SFC5500 €1,383 ×2; ⁵⁵Fe monitor estimated."),
                  opt("t123", "+ Tier 3 (BGA244 isobutane meter, v monitor, PT-104, Keller, per-chamber MFCs)", "buy",
                      (13700, 20800, 28100), "catalog", "BGA244 $4,950; others in slow_control/SENSOR_OPTIONS.md §6.")],
         presets=dict(lean="t1", self="t12", upgrade="t12"),
         questions=["CERN EP-DT (Rigoletti / Salomon / Brunbauer): lend the DRD1 gas monitoring system (DMT143 water)? Its zirconia O₂ must be bypassed for isobutane.",
                    "CEA: does the MX17 FEU firmware answer MaxRead (MAX16031: 3 board temperatures + FPGA die, per the CLAS12 FEU manual)?",
                    "Window barrier follow-up: WVTR of the aluminised mylar once the Cu cathode is gone (supplier data + a one-chamber bench test).",
                    "n_TOF: which plastic was the 5–10 m inlet / 0.5 m jumper tubing? Recover the Bronkhorst flow CSVs from the DAQ PC.",
                    "Gas not chosen yet: CO₂ mixtures need a CO₂-tolerant O₂ cell; LNL safety rules once the gas is known."],
         added=True),

    # ------------------------------------------------------------------ MM readout
    dict(id="m1", group="mmro", icon="board", priority=1, name="M1 multiplex cards (CERN design)",
         qty="12 minimum · 20 comfortable",
         ntof="16 in use (4 per detector). Det A had the clean CERN M1s; B/C/D had the Italian-made ones, with huge noise.",
         need="Replace the noisy cards: 12 covers B/C/D, 20 is all 16 + 4 spares.",
         options=[opt("min12", "12 cards from CERN", "buy", times(12, (1500, 2000, 2500)), "dylan",
                      "~€2k each, to be checked."),
                  opt("rec20", "20 cards from CERN", "buy", times(20, (1500, 2000, 2500)), "dylan",
                      "~€2k each, to be checked.")],
         presets=dict(lean="min12", self="rec20", upgrade="rec20"),
         questions=["Unit price from CERN (Dylan thinks ~€2k) and lead time.",
                    "Can the Italian cards be fixed (grounding / filtering) instead, or returned?"]),
    dict(id="dream", group="mmro", icon="crate", priority=1, name="DREAM DAQ (8 FEUs + trigger/clock unit)",
         qty="1 system",
         ntof="Borrowed from CEA.",
         need="Borrow again. Not a cost unless something breaks: the liability is €72k. Dylan, 25 Nov 2026: the TCM, the network "
              "card, a large NIM module and the DAQ PC are kept for MX17 at CEA; the FEUs and cables went back into CEA's common "
              "pool, so they must be asked for each run.",
         options=[opt("borrow", "Borrow from CEA", "borrow", (0, 0, 0), "dylan",
                      "€72k liability if it breaks.", liability=72000)],
         presets=dict(lean="borrow", self="borrow", upgrade="borrow"),
         questions=["Does CEA need insurance or a deposit? Does the institute's insurance cover equipment at LNL?",
                    "Are the TCM, optical fibres and the DAQ server included in the loan?"]),
    dict(id="dreamcab", group="mmro", icon="cable", priority=1, name="FEU ↔ M1 cables, 2 m",
         qty="64",
         ntof="Borrowed from CEA (8 per FEU × 8 FEUs).",
         need="64 cables, probably 2 m. CEA may not lend them again.",
         options=[opt("borrow", "Borrow from CEA again", "borrow", (0, 0, 0), "dylan"),
                  opt("buy", "Buy 64", "buy", times(64, (250, 400, 550)), "dylan",
                      "Placeholder €400 each from Dylan; to be looked up.")],
         presets=dict(lean="borrow", self="buy", upgrade="buy"),
         questions=["Cable type / connector part number and real price.",
                    "Is 2 m long enough with the LNL rack positions?"]),
    dict(id="lvfeu", group="mmro", icon="psu", priority=1, name="Low voltage, 5 V / 60 A",
         qty="1 (or 2, split by arm pair)",
         ntof="Powered the 8 FEUs (~5 A each) and the TCM (~5 A): ~45 A. The M1 cards need no power.",
         need="5 V, ≥ 45 A, so ~60 A with margin. Low noise: noise was the n_TOF problem, so no switching bricks.",
         options=[opt("borrow", "Delta Elektronika SM 15-100 (15 V / 100 A), in hand", "borrow", (0, 0, 0), "guess",
                      "Found and tested by Dylan, 15 Dec 2026 (inventory lv_dream). At n_TOF: a Delta SM3545-D rented from the CERN pool."),
                  opt("buy", "TDK-Lambda Genesys GEN6-100/LN (6 V / 100 A, low noise)", "buy",
                      (1700, 1850, 2400), "catalog",
                      "€1,850 ex VAT at Datatec DE (2026-10-30). Delta SM15-100: no public price found.")],
         presets=dict(lean="borrow", self="buy", upgrade="buy"),
         questions=["Does CEA lend a supply with the DREAM system? One supply, or one per arm pair to keep noise apart?"]),

    # ------------------------------------------------------------------ HV
    dict(id="hvmm", group="hv", icon="hv", priority=1, name="HV for the Micromegas",
         qty="8 ch (4 + , 4 −), ≲ 1.5 kV, µA",
         ntof="CAEN mainframe channels, driven by our control software (caen_hv_py).",
         need="8 low-current channels. Our software talks CAENHVWrapper, which also drives the N1470 and DT1471ET.",
         options=[opt("borrow", "Borrow a CAEN unit (LNL / CERN pool)", "borrow", (0, 0, 0), "guess"),
                  opt("dt1471", "2 × CAEN DT1471ET (4 ch, 5.5 kV / 300 µA, desktop)", "buy", times(2, DT1471), "quote",
                      "Polarity set per channel. Same software library. €6,260 each (CAEN offer 26OFC.01101)."),
                  opt("n1470", "2 × CAEN N1470 (4 ch, 8 kV / 3 mA, NIM)", "buy", times(2, N1470), "quote",
                      "Needs a NIM bin. €4,780 each (CAEN offer 26OFC.01101)."),
                  opt("iseg", "1 × iseg SHR desktop (2–4 ch, ≤ 6 kV, per-channel polarity)", "buy", (4500, 4950, 9900), "catalog",
                      "€4,950 ex VAT (Leasametric, configuration unspecified); high end = two units."),
                  opt("sy5527", "SY5527LC mainframe + boards (what we had)", "buy", (15000, 22000, 30000), "guess",
                      "Overkill for 16–24 channels.")],
         presets=dict(lean="borrow", self="dt1471", upgrade="dt1471"),
         questions=["Exact voltages and currents per channel (drift / resist / mesh)?",
                    "CAEN prices are in (DT1471ET €6,260, N1470 €4,780, Nov 2026). Worth an iseg MPOD/EHS or SHR quote as a comparison."]),
    dict(id="hvpmt", group="hv", icon="hv", priority=1, name="HV for the scintillator PMTs",
         qty="8 (small plastics or big plates) to 16 ch, all −, ~2 kV, mA",
         ntof="CAEN mainframe slot 7 (plastic PMTs).",
         need="8 channels for the 8 PMTs; 16 if the LS or more PMTs come back.",
         options=[opt("borrow", "Borrow (with the PMTs, or LNL pool)", "borrow", (0, 0, 0), "guess"),
                  opt("n1470x2", "2 × CAEN N1470 (8 ch)", "buy", times(2, N1470), "quote", "€4,780 each (CAEN offer 26OFC.01101)."),
                  opt("n1470x4", "4 × CAEN N1470 (16 ch)", "buy", times(4, N1470), "quote", "€4,780 each (CAEN offer 26OFC.01101).")],
         presets=dict(lean="borrow", self="n1470x2", upgrade="n1470x2"),
         questions=["If the PMTs are borrowed, does their HV come with them?"]),

    # ------------------------------------------------------------------ SiPM walls
    dict(id="lvsipm", group="sipm", icon="psu", priority=1, name="SiPM bias for the walls, ~54 V",
         qty="1",
         ntof="53–54 V at ~8 µA per SiPM array (20 arrays per wall, so ~0.2 mA per wall) through the external bias boards "
              "(wall documentation, 2026-10-30). The old \"63 V / 10 A\" was wrong.",
         need="Any small precision supply for the ganged path (the n_TOF summing boards). On the FERS path the boards bias "
              "the SiPMs themselves (A7585D, 20–85 V, ~10 mA per board) through the custom micro-coax board.",
         options=[opt("borrow", "Borrow a small precision supply", "borrow", (0, 0, 0), "guess"),
                  opt("fers", "FERS on-board bias (FERS path)", "skip", (0, 0, 0), "model",
                      "Only if the micro-coax board passes the bias through. Keep a borrowed supply for the ganged fallback."),
                  opt("small", "Small supply that reaches 54 V: EA-PS 3080-05 C (80 V / 5 A)", "buy", (700, 750, 1000), "catalog",
                      "€917 incl. VAT at Bürklin (2026-10-30). Most bench supplies (Rigol DP832, R&S HMP4040) stop at 30–32 V.")],
         presets=dict(lean="borrow", self="small", upgrade="fers"),
         questions=["INFN: the external bias boards' schematic, and how the bias is shared between the 4 channels of an array.",
                    "Can the custom micro-coax board carry the FERS bias to the arrays (one bias per FERS board = per wall)?"]),
    dict(id="sipmcomp", group="sipm", icon="wall", priority=3, name="Light the 4 dark bars per wall",
         qty="16 bars",
         ntof="16 of 20 bars read. The dark bars were most likely a readout-channel limit: the rebuilt plane 1 (May 2026) "
              "has all 20 arrays fitted, and 5 spare arrays exist.",
         need="Reading all 20 bars: ×1.4 acceptance with the big plates (TRIGGER_OPTIONS §bottom line 3). No preamp respin: "
              "every channel already has its own micro-coax. Comes with the per-bar-end FERS readout; SiPM arrays only if "
              "planes 2–4 lack them.",
         options=[opt("skip", "Keep 16 bars (ganged readout)", "skip", (0, 0, 0), "model"),
                  opt("do", "Read all 20; fit missing SiPM arrays if any", "buy", (0, 0, 2500), "guess",
                      "€0 if planes 2–4 were rebuilt like plane 1 (ask INFN).")],
         presets=dict(lean="skip", self="skip", upgrade="do"),
         questions=["INFN: were planes 2–4 rebuilt like plane 1, with all 20 arrays?"]),
    dict(id="lemo", group="sipm", icon="board", priority=1, name="Custom micro-coax → FERS board",
         qty="4 walls (160 or 320 ch)",
         ntof="External boards took each wall's 80 micro-coax channels and summed them into ganged LEMO outputs.",
         need="Per-bar-end readout starts from the micro-coax, so a new board: takes the micro-coax, pairs the 2 channels of "
              "each bar end (160) or passes all (320), carries the bias, and feeds the FERS input connector. Jumpers can "
              "also gang channels. Design it with INFN (their Samtec-flat collector card is a ready concept). Not needed on "
              "the ganged path: the n_TOF summing boards stay.",
         options=[opt("skip", "None: ganged path, keep the n_TOF summing boards", "skip", (0, 0, 0), "model"),
                  opt("c160", "Board for 160 ch (bar ends), 4 walls", "buy", MICROCOAX, "guess",
                      "Design + small PCB run + flat cables."),
                  opt("c320", "Board for 320 ch (every SiPM channel)", "buy", MICROCOAX_320, "guess",
                      "Not recommended: the two channels of a bar end split one end's light.")],
         presets=dict(lean="skip", self="skip", upgrade="c160"),
         questions=["INFN: the micro-coax connector part number (the summing boards' schematic came on 15 Dec 2026: MX17_Documentation/sipm_wall/summing_board/README.md).",
                    "Who designs and builds the board (INFN, CEA, us), and the lead time?"]),

    # ------------------------------------------------------------------ Scintillator DAQ
    dict(id="sipmdaq", group="sipmdaq", icon="digi", priority=1, name="SiPM wall DAQ",
         qty="32 ganged ch, or 160 / 320",
         ntof="n_TOF ADQ14s recorded 8 summed channels per wall. They stay at n_TOF.",
         need="Staging (daq_trigger/SIPM_READOUT.md §7): no readout does both the ganged LEMOs (a digitizer) and the raw "
              "micro-coax (FERS). Plan the first LNL run on the ganged walls with a borrowed digitizer (path 1b, nothing "
              "stranded); develop FERS per bar end in parallel (path 3, same money at LNL, 160 ch on day one, grows to 320 "
              "by adding boards). Switch when bench test S2 (FERS trigger out as the wall leg) passes. One FERS board per "
              "wall gives the wall OR (top·bottom AND per bar, AND2_OR32), so M1 and the wall-sum FIFOs go.",
         options=[opt("gangborrow", "Ganged as n_TOF: borrow a V1742 / V1730 (LNL pool)", "borrow", (0, 0, 0), "guess",
                      "Path 1b. Needs the wall-sum FIFOs and M1 in the trigger."),
                  opt("gang", "Ganged as n_TOF: buy 1 × V1742 (32 ch)", "buy", V1742_GANG, "quote",
                      "Path 1. Retires when the walls go per bar end (~€9.5k stranded). €9,500 (CAEN offer 26OFC.01101; the cost "
                      "model had €14k). Needs a VME crate with it (see the PMT digitizer item)."),
                  opt("infn", "Per bar end: borrow INFN's bench FERS", "borrow", DT5215, "quote",
                      "If INFN lends 4 A5202s; the DT5215 concentrator bought. Ask."),
                  opt("fers160c", "Per bar end: 4 × A5202 (Citiroc) + DT5215 (160 ch)", "buy", add(times(4, A5202), DT5215),
                      "quote", "Path 3. One board per wall; bias incl. A5202 €5,810 each + DT5215 €8,990 (CAEN offer 26OFC.01101; "
                      "€91/ch against the 2021 estimate of €70/ch). CAEN expects to supply the A5202 for only 2–3 more years."),
                  opt("fers160", "Per bar end: 4 × A5204 (Radioroc + picoTDC) + DT5215 (160 ch)", "buy",
                      add(times(4, A5204), DT5215), "quote", "Path 3b: better timing. A5204 €7,000 each (€1,190 more than the A5202). "
                      "Only if S3 shows the Citiroc is not enough."),
                  opt("fers320", "Every SiPM channel: 8 × A5204 + DT5215 (320 ch)", "buy", add(times(8, A5204), DT5215), "quote",
                      "Not recommended: buys nothing over 160 (SIPM_READOUT §0)."),
                  opt("petsys", "PETsys TOFPET2, 256 ch (160 ch used)", "buy", PETSYS, "model",
                      "No hardware trigger out per board (ask PETsys).")],
         presets=dict(lean="gangborrow", self="gang", upgrade="fers160"),
         questions=["CAEN (prices are in, Nov 2026): AND2 on arbitrary channel pairs; T-OUT latency and jitter; a bulk discount on 4–8 A520x + DT5215.",
                    "INFN: which FERS they used on the bench (model, whose), and can it be lent for bench tests S1–S3 or the run?",
                    "LNL electronics pool: a V1742 or V1730 to lend for the ganged walls (path 1b)?",
                    "Ganged LEMO into the Citiroc through an attenuator (path 4): ask CAEN, try on the bench."]),
    dict(id="pmtdigi", group="sipmdaq", icon="digi", priority=1, name="PMT digitizer (plates, trigger word, spares)",
         qty="16 ch, 500 MS/s",
         ntof="n_TOF ADQ14s.",
         need="Energy + time of the 8 back-scintillator PMTs (E_sum, cosmic TOF: the plastic time carries the TOF at LNL), "
              "the trigger word in 3–4 spare channels. Needed in every path and never retires. The VX2745 is out (20 MHz "
              "bandwidth); the VX2730 (32 ch) is the modern alternative.",
         options=[opt("borrow", "Borrow (LNL / CAEN pool)", "borrow", (0, 0, 0), "guess"),
                  opt("v1730", "1 × V1730S (16 ch) in a borrowed VME crate", "buy", V1730S, "quote",
                      "If the LNL pool lends the crate (with the ganged-wall digitizer)."),
                  opt("v1730vme", "1 × V1730S (16 ch) + VME8004B crate + A4818 USB link", "buy", add(V1730S, VME), "quote",
                      "V1730S €14,670 + VME8004B 4-slot crate €3,680 + A4818 USB3 adapter €1,080 (CAEN offer 26OFC.01101). "
                      "The offer has no A3818; the A5818 PCIe card (4 links) is €3,930 instead of the A4818 (+€2,850). "
                      "The 8-slot VME8008B is €4,890. ASSUMPTION: the digitizer reads out over an optical CONET fibre to the PC "
                      "(A4818 USB or A5818 PCIe). That needs a fibre path between the digitizer and the PC; if the PC sits behind a thick "
                      "wall (as at n_TOF) it may not exist. Do not rely on it: see the local-PC option."),
                  opt("v1730pc", "1 × V1730S + VME8004B + A4818 + a small PC next to it (no fibre to the DAQ room)", "buy",
                      add(V1730S, VME, (500, 800, 1500)), "guess",
                      "For a hall where the fibre cannot reach the DAQ room (n_TOF: thick wall, only Ethernet/HV/BNC pass). The mini-PC "
                      "reads the digitizer over USB and sends the data on Ethernet; its price is a guess."),
                  opt("dt5730", "2 × DT5730SB desktop (8 ch each), no crate", "buy", (9000, 10000, 12000), "catalog",
                      "$4,995 each from a third-party web reseller (low confidence). Not in the CAEN offer: ask. Cheaper than V1730S + crate (€19.4k).")],
         presets=dict(lean="v1730", self="v1730vme", upgrade="v1730vme"),
         questions=["V1730S, crate and link are quoted (€19.4k with VME8004B + A4818). Can a fibre run from the digitizer to the DAQ PC at the host site (not assumed at n_TOF)? The CEA PC probably has a PCIe slot (A5818); USB (A4818) is the safe default. CAEN: maximum fibre length and price.",
                    "Desktop DT5730SB (8 ch) × 2 instead, no crate? Not in the CAEN offer: ask the price (the offer's V1730S route is €19.4k)."]),

    # ------------------------------------------------------------------ Back scintillators
    dict(id="plastics", group="back", icon="slab", priority=1, name="Back scintillators (trigger leg + energy)",
         qty="4 arms",
         ntof="8 × 20 × 30 × 2 cm plastics + 8 PMTs, borrowed from a colleague in Italy. Pair trigger 2.3 % (3.3 % at LNL).",
         need="Something behind each wall to close the trigger leg. Big plates: X17/day ×7.8, 3σ in 1 day instead of 17. "
              "Build them ourselves (Pierfrancesco, 2026-10-16): buy raw plates, polish/wrap/couple in-house, buy only "
              "the light guides, borrow the PMTs. Analysis: trigger_scint/TRIGGER_OPTIONS.md §8 (2026-10-20).",
         options=[opt("borrow", "Borrow the 20 × 30 plastics + PMTs again (Italian lender)", "borrow", (0, 0, 0), "dylan"),
                  opt("buysmall", "Buy the same: 8 × 20 × 30 × 2 cm PVT, 1 × 2\" PMT each", "buy",
                      slabs(8, 20, 30, 2, '2"', 1, "PVT"), "model"),
                  opt("diy5", "Big plates, built in-house: 4 × 78 × 80 × 5 cm raw plates, bought guides, 8 borrowed PMTs", "buy",
                      CO.arms_diy(1, 78, 80, 5), "model",
                      "Pierfrancesco's plan: buy large raw slabs (~€2k a plate, Scionix; not yet in writing) and prepare them "
                      "ourselves. The high end is the worst case: CERN's ~€0.5/cm³ (~€16k a plate); TNE's milled EJ-200 (€0.26/cm³, "
                      "INFN Torino 2024) is ~€8.2k a plate. Adds 8 custom guides, wrapping, EJ-550/560 coupling "
                      "(TNE 2026 prices) and light-tight housings; workshop labour in kind."),
                  opt("diy5pmt", "Big plates, built in-house, with 8 new fast 2\" Hamamatsu PMTs", "buy",
                      tuple(_r(v + 8 * CO.PMT_FAST2_QUOTE) for v in CO.arms_diy(1, 78, 80, 5)), "model",
                      "As the in-house plates, plus 8 × €4,043 (Hamamatsu Italia offer I118460 to INFN Torino, 2026). The quoted "
                      "R1328U-53 is a biplanar phototube (gain ~1), so use it only as the price scale of a fast 2\" tube; for when "
                      "the PMTs cannot be borrowed."),
                  opt("diy5split", "Big plates split in 2, built in-house: 8 × 39 × 80 × 5 cm, 16 PMTs (8 borrowed + 8 bought)", "buy",
                      CO.arms_diy(2, 78, 80, 5, pmts_bought_per_arm=2), "model",
                      "Halves the γ/neutron singles and in-gate pile-up per channel, ×2 the light per bar; "
                      "4 % of legs land within 1 cm of the seam (the arm sum is unaffected)."),
                  opt("diy4", "Big plates, built in-house, 4 cm thick", "buy", CO.arms_diy(1, 78, 80, 4), "model",
                      "88 % of the 5 cm calorimetry; ~20 % fewer high-energy γ singles."),
                  opt("big5ps", "Big plates finished by the vendor: 4 × 78 × 80 × 5 cm polystyrene, 2 × 3\" PMTs", "buy",
                      slabs(4, 78, 80, 5, '3"', 2, "PS"), "model", "The 2026-10-02 plan (vendor-finished, new PMTs). "
                      "The deck's ~€93k includes HV + digitizer, counted separately here."),
                  opt("big5pvt", "Big plates finished by the vendor: 4 × 78 × 80 × 5 cm cast PVT, 2 × 3\" PMTs", "buy",
                      slabs(4, 78, 80, 5, '3"', 2, "PVT"), "model")],
         presets=dict(lean="borrow", self="borrow", upgrade="diy5"),
         questions=["Price check: TNE quoted EJ-200 at €0.26/cm³ (milled 50 × 50 × 200 mm blocks, 2024) and CERN paid ≈ €0.5/cm³ "
                    "(80 × 80 × 2 cm, 6k CHF), so if raw slabs are not much cheaper per cm³ a 5 cm plate is €8–16k, not ~€2k (the high end here). Gervino's raw-plate "
                    "RFQ to TNE (pending) settles it.",
                    "Pierfrancesco: is the ~€2k per plate for 78 × 80 × 5 cm, and which material (PVT EJ-200 class or polystyrene)? Get the Scionix quote in writing.",
                    "Gervino's Hamamatsu offer (R1328U-53, €4,043) is a biplanar phototube: which fast PMT did he mean?",
                    "Which PMTs are the 8 borrowed ones (2\" or 3\", model)? Light per plate: 2\" gives ~half of 3\" on a 5 cm end face.",
                    "Who machines/polishes the plate edges (CERN or INFN workshop) and glues the guides?",
                    "γ sensitivity at the chosen facility: hall dose rate and spectrum (ask), and a Geant4 run with the plate split in 2.",
                    "Build and test one prototype plate on the cosmic bench before buying four."]),
    dict(id="frames", group="back", icon="wrench", priority=3, name="Arm frames for ~32 kg plates",
         qty="4",
         ntof="Frames sized for the 20 × 30 plastics.",
         need="Only with the big plates.",
         options=[opt("skip", "Not needed (small plastics)", "skip", (0, 0, 0), "guess"),
                  opt("do", "Rework the 4 arm frames", "buy", (2000, 5000, 9000), "guess")],
         presets=dict(lean="skip", self="skip", upgrade="do"),
         questions=["Who designs the frames: CEA, CERN workshop or LNL?"]),

    # ------------------------------------------------------------------ LS
    dict(id="ls", group="ls", icon="ls", priority=4, name="Liquid scintillators",
         qty="4 cells",
         ntof="4 × 45 × 45 cm, one PMT each. 67–76 % of pulses had pile-up; unusable.",
         need="Not counted on. Alone they give 1.2 % pair acceptance; their problem was rate, not hardware.",
         options=[opt("skip", "Leave them out", "skip", (0, 0, 0), "model"),
                  opt("revive", "Revival: new PMTs + bases, coupling, refill", "buy", CO.LS_REVIVAL, "model",
                      "costs.py LS_REVIVAL."),
                  opt("rebuild", "Rebuild (Pierfrancesco): new cases, TiO2 paint, 2 PMTs per cell", "buy", (5000, 7000, 10000), "collab",
                      "Pierfrancesco, 2026-10-16: \"7000 euros only for the case+16 PMT\". He recalls low signal and a strong "
                      "position dependence, not pile-up.")],
         presets=dict(lean="skip", self="skip", upgrade="skip"),
         questions=["Bench test of one cell before spending anything?",
                    "Pile-up (n_TOF data) or low light + position dependence (Pierfrancesco's memory)? Probably both."]),

    # ------------------------------------------------------------------ Trigger
    dict(id="n1081b", group="trig", icon="nim", priority=1, name="Programmable trigger logic (CAEN N1081B)",
         qty="6 (as n_TOF); 5 if the FERS forms the wall ORs or there is no spare",
         ntof="6 × N1081B, rented from CERN (nTof_x17_DAQ/n1081b/n1081b_module_map.py): M1 wall OR (discriminates the "
              "16 428F segment sums), M2 plastic discriminators, M3 sector AND (20 ns), M4 Singles / Doubles / veto / master "
              "trigger → DREAM TCM, M5 scalers + time tags, M6 pulser and γ-flash countermeasures (mesh injection, SiPM blanking).",
         need="The same chain: M1–M5 carry over one for one. M6's γ-flash jobs go away with a DC beam, but the 1 Hz pedestal "
              "clock, the random pulser and a spare section for a dead input (M2's D1 input died at n_TOF; M1 was offline "
              "for 3 days) still need a 6th board. A FERS board per wall forms the wall OR itself and saves M1 (architecture D). The N1081B time-tag "
              "stream stops above ~50 Hz, so the trigger word goes to the digitizer; the prescale is a SCALER section "
              "(prescale item). Desktop DT1081Bs can be power-cycled one by one (pdu item).",
         options=[opt("borrow", "Rent from the CERN pool and take to the facility (hopefully) / LNL pool", "borrow", (0, 0, 0), "dylan",
                      "Dylan, 25 Nov 2026: we can hopefully rent the NIM modules from CERN and bring them to LNL. Fee and off-site use to ask the pool."),
                  opt("buy4", "Buy 4: FERS forms the wall ORs, clock from the TCM, no spare", "buy", times(4, N1081B), "quote",
                      "€6,980 each (CAEN offer 26OFC.01101; the guess was €3.5k)."),
                  opt("buy5", "Buy 5: M2–M6 with FERS wall ORs (D); or M1–M5 ganged, no spare", "buy", times(5, N1081B), "quote",
                      "€6,980 each (CAEN offer 26OFC.01101; the guess was €3.5k)."),
                  opt("buy6", "Buy 6 (as n_TOF): M1–M5 + clock, pulser and spare sections", "buy", times(6, N1081B), "quote",
                      "€6,980 each (CAEN offer 26OFC.01101; the guess was €3.5k).")],
         presets=dict(lean="borrow", self="buy5", upgrade="buy5"),
         questions=["CERN electronics pool: may rented N1081Bs go to LNL for ~5 months, and at what fee? Or does LNL have N1081Bs in its pool?",
                    "DT1081B (desktop) instead: same price? Each can then be power-cycled on its own outlet.",
                    "Can the DREAM TCM generate the 1 Hz clock / random trigger itself?",
                    "N1081B is €6,980 list, double the guess: ask for a volume discount on 5–6, and whether the boards ship on the current firmware (M6 was stuck on 2022.3). The DT1081B was not quoted."]),
    dict(id="prescale", group="trig", icon="nim", priority=1, name="Prescaler + trigger word (PAIR / SINGLE 1/P)",
         qty="1 unit + spare digitizer channels",
         ntof="Not needed: DREAM took every Single. The trigger was rebuilt offline from the digitizer hits "
              "(ntof_dream_merge/dream_trigger.py); the N1081B time tags dropped out above ~50 Hz.",
         need="The LNL trigger (FEASIBILITY_SIM §14.1): PAIR never prescaled, SINGLE prescaled 1/P (P = 5–10 at 1 µA, "
              "20–50 at 4 µA; SHAPES_GEANT §0), every event tagged with which output fired and the prescale count. "
              "Correction 2026-10-29 (daq_trigger/PLAN.md §3.2): the N1081B SCALER function IS a frequency divider "
              "(manual UM8139 p. 34, even factors; API scale 1…10⁸), so one spare N1081B section is the prescaler, to be "
              "bench-tested. The trigger word goes into 3–4 spare channels of the PMT digitizer.",
         options=[opt("n1081b", "N1081B SCALER section as ÷P (spare section) + word on spare digitizer channels", "skip",
                      (0, 0, 0), "model", "Needs bench test T1 (even P only?). Falls back to the N1145 option."),
                  opt("n1145", "Preset counter as prescaler (CAEN N1145 class) + word on spare digitizer channels", "buy",
                      (1500, 2500, 3500), "guess", "Quote on request. Uses 3–4 of the 8 free channels of the 16-ch PMT digitizer."),
                  opt("fpga", "FPGA logic unit (CAEN DT5495 / V2495 class): prescale, trigger word, busy, time stamps", "buy",
                      (4510, 6000, 8000), "quote",
                      "DT5495 unit €4,510 (CAEN offer 26OFC.01101); the NIM/LVDS mezzanines (A395D) are not in the offer, so the "
                      "rest is a guess. Firmware written in-house (weeks). Could also absorb M3–M5 later.")],
         presets=dict(lean="n1081b", self="n1081b", upgrade="fpga"),
         questions=["Bench test: N1081B SCALER ÷P for P = 2, 4, 5, 10, 50 (the manual says even factors only).",
                    "Does the DREAM TCM record an external trigger pattern / latch input bits per event?"],
         added=True),
    dict(id="fifo", group="trig", icon="nim", priority=1, name="Linear fan-in/fan-outs (428F / N625 class)",
         qty="6 modules (4 wall sums + 2 plastics); 8 with split plates",
         ntof="6, rented from CERN: one LeCroy 428F per wall summed the top + bottom ends of each 4-bar segment (16 sums "
              "into M1); two more fanned the 8 plastic PMTs out to the digitizer and M2 from 2026-07-17 (the BNC-T split "
              "had halved the amplitude; the FIFO gave ~2× and a cleaner pulse).",
         need="The same 6 for the as-built walls and plastics. The big 2-PMT plates keep 8 PMTs, so 2 plastic FIFOs still "
              "do; the split plates (16 PMTs) need 4. If the FERS forms the wall ORs, the 4 wall-sum FIFOs go, and an N979 "
              "(active split item) replaces the 2 plastic FIFOs: then none are needed.",
         options=[opt("none", "None: FERS wall ORs + N979 for the PMTs (architecture D)", "skip", (0, 0, 0), "model"),
                  opt("borrow", "Rent from the CERN pool again (hopefully, 25 Nov) / LNL pool", "borrow", (0, 0, 0), "guess"),
                  opt("buy4", "Buy 4 new for the wall sums (ganged walls, N979 for the PMTs; PLAN B)", "buy", times(4, FIFO), "quote",
                      "N625 €2,290 each (CAEN offer 26OFC.01101)."),
                  opt("used", "Buy 6 used LeCroy 428F (surplus market)", "buy", times(6, (400, 700, 1200)), "guess",
                      "Surplus prices; condition and calibration unknown, so buy 7 for a spare."),
                  opt("buy2", "Buy 2 new (plastics only; FERS forms the wall ORs)", "buy", times(2, FIFO), "quote",
                      "N625 €2,290 each (CAEN offer 26OFC.01101)."),
                  opt("buy6", "Buy 6 new quad linear FIFOs (CAEN N625 class)", "buy", times(6, FIFO), "quote",
                      "N625 €2,290 each (CAEN offer 26OFC.01101).")],
         presets=dict(lean="borrow", self="buy4", upgrade="none"),
         questions=["Does LNL have linear fan-in/fan-outs to lend?"]),
    dict(id="n979", group="trig", icon="nim", priority=1, name="Active split: fast amplifiers (CAEN N979 class)",
         qty="1 (PMTs) · 3 (PMTs + ganged walls)",
         ntof="None: BNC-T splits halved the plastic amplitude until the FIFOs replaced them (2026-07-17).",
         need="Every PMT goes to both the digitizer and the trigger. A 16-ch amplifier with two bridged outputs per channel "
              "(ask for ×2 gain) gives full amplitude on both (daq_trigger/PLAN.md §5.2). One for the 8–16 PMTs; three if "
              "the ganged walls are split too (PLAN B). SiPM inputs on FERS are not split.",
         options=[opt("skip", "None: passive splitters + FIFOs (as n_TOF)", "skip", (0, 0, 0), "model"),
                  opt("one", "1 × N979 for the PMTs", "buy", N979, "quote", "€3,540 (CAEN offer 26OFC.01101); bench test T3."),
                  opt("three", "3 × N979: PMTs + 32 ganged wall channels", "buy", times(3, N979), "quote", "€3,540 each (CAEN offer 26OFC.01101).")],
         presets=dict(lean="skip", self="one", upgrade="one"),
         questions=["CAEN: does the quoted N979 (€3,540) come with the ×2 gain? The offer does not say.",
                    "Bench test T3: N979 vs passive split vs FIFO on a plastic PMT (amplitude, noise, MIP threshold)."],
         added=True),
    dict(id="splitters", group="trig", icon="cable", priority=1, name="Signal splitters + trigger patch cables",
         qty="~40 splits, ~150 LEMO cables, adapters",
         ntof="Dozens of BNC-T / LEMO splitters (each wall channel to the ADQ14 and to the 428F; the plastics until "
              "2026-07-17) and the LEMO patch between the 6 N1081Bs (~100 cables); all CERN's.",
         need="Every signal that goes to both a digitizer and the trigger needs a split: the 32 ganged wall channels and "
              "spares (~40), passive 50 Ω resistive splitters rather than BNC-Ts. The patch: ~70 inputs and ~50 outputs "
              "in use across the 6 N1081Bs (module map) plus the FIFO and DAQ links, so ~150 LEMO cables of 0.5–3 m, "
              "plus LEMO↔BNC adapters. The trigger delays are set in the N1081B gate&delay, so no delay boxes.",
         options=[opt("borrow", "Borrow (LNL pool)", "borrow", (0, 0, 0), "guess"),
                  opt("ntof", "LEMO cables, Ts and adapters from n_TOF (very likely); buy 40 splitters", "buy",
                      tuple(_r(40 * a) for a in (10, 40, 84)), "catalog",
                      "Dylan, 25 Nov 2026: n_TOF lends its LEMO cables and Ts if we return them: ~60 × 16 ns, ~60 × 5 ns, "
                      "~20 × 2 ns, ~20 × 1 ns and ~30 Ts (estimate; inventory lemo_ntof, lemo_t_ntof). That covers the ~150 "
                      "connections, and the small connectors and adapters come with them. Only the matched splitters are bought."),
                  opt("buy", "40 resistive splitters + 150 LEMO cables + adapters", "buy",
                      tuple(_r(40 * a + 150 * b + c) for a, b, c in zip((10, 40, 84), (25, 37, 49), (300, 500, 1000))),
                      "catalog", "Splitter: BNC-T €4 (not matched) to Mini-Circuits ZFRSC-42-S+ €84 (DigiKey). LEMO 00 cable "
                      "made up €49 (koax24, 0.5–3 m), or ~€35 home-made (plug €16 at 10+, DigiKey). LEMO↔BNC adapter €24 (Farnell)."),
                  opt("patch", "LEMO patch + adapters only (FERS walls, N979 split)", "buy", (4000, 5500, 8000), "catalog",
                      "~150 LEMO 00 cables: €49 each made up (koax24) or ~€35 home-made; 20 LEMO↔BNC adapters at €24.")],
         presets=dict(lean="ntof", self="buy", upgrade="patch"),
         questions=["n_TOF: confirm the LEMO loan (cables + Ts) for the run dates; count the cables by length.",
                    "With the FERS reading bar ends, where is the split: on the LEMO adapter boards (lemo item) or in front of them?"],
         added=True),
    dict(id="nimcrate", group="trig", icon="crate", priority=1, name="NIM bins (crates + power)",
         qty="2–3 bins: the CEA one + 1 or 2",
         ntof="n_TOF / CERN.",
         need="We own no NIM modules or bins. Slots: 6 N1081B × 2 = 12, 6 FIFOs = 6, the prescaler 1, 2–4 N1470 × 2 = 4–8: 23–27 slots, so three "
              "12-slot bins (two are full with no room for a spare). One comes with the DREAM loan from CEA. With FERS on the walls "
              "(architecture D): 5 N1081B × 2, 1 N979, the dual timer, 2 N1470 × 2 = ~16 slots, so the CEA bin + 1. Self now reads the walls "
              "ganged (M1 + 4 wall-sum FIFOs: ~20 slots), still the CEA bin + 1.",
         options=[opt("cea", "The CEA bin only (with DREAM)", "borrow", (0, 0, 0), "dylan", "Not enough slots."),
                  opt("cea_lnl", "CEA bin + borrow 2 at LNL", "borrow", (0, 0, 0), "guess"),
                  opt("cea_1", "CEA bin + buy 1 (architecture D)", "buy", NIM_CRATE, "quote",
                      "CAEN NIM8303/30 (5U, 12 slots, 300 W) €5,110; the 7U NIM8301/30 is €6,220 (CAEN offer 26OFC.01101). "
                      "GANIL 2018 tender: €4,390 per 600 W bin ex VAT (TED 504720-2018) is the low end."),
                  opt("cea_used", "CEA bin + 1 used bin (eBay / surplus)", "buy", (300, 800, 1500), "catalog",
                      "Used Ortec 4001C + 4002A ~$900; Mech-Tronics + supply $234 sold. Check the supply's current."),
                  opt("cea_buy1", "CEA bin + borrow 1 at LNL + buy 1", "buy", NIM_CRATE, "guess"),
                  opt("cea_buy", "CEA bin + buy 2", "buy", times(2, NIM_CRATE), "guess")],
         presets=dict(lean="cea_lnl", self="cea_1", upgrade="cea_1"),
         questions=["Can LNL lend NIM bins? Is the CEA bin a full 12-slot one with enough current for the N1081Bs?"]),
    dict(id="gate", group="trig", icon="nim", priority=3, name="Dual timer (N93B class): fallback busy, beam gate",
         qty="1",
         ntof="N93B 30 ms gate on the n_TOF PS pulse (CERN's).",
         need="Fallback only (daq_trigger/PLAN.md §4.2, updated 2026-10-29): the DREAM TCM has a busy output (a LEMO "
              "has to be soldered on, TODO Dylan), so the trigger vetoes on it plus a short N1081B hold gate. If the "
              "busy line fails, a 330–350 µs gate after every trigger does the same job for ≤ 1 % live at LNL. The "
              "N1081B cannot make it (gate ≤ 10 µs). Also the beam gate at a pulsed facility.",
         options=[opt("borrow", "Borrow a dual timer (LNL / CERN pool)", "borrow", (0, 0, 0), "guess",
                      "Hope: it is a simple NIM module that many labs have (CERN type 2255 class). No used price was found, so there is no used-purchase option."),
                  opt("new", "New dual timer (CAEN N93B): the realistic backup", "buy", N93B, "quote", "€2,720 (CAEN offer 26OFC.01101).")],
         presets=dict(lean="borrow", self="borrow", upgrade="new"),
         questions=["TODO before the run: solder a LEMO onto the DREAM TCM busy output; measure level, polarity, delays.",
                    "Does LNL's or CERN's pool have an N93B / dual timer to lend? If not, buy the new one (€2,720)."]),
    dict(id="pdu", group="trig", icon="psu", priority=2, name="Remote power: switched PDUs",
         qty="2 (trigger rack; readout + computing)",
         ntof="None: wedged N1081Bs waited hours or days for someone at the crate (no remote reboot).",
         need="Power-cycle each N1081B (or its NIM bin), the DREAM 5 V supply, the digitizer crate and the PCs from "
              "a script (daq_trigger/PLAN.md §7). Load ~2.1 kW (~9 A at 230 V) in all, on two circuits. With DT1081B "
              "desktops each board gets its own outlet.",
         options=[opt("bin", "NETIO PowerPDU 4KS on the N1081B bin only", "buy", (250, 290, 350), "catalog",
                      "~£245 ex VAT. Cycles the whole bin."),
                  opt("two", "NETIO PowerPDU 8KS (trigger) + Gude 8226-1 12 outlets, 2 × 16 A (rest)", "buy",
                      (1150, 1270, 1550), "catalog", "~£438 ex VAT and €741 ex VAT.")],
         presets=dict(lean="bin", self="two", upgrade="two"),
         questions=["DT1081B (desktop) price vs N1081B: if equal, buy desktops and cycle each board on its own outlet.",
                    "Can CAEN give SSH reboot access (port 22 stayed up through every wedge)?",
                    "How many 16 A circuits at the LNL set-up; UPS?"],
         added=True),

    # ------------------------------------------------------------------ site
    # 2026-11-11: the target is an end cap on the beam pipe, not a chamber (lnl/target/TARGET_REVIEW.md §4.8, §6).
    dict(id="chamber", group="site", icon="target", priority=1, name="Target end caps on the beam pipe (no chamber)",
         qty="a handful per campaign",
         ntof="The ³He capsule and n_TOF beam line.",
         need="The target is the end of the beam pipe: proposed, a one-piece Al 6061-T6 end cap with a flat face at 45° "
              "(0.4–0.5 mm over Ø20) coated with ≥ 12 µm of Cu; fallbacks, Pierfrancesco's Cu ogive (electroformed) or an Al "
              "ogive with Cu plated over the whole inside. Each cap is pressure-tested. Replaces the thin CFRP chamber of the "
              "October baseline (11 Nov review).",
         options=[opt("lnl", "LNL workshop makes the caps", "borrow", None, "unknown"),
                  opt("cap", "We have Al caps made and Cu-coated (~5)", "buy", (2000, 4000, 6000), "guess",
                      "< 1 k€ a piece and 1–3 weeks for the machining (estimate), plus the Cu coating, a handful per campaign "
                      "(TARGET_REVIEW.md §4.8)."),
                  opt("ogive", "Fallback: Cu ogives, electroformed (2–3)", "buy", (3000, 7000, 15000), "guess",
                      "1.5–5 k€ a piece electroformed (~0.5 k€ in-house); an Al ogive with plated Cu is 1–4 k€ (estimates).")],
         presets=dict(lean="lnl", self="cap", upgrade="cap"),
         questions=["Ask Pierfrancesco: can the LNL workshop turn a 0.4–0.5 mm Al wall, and who coats 10–15 µm of Cu on it below ~150 °C?",
                    "Would he accept a flat face at 45° instead of his ogive?"],
         added=True),
    dict(id="fastvalve", group="site", icon="target", priority=1, name="Fast-closing valve upstream of the target",
         qty="1",
         ntof="—",
         need="The target cap is the vacuum wall and the beam stop at once, so a cracked cap must not vent the accelerator: "
              "a fast-closing valve on the line, with a vacuum sensor at the target (11 Nov review).",
         options=[opt("lnl", "LNL has one on the line", "borrow", None, "unknown"),
                  opt("buy", "Buy a fast valve + sensor", "buy", (5000, 7500, 10000), "guess",
                      "5–10 k€ if LNL has none (estimate, TARGET_REVIEW.md §4.8).")],
         presets=dict(lean="lnl", self="buy", upgrade="buy"),
         questions=["Ask LNL: is there a fast-closing valve upstream of the target station on AN2000 / CN?"],
         added=True),
    dict(id="targets", group="site", icon="target", priority=1, name="Lithium films (rolled Li metal, pressed on the cap)",
         qty="~5–10 films",
         ntof="—",
         need="10–12 µm of Li metal along the beam, rolled and pressed on in an argon glovebox as LNL's CN group does now; "
              "spares for a swap each week at 1 µA; a one-week film test first. A thin LiF only for a 441 keV check. "
              "Replaces the Li₂O / LiF films of the October baseline (11 Nov review).",
         options=[opt("lnl", "LNL's CN group (glovebox, rolling, moulds)", "borrow", None, "unknown"),
                  opt("buy", "Li foil, moulds, transfer vessel", "buy", (500, 1500, 3000), "guess")],
         presets=dict(lean="lnl", self="lnl", upgrade="lnl"),
         questions=["Pierfrancesco: how thin can a rolled foil be made reproducibly (8–12 µm), and how does it travel from the glovebox to the line?",
                    "LNL target lab: ¹¹B / ¹⁹F contamination of the Li metal, and the vacuum at the target (the LiOH conversion rate)."],
         added=True),
    dict(id="daqpc", group="site", icon="pc", priority=1, name="DAQ computers + storage",
         qty="DAQ PC + disks",
         ntof="CEA's DAQ PC + CERN EOS.",
         need="The DAQ computer comes from CEA with DREAM (confirmed). Local disks, copy to EOS.",
         options=[opt("cea", "Borrow from CEA with DREAM", "borrow", (0, 0, 0), "confirmed"),
                  opt("buy", "Fallback: 1 new PC + disks", "buy", (2000, 3500, 6000), "guess")],
         presets=dict(lean="cea", self="cea", upgrade="cea"),
         questions=[]),
    dict(id="cabling", group="site", icon="cable", priority=2, name="HV, signal and network cabling",
         qty="SHV ×24, LEMO patch, Ethernet",
         ntof="Mostly CERN's.",
         need="SHV cables for 16–24 HV channels (10 m SHV–SHV RG58 €64, DigiKey), long signal runs to the rack, a network "
              "switch (24-port GbE ~€85). The trigger patch is in \"Signal splitters + trigger patch cables\".",
         options=[opt("borrow", "Borrow", "borrow", (0, 0, 0), "guess"),
                  opt("buy", "Buy", "buy", (1500, 3000, 5000), "guess")],
         presets=dict(lean="borrow", self="buy", upgrade="buy"),
         questions=["Does LNL supply SHV / signal cables and network in the hall? Nothing from n_TOF comes with us."]),
    dict(id="transport", group="site", icon="truck", priority=2, name="Transport CERN → LNL (and back), insurance",
         qty="1 return trip",
         ntof="—",
         need="A truck or van for the arms, electronics and racks; insurance for the DREAM loan.",
         options=[opt("buy", "Van / courier both ways", "buy", (800, 2000, 4000), "catalog",
                      "Large van ~€50/day ex VAT (2022 quote, Trieste) to ~€86/day (Geneva average), + fuel and tolls; "
                      "one-way Geneva → Italy hires are often refused, so rent a return trip. A pallet (≤ 520 kg) "
                      "France → Italy is ~€134 (Eurosender). Insurance for DREAM not included.")],
         presets=dict(lean="buy", self="buy", upgrade="buy"),
         questions=["Does LNL or the institute pay transport? Insurance for borrowed items?"]),
    dict(id="mech", group="site", icon="wrench", priority=2, name="Support structure and alignment",
         qty="1",
         ntof="The n_TOF stand. It stays at CERN: nothing from n_TOF comes with us.",
         need="Hold the four arms around the LNL beam line at 1.4 m beam height (or whatever it is).",
         options=[opt("new", "New stand", "buy", (4000, 8000, 15000), "guess"),
                  opt("profile", "Aluminium-profile stand built in-house (40 × 40, ~40 m)", "buy", (1500, 2500, 4000), "catalog",
                      "Profile €15/m (Motedis) to €39/m (item); brackets ~£13 each; + plates, feet, arm mounts."),
                  opt("lnl", "Adapt an LNL support / profile frame", "buy", (1500, 4000, 8000), "guess")],
         presets=dict(lean="lnl", self="new", upgrade="new"),
         questions=["Beam height and floor space at LNL? Does LNL have a frame or optical table to adapt?"], added=True),
]

PRESETS = [
    dict(id="lean", name="Lean", sub="borrow everything we can"),
    dict(id="self", name="Self-sufficient", sub="buy all but DREAM"),
    dict(id="upgrade", name="Upgrade", sub="+ big plates, 320 ch, 20 bars"),
]
