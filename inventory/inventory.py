#!/usr/bin/env python3
"""inventory.py -- the MX17 hardware that exists: what we have, who owns it, where it is, whether we may take it.

    python3 inventory/inventory.py        # -> inventory/out/inventory.json + inventory/INVENTORY.md

The single list of physical assets, for every facility study. It records facts about things, not plans:
  - a study's plan (e.g. lnl_x17/planning/plan.py HARDWARE) refers to assets here by id (`inv=[...]`) and adds
    what that run needs, by when, and who we ask;
  - budget/items.py prices what we do NOT have (buy / borrow options). `budget` below names the items.py id.

Fields
  id      short, stable; never reuse one
  name    what it is; qty how many (text)
  cat     mm | readout | scint | trigger | daq | power | gas | target | site
  owner   who owns it (the lender if we borrow it)
  where   where it is now (last known); (ask) if unknown
  cond    good | fix | rebulk | partial | unknown
  avail   ours       ours to take to any run
          lend       owner lends it on request (ask each time); a pool item goes back into the owner's pool after a run
          held       the owner keeps it set aside for MX17 (at the owner's site); tell them before taking it
          returned   was lent for n_TOF and has gone back; must be asked for again
          stays      stays where it is (facility equipment), not available to other runs
  contact our contact for it
  budget  the budget/items.py item id that prices a replacement or the missing part, if any
  note    facts; sources in brackets

Unknown facts are written (ask). Dates are absolute. Update `UPDATED` and the note when a fact changes.
"""
from __future__ import annotations

import json
from pathlib import Path

UPDATED = "2026-12-10"
HERE = Path(__file__).resolve().parent

CATS = dict(mm="Micromegas", readout="Micromegas readout", scint="Scintillators", trigger="Trigger logic and cables",
            daq="DAQ computing", power="Power", gas="Gas", target="Target", site="Site and mechanics")

ASSETS = [
    # --- Micromegas (budget/items.py MM_STATUS holds the bench numbers)
    dict(id="mmA", name="Micromegas A (det3)", qty="1", cat="mm", owner="MX17 collaboration", where="CEA Saclay", cond="good",
         avail="ours", contact="Dylan", budget="windows",
         note="Best chamber: 92.9 % within 5 mm on the cosmic bench. Bulked by Stephan (CEA), 15 Jun 2026."),
    dict(id="mmB", name="Micromegas B (det2)", qty="1", cat="mm", owner="MX17 collaboration", where="CEA Saclay", cond="fix",
         avail="ours", contact="Dylan / Stephan (CEA)", budget="driftfix",
         note="91.3 % on the bench. Drift needs a repair, likely just an electrical connection (Dylan, 19 Nov 2026)."),
    dict(id="mmC", name="Micromegas C (det6)", qty="1", cat="mm", owner="MX17 collaboration", where="CEA Saclay", cond="rebulk",
         avail="ours", contact="Dylan / CEA", budget="rebulk", note="57.8 % within 5 mm, spark-limited; needs re-bulking at CEA."),
    dict(id="mmD", name="Micromegas D (det7)", qty="1", cat="mm", owner="MX17 collaboration", where="CEA Saclay", cond="rebulk",
         avail="ours", contact="Dylan / CEA", budget="rebulk", note="43.1 % within 5 mm; ~130 of 512 X channels dead. Needs re-bulking."),
    dict(id="mmE", name="Micromegas E (det4)", qty="1", cat="mm", owner="MX17 collaboration", where="CEA Saclay", cond="partial",
         avail="ours", contact="Dylan / CEA", budget="rebulk",
         note="62 % of the area does not amplify, in fixed stripes along X; the rest is a normal chamber (77 % efficient). Ran in the "
              "banco/P2 DREAM crate at the SPS, Jul 2026 (nTof_x17/mx_june_cosmic_qa/det4_sps_assessment/DET4_SPS_ASSESSMENT.md). "
              "All five chambers A–E are at CEA Saclay (Dylan, 25 Nov 2026)."),
    # --- Micromegas readout
    dict(id="m1cern", name="M1 multiplex cards, good (CERN design)", qty="4", cat="readout", owner="MX17 collaboration (ask)", where="CEA Saclay",
         cond="good", avail="ours", contact="Dylan", budget="m1", note="The clean cards; ran on A at n_TOF. 4 good M1 cards at CEA (Dylan, 25 Nov 2026)."),
    dict(id="m1ital", name="M1 multiplex cards, bad (Italian)", qty="20", cat="readout", owner="MX17 collaboration (ask)", where="CEA Saclay",
         cond="partial", avail="ours", contact="Dylan", budget="m1",
         note="Noisy at n_TOF (B, C, D) and on E; replacing them is budget item m1. 20 bad M1 cards at CEA (Dylan, 25 Nov 2026; was counted as 12)."),
    dict(id="m4card", name="M4 cards", qty="4", cat="readout", owner="MX17 collaboration (ask)", where="CEA Saclay", cond="unknown",
         avail="ours", contact="Dylan", budget="", note="At CEA (Dylan, 25 Nov 2026). Role and condition to write down (ask)."),
    dict(id="m2card", name="M2 cards", qty="16", cat="readout", owner="MX17 collaboration (ask)", where="CEA Saclay", cond="unknown",
         avail="ours", contact="Dylan", budget="", note="At CEA (Dylan, 25 Nov 2026). Role and condition to write down (ask)."),
    dict(id="dream", name="DREAM DAQ core: TCM + network card + the DREAM rack with its NIM bin", qty="1 TCM, 1 network card, 1 rack with a NIM bin", cat="readout",
         owner="CEA Saclay", where="CEA Saclay", cond="good", avail="held", contact="Stephan (CEA)", budget="dream",
         note="Kept for MX17 at CEA (Dylan, 25 Nov 2026). The FEUs and the cables are separate (dream_feu, dreamcab). The DREAM rack "
              "has its own NIM bin, which held the N1081Bs at n_TOF (Dylan, 8 Dec 2026). The TCM ↔ FEU links are plain Ethernet "
              "cables that come with the FEUs; the rack also holds the network card, the FEU and TCM network cables and the FEU LV cables (Dylan, 8 Dec). The 10 GbE PC card is Dylan's own (dylan_nic). Liability ~€72k for the full n_TOF system. The TCM busy "
              "output has no LEMO fitted yet (daq_trigger/PLAN.md §4.2)."),
    dict(id="dream_feu", name="DREAM FEUs", qty="8 used at n_TOF", cat="readout", owner="CEA Saclay", where="CEA Saclay (common pool)",
         cond="good", avail="lend", contact="Stephan (CEA)", budget="dream",
         note="Back in CEA's common pool after n_TOF (Dylan, 25 Nov 2026): ask for them for each run."),
    dict(id="dreamcab", name="FEU ↔ M1 cables, 2 m", qty="64 used at n_TOF", cat="readout", owner="CEA Saclay", where="CEA Saclay (common pool)",
         cond="good", avail="lend", contact="Stephan (CEA)", budget="dreamcab",
         note="Back in CEA's common pool with the FEUs (Dylan, 25 Nov 2026): ask for them for each run."),
    # --- Scintillators
    dict(id="walls", name="SiPM walls, 20 EJ-212 bars each, + summing boards", qty="4", cat="scint", owner="INFN (bars bought by INFN Torino)",
         where="(ask)", cond="partial", avail="lend", contact="Pierfrancesco / G. Gervino", budget="sipmcomp",
         note="16 of 20 bars read per wall at n_TOF (ganged LEMO outputs, 4 bars each). Summing boards: INFN Milano 'SiPM gamma-flash recovery' Rev.01, 12 bar-end inputs, 3 group outputs (OUT1-3), a bias-input LEMO (70 V max; not an output) and a TTL ENABLE each (open or high = on), +12 V supply, no ±6 V (MX17_Documentation/sipm_wall/summing_board/README.md, 15 Dec 2026); 12 at n_TOF (2 per bar end on two walls, 1 on the other two; Dylan's photos of 17 Jul 2026). Pierfrancesco: usable for the LNL run (18 Nov 2026)."),
    dict(id="bars_spare", name="EJ-212 spare bars 3 × 26 × 500 mm", qty="8", cat="scint", owner="INFN Torino", where="(ask)", cond="good",
         avail="lend", contact="G. Gervino", budget="", note="TNE 00412/2025: 88 bought = 80 + 8 spares."),
    dict(id="plast_small", name="Plastic scintillators 20 × 30 × 2 cm", qty="8", cat="scint", owner="(ask) lender", where="(ask)", cond="good",
         avail="lend", contact="Pierfrancesco", budget="plastics", note="Two per arm at n_TOF. Available again for LNL (Pierfrancesco)."),
    dict(id="pmt_small", name="PMTs for the small plastics", qty="8", cat="scint", owner="(ask) lender", where="back with the lender",
         cond="good", avail="returned", contact="Pierfrancesco", budget="plastics", note="Went back after n_TOF; must be found again."),
    dict(id="ls", name="Liquid scintillator cells 45 × 45 cm", qty="4", cat="scint", owner="(ask)", where="(ask)", cond="unknown",
         avail="ours", contact="Pierfrancesco", budget="ls", note="JUNO liquid scintillator (LAB + PPO + bis-MSB, collected from Germany, n_TOF run report): 70 L (PF, 26 Nov 2026). The 4 n_TOF cells (CFRP cans, 40 µm Al liner, one 1.5\" PMT through a funnel) gave ~1 pe/MeV, so a MIP was ~3 pe against a 16–18 mV threshold; cell C (PMT on top) likely had a bubble at the PMT (lnl_x17/liquid/LIQUID_PLAN.md §2, 4 Dec 2026). The cans are not to be reused; the liquid is: new acrylic bars, PMTs at both ends. Where the liquid is now, and how much sat in the cans: ask PF."),
    dict(id="adq14", name="n_TOF ADQ14 digitizers", qty="(n_TOF)", cat="daq", owner="CERN n_TOF", where="CERN n_TOF", cond="good",
         avail="stays", contact="n_TOF", budget="sipmdaq", note="Recorded the scintillators at n_TOF; they stay there."),
    # --- Trigger logic (all rented from CERN for n_TOF)
    dict(id="n1081b_cern", name="CAEN N1081B programmable logic", qty="6", cat="trigger", owner="CERN electronics pool", where="CERN pool",
         cond="good", avail="returned", contact="CERN pool", budget="n1081b", note="Rented for n_TOF; none comes with us. Dylan's rentals (CERN epool, read 25 Nov 2026): CEP-05940009 and CEP-05940016, 30 Jun–13 Aug 2026. Pool catalogue CEP-0594: 70.30 CHF/month, SPECIAL support category, 5 in stock."),
    dict(id="fifo_cern", name="Linear fan-in/fan-outs (428F)", qty="6", cat="trigger", owner="CERN electronics pool", where="CERN pool",
         cond="good", avail="returned", contact="CERN pool", budget="fifo", note="Rented for n_TOF. Dylan's rentals (CERN epool, 25 Nov 2026): 7 × LeCroy 428F (CEP-45460169, -207, -217, -227, -246, -313, -346) and 1 × LeCroy 628 (CEP-49000002), 30 Jun–13 Aug 2026; one 428F returned on 7 Jul. Pool catalogue: 428F CEP-4546 14.76 CHF/month, 16 in stock; 628 CEP-4900 1.08 CHF/month, none in stock."),
    dict(id="n93b_cern", name="CAEN N93B dual timer", qty="1", cat="trigger", owner="CERN electronics pool", where="CERN pool",
         cond="good", avail="returned", contact="CERN pool", budget="gate", note="Rented for n_TOF: CEP-48690173, 30 Jun–13 Aug 2026 (CERN epool, 25 Nov 2026). Pool catalogue CEP-4869 14.96 CHF/month, 19 in stock."),
    # --- Cables and connectors (n_TOF's own)
    dict(id="lemo_ntof", name="LEMO 00 coax cables, by delay", qty="~60 × 16 ns, ~60 × 5 ns, ~20 × 2 ns, ~20 × 1 ns", cat="trigger",
         owner="CERN n_TOF", where="CERN n_TOF", cond="good", avail="lend", contact="n_TOF", budget="splitters",
         note="The cables of the 2026 set-up. The lengths are Dylan's estimate (25 Nov 2026), not a count. They agree with the "
              "connections in use: ~120 N1081B inputs and outputs (nTof_x17_DAQ/n1081b/n1081b_module_map.py) plus the wall, "
              "plastic and FIFO links, ~150 in all (budget/items.py splitters). At ~5 ns/m: 16 ns ≈ 3.2 m, 5 ns ≈ 1 m, "
              "2 ns ≈ 40 cm, 1 ns ≈ 20 cm. n_TOF lends them if we return them (Dylan, 25 Nov 2026)."),
    dict(id="lemo_t_ntof", name="LEMO T connectors and small adapters", qty="~30 Ts (+ adapters: count)", cat="trigger",
         owner="CERN n_TOF", where="CERN n_TOF", cond="good", avail="lend", contact="n_TOF", budget="splitters",
         note="Dylan's estimate (25 Nov 2026). Lent with the cables, to be returned."),
    # --- Power
    dict(id="lv_dream", name="Delta Elektronika SM 15-100 LV supply, 0–15 V / 100 A (DREAM FEUs + TCM)", qty="1", cat="power",
         owner="ours (Dylan, 15 Dec 2026); a 'FALSTAFF' label on top", where="with Dylan", cond="good", avail="ours", contact="Dylan", budget="lvfeu",
         note="Found by Dylan and tested on 15 Dec 2026: output on and working. Same SM1500 family as the n_TOF supply, same CV ripple "
              "(2 mV rms vs 1.8 mV), finer setting at 5.4 V. Needs a wire link in the 2-pin interlock CON A (the plug was missing; "
              "fit a 3.81 mm plug with a bridge), and its keylock was on (hold DISPLAY SETTINGS + DISPLAY LIMITS 3 s). "
              "Replaces the rental of the n_TOF supply: a Delta SM3545-D, CERN pool CEP-01270008, rented 25 Mar–13 Aug 2026 "
              "and run at 5.4 V (catalogue CEP-0127, 24.88 CHF/month). Not the Wiener PL512 assumed before 25 Nov."),
    dict(id="hv_ntof", name="CAEN HV mainframe (MM, PMTs)", qty="1", cat="power", owner="(ask) CERN / n_TOF", where="CERN n_TOF", cond="good",
         avail="stays", contact="n_TOF", budget="hvmm", note="Driven by our caen_hv_py at n_TOF."),
    # --- DAQ computing
    dict(id="daqpc", name="DAQ PC (DREAM + run control)", qty="1", cat="daq", owner="CEA Saclay", where="CEA Saclay", cond="good",
         avail="held", contact="Stephan (CEA)", budget="daqpc",
         note="Not Dylan's (19 Nov 2026); kept for MX17 at CEA with the DREAM core (Dylan, 25 Nov 2026)."),
    dict(id="switch", name="Network switch, GiGaPlus S25-0802T (8 × 2.5 GbE + 2 × 10 GbE, unmanaged)", qty="1", cat="daq", owner="Dylan", where="with Dylan", cond="good", avail="ours",
         contact="Dylan", budget="", note="Dylan's own (19 Nov 2026): the high-speed switch of the n_TOF DAQ (from 22 Jul 2026; jumbo frames passed). "
              "Amazon B0FS5XS5M9. Dylan brings it to LNL (8 Dec 2026)."),
    dict(id="dylan_nic", name="10 GbE PCIe network card, TP-Link TX401 (AQC113)", qty="1", cat="daq", owner="Dylan", where="in the CEA DAQ PC (ask) or with Dylan",
         cond="good", avail="ours", contact="Dylan", budget="",
         note="Dylan's own (8 Dec 2026). Fitted in the DAQ PC at n_TOF on 22 Jul 2026 for the raw DREAM data (nTof_x17_DAQ "
              "docs/network_upgrade_10g/). Dylan brings it to LNL with his switch."),
    # --- Site and mechanics
    dict(id="ntof_frame", name="n_TOF arm frame: aluminium profile box with four arm slots, black chamber and wall brackets", qty="1", cat="site",
         owner="(ask) INFN Roma (Cisbani / De Angelis built the Micromegas supports, Jun 2026)", where="CERN n_TOF EAR2; working assumption (Dylan, 10 Dec 2026): still assembled with its 4 SiPM wall planes, and it comes to LNL as it is", cond="good",
         avail="lend", contact="Pierfrancesco",
         note="Held the four arms around the vertical EAR2 beam, windows at ±204 mm (photos 2–22 Jul 2026; lnl_x17 mechanics/CAD_INVENTORY.md). "
              "Pierfrancesco's STEP of the four arms came on 10 Dec 2026 (lnl_x17 CAD_INVENTORY.md §2.1, 3D view on Dylan's notes site). It gives the frame: four corner "
              "posts of 55 × 55 mm profile, 679 mm over, 783 mm long (475 mm upstream to 308 mm downstream of the target at n_TOF's orientation), in the corners "
              "between the four SiPM wall planes (each 620 mm along the beam, 569 mm across, 312–342 mm from the beam). The file has one square post; Dylan "
              "remembers square corners, so lnl_x17 puts it at all four. The end squares are not in the file, but the frame has them: all its profiles were joined with L brackets at the corners (Dylan, 10 Dec 2026; their profile size is to ask). Our photo estimate before the CAD was a 0.8 m "
              "cube of ~40 mm profile, which was too large. Passive mechanics (plates, bar frames, brackets, posts; 40.6 kg Al) as one table: lnl_x17 "
              "mechanics/ntof_mechanics.json; in Geant4 as MX17_Full_Geant --mechanics. For the LNL stand on its side (lnl_x17 mechanics/STAND_REUSE.md) the "
              "liquid's PMTs clear the posts with the liquid where planned; the frame is used as it is, its long end downstream, on two new trestles."),
    dict(id="ls_holders", name="Liquid-cell and plastic holders: Stephan's Bosch 30 × 30 profile and fittings (New Ingenia order OC26-0450)",
         qty="23.2 m of profile in 42 cut pieces + 150 brackets + 10 sets of 4 fixing brackets (as ordered)", cat="site",
         owner="MX17 collaboration (ask: Stephan (CEA) ordered it, Riccardo Mucciola placed the order through CERN, CHF 1,637.55)",
         where="(ask) unknown; probably taken apart after the July 2026 run (Dylan, 10 Dec 2026). Working assumption (Dylan, 10 Dec 2026): all of it is there and comes to LNL", cond="good", avail="ours",
         contact="Stephan (CEA) / Riccardo (CERN)",
         note="What was ordered (offer OC26-0450, New Ingenia, Delémont, 22 Jun 2026, updated 24 Jun; copy in EOS x17/cad/quotes/): "
              "Bosch Rexroth strut profile 30 × 30 (3 842 990 720), cut and machined to length: 8 × 800 mm, 16 × 600 mm, 16 × 200 mm, "
              "2 × 2000 mm (23.2 m). Brackets 30 × 30 8/8 set (3 842 523 528): 50 + 60 = 110. Brackets R28 × 28 × 38 8-10 set "
              "(3 842 515 547): 40. Fixing brackets M6 P60-30 (3 842 537 862): 10 sets of 4, with screws. Stephan's request also had "
              "60 M6 rectangular nuts (3 842 501 753); the offer has a second line of 60 brackets 3 842 523 528 in their place, so "
              "whether nuts came is (ask; Dylan does not know, 10 Dec 2026). Delivered to CERN for 29 Jun 2026. Stephan and Timoté (CEA) built the holders of the liquid "
              "cans and plastics from it at the CERN workshop on 29–30 Jun 2026, with no drawing (photo 17 Jul: a holder 63 cm wide). "
              "No CAD exists (mail searched 10 Dec 2026). Dylan, 10 Dec 2026: all of it can go to LNL. For LNL: the profile and fittings can be taken apart and recut for the "
              "stand base and the liquid/plastic holders (lnl_x17 correspondence/2026-06-22_aune_bosch_order.md)."),
    # --- Target
    dict(id="cu_hemi", name="Cu hemisphere target holder (beam-line end)", qty="1", cat="target", owner="INFN LNL", where="LNL",
         cond="good", avail="lend", contact="Pierfrancesco", budget="chamber",
         note="Already built (Dylan, 19 Nov 2026): R 11 mm, 300 µm wall. It is the 'Cu hemisphere' of the two-arm Geant4 runs L18 and L19 (lnl_x17 sim2arm). It is not the 'Cu ogive' of the 27 Oct sketch (lnl/FEASIBILITY_SIM.md §19.3); corrected 6 Dec 2026."),
]

AVAIL = dict(ours="ours to take", held="held for MX17 by its owner", lend="lent on request", returned="returned, ask again",
             stays="stays at its facility")


def by_id() -> dict[str, dict]:
    ids = [a["id"] for a in ASSETS]
    assert len(ids) == len(set(ids)), "duplicate inventory id"
    return {a["id"]: a for a in ASSETS}


def main() -> None:
    by_id()
    out = HERE / "out"; out.mkdir(exist_ok=True)
    (out / "inventory.json").write_text(json.dumps(dict(updated=UPDATED, cats=CATS, avail=AVAIL, assets=ASSETS), ensure_ascii=False, indent=1))
    lines = [f"# MX17 hardware inventory (generated from `inventory.py`, {UPDATED})", "",
             "What exists, who owns it, where it is and whether a run may take it. Edit `inventory.py`, then rerun it.", ""]
    for c, cn in CATS.items():
        rows = [a for a in ASSETS if a["cat"] == c]
        if not rows:
            continue
        lines += [f"## {cn}", "", "| id | item | qty | owner | where | condition | availability | contact | note |",
                  "|---|---|---|---|---|---|---|---|---|"]
        lines += [f"| `{a['id']}` | {a['name']} | {a['qty']} | {a['owner']} | {a['where']} | {a['cond']} | {AVAIL[a['avail']]} | "
                  f"{a['contact']} | {a['note']} |" for a in rows]
        lines.append("")
    (HERE / "INVENTORY.md").write_text("\n".join(lines))
    n = {k: sum(a["avail"] == k for a in ASSETS) for k in AVAIL}
    print(f"{len(ASSETS)} assets: " + ", ".join(f"{v} {AVAIL[k]}" for k, v in n.items()))


if __name__ == "__main__":
    main()
