# Handoff

## Thick PVT plate (size, light, PMTs) and run R12z — 2026-12-13 (dylan-MS-7C84)

**Resume:** read the top entry of `~/PycharmProjects/lnl_x17/HANDOFF.md`. The work lives in that repo
(`thick_plastics/PLATE_SIZE.md`); this repo supplies the toy (`lnl/plastic_size.py`) and the costs
(`trigger_scint/costs.py`). `trigger_scint/SCINT_OPTIONS.md` has a 13 Dec pointer.

## Geant4 of the calorimeter cell (run R12) is on condor — updated 2026-12-09 (dylan-MS-7C84)

**Resume:** read the top entry of `~/PycharmProjects/lnl_x17/HANDOFF.md`. The work lives in that repo
(`liquid/CELL_DESIGN.md`, `liquid/sim/`); this repo only supplies the fit code (`lnl/target/shapes/shapes_nd.py`).

**Goal:** the Geant4 follow-up of `trigger_scint/SCINT_OPTIONS.md` §10 item 3, for four arms (Dylan, 9 Dec).

**Done:** MX17_Full_Geant branch `lnl_cell` (`--cal-cell`, `--cal-walls`, `--cal-ribs`, `--cal-split`, `--plastic-gap`),
binary `…/x17_lnl/MX17_Full_Geant/bin/mx17_full_sim_cell_4a72e69`. Run R12 submitted 9 Dec 14:55: 11,910 jobs, clusters
4829812–4829835, output `/eos/experiment/ntof/data/x17/lnl/R12/`. Geometries: LAB cell with a 4 mm window on 5 ribs,
bare PVT plate, LAB cell with a 2 mm window on 14 ribs; each 8 cm, scored as 5 + 3 cm.

**First number (200 k X17 per geometry, not a reach yet):** the median E_sum is 8.7 MeV behind the 4 mm acrylic window
and 11.3 MeV in the bare PVT plate. `SCINT_OPTIONS.md` Table 4 (the scaling estimate) gave the 4 mm window a cost of
12 % in beam days; the Geant4 fit will replace that number.

**State on 9 Dec 22:01:** 3,046 of 11,910 jobs ended, no failure; expected to finish in the morning of 10 Dec.

**Next:** the fit (`lnl_x17/liquid/sim/cell_nd.py`), then a dated Geant4 section in `trigger_scint/SCINT_OPTIONS.md`.

## Scintillator options behind the wall: performance against cost — updated 2026-12-09 (dylan-MS-7C84)

**Resume:** read `trigger_scint/SCINT_OPTIONS.md` §0; the next real step is the Geant4 run of its §10 item 3.

**Goal:** Dylan asked for creative, affordable and still optimal ways to do the scintillation behind the SiPM walls, as
a series of options with performance against cost, using the 70 L of JUNO liquid, and checking three things: stopping
the X17 pairs, separating cosmics by energy as ATOMKI does, and the γ background.

**Done:**
- `trigger_scint/scint_options.py`: 14 options (small plastics, 2 cm plate, LAB cells of 2 / 5 / 8 cm with 3 or 10 mm
  windows, bars, square tubes, LAB + back plate, PVT 5 / 6 / 8 cm, three stacked plates). No new Geant4 run: the T1
  depth profiles are transplanted to the LNL pairs by lepton energy (checked against the LNL Geant4 5 cm plates),
  cosmics are straight lines (checked against L4), γ from `gamma_toy.py`, cost from `costs.py`.
- `trigger_scint/SCINT_OPTIONS.md`: the note. Depth is a threshold (≥ 4–5 cm halves the days; flat above 5 cm), then
  coverage, then the window (10 mm acrylic +40 %, 3–4 mm right). Resolution 4–100 pe/MeV, bars or one cell, back plate,
  veto: each < 10 % in a counting analysis. Thickness removes through-going cosmics by energy. γ at LNL harmless with
  the calorimeter out of the PAIR trigger.
- Recommendation: one LAB cell per arm, 58 × 58 × 8 cm for two arms (~€5k, 54 L), 58 × 58 × 5 cm for four arms from the
  70 L (~€9k), 3–4 mm ribbed window, the 8 borrowed tubes; fallback 5–6 cm PVT plates. Against the budgeted four small
  plastics per arm: 3.8 times fewer days.
- Pointers in `lnl_x17/liquid/LIQUID_PLAN.md` §9d and its HANDOFF. `trigger_scint/README.md` read-first line.

**Not done:** no deck, no site page, no budget-page options (`budget/items.py`), no change to
`lnl_x17/planning/test_items.py` or `reach_cost.py`. These wait for Dylan's decision.

**Next steps:**
1. Geant4 (MX17_Full_Geant, lxplus): LNL two-arm geometry with a 58 × 58 × 8 cm and × 5 cm LAB cell behind a 3 mm
   acrylic window, and a 5 cm PVT plate; X17, 18.15 and 15.1 MeV pairs, ⁸Be γ, L15 cosmics; wall-only PAIR trigger.
   It decides the three things the estimate cannot: cosmic events that are not through-going muons, whether the
   resolution matters in the reach fit (so whether one tube per end is enough), and the absolute days.
2. Prototype cell with a 3–4 mm ribbed window (planned for mid-February as a bar): pe/MeV with one and two tubes per
   end, position response, tightness.
3. Chase the TNE raw-plate quote (Gervino): it decides liquid against PVT for four arms.
4. (ask) Pierfrancesco: where the 70 L are and how they were stored; more LAB from the JUNO groups; spare 3" KM3NeT
   tubes at INFN.

**Gotchas:**
- The "relative days" are a one-window counting estimate (B/S², statistics only), anchored on TWO_ARM_STUDY §2. They are
  not reach-fit days. The pair-mass toy of LIQUID_PLAN §4 values resolution (×0.71 from 10 to 20 pe/MeV); this
  estimate does not.
- The T1 library has the extended ILL cell as its source. The 70 × 70 cm T1 sub-slab stands for "covers the wall's
  shadow" (58 × 58 cm for the LNL point source). The coverage scan is therefore pessimistic for LNL.
- The 15.1 MeV line is sharp in the estimate; the real γ₁ is broad, so the real rejection is weaker for every option.
- The window stress numbers (3 mm → ~6 MPa at 15 cm rib spacing) are textbook plate estimates, not an engineering check.
- Several prices in §7–§8 are web-search snippets of 9 Dec (marked in the text). No quote exists for the cells or LAB.

**Key files & commands:**
- `trigger_scint/SCINT_OPTIONS.md`, `trigger_scint/out/figures/scint_options.png`
- `~/PycharmProjects/nTof_x17/.venv/bin/python trigger_scint/scint_options.py` (~1 min; `--post` = cost table and
  figure only). Inputs on `$WORK_DATA/x17_facility_search/`: `trig_T1/G1_X17/` (from
  `lxplus:/eos/experiment/ntof/data/x17/ill/trig/T1/G1_X17/parts/`), `sel_v3/`, `lnl_sel_v3/`.

## Back calorimeter: PMT count, energy and cosmics, the arm stack — updated 2026-12-09 (dylan-MS-7C84)

**Resume:** recorded in `trigger_scint/TRIGGER_OPTIONS.md` §8.8; Dylan will follow up on the liquids.

**Goal:** three questions from Dylan: how many PMTs on a 70 × 60 × 2 cm plate (and the cost); how to make the best
energy measurement, given the new ATOMKI lifetime paper (arXiv:2612.11335) that separates cosmics by energy; and
whether the SiPM wall + a thin liquid layer could be the trigger/timing layer with thick plastic behind.

**Done:**
- §8.8.1: 2 PMTs (one per end) fix the light propagation (27 % → 11 % rms); 4 PMTs double the light, not the
  uniformity. Four arms with fast 2": ~€24k / ~€40k / ~€87k for 1 / 2 / 4 PMTs (the 4-PMT case needs a 2nd V1730S).
- §8.8.2: cosmic E_sum vs plate thickness from the LNL Geant4 tables: 5 cm (Geant4) cosmics median 26 MeV, ~1.4 % in
  13–17 MeV; scaled 8 cm median 40 MeV, ~0. 2 cm: no separation. ATOMKI's 8 cm EJ-200 blocks give their 32 MeV peak.
- §8.8.3: stack MM → SiPM wall → 6–8 cm calorimeter directly behind; no thin liquid layer (it would stop the median
  lepton). LAB bars need a 3–5 mm front wall (also in `lnl_x17/liquid/LIQUID_PLAN.md` §9b).
- `trigger_scint/README.md` read-first line.

**Next steps:**
1. Dylan's follow-up on the liquids (lnl_x17 HANDOFF).
2. Geant4: `--big-plastic 75 75 8` cosmics + X17 to replace the thickness scaling; the LIQUID_PLAN §9 LAB run with
   the real front wall.
3. If the 70 × 60 plate or 6–8 cm plates become a plan: add them as options on the budget page (`budget/items.py`).

**Gotchas:** the 6 and 8 cm rows scale the muon deposit only (X17 kept at 5 cm); the thin-layer energy losses are
range estimates; toy pe/MeV are ~1.5–2× optimistic.

**Key files & commands:**
- `trigger_scint/plate_readout_7060.py` — light toy + cost, 1/2/4 PMTs (~10 min)
- `LNL_SEL=<sel_v3 dir> python lnl/sim/cosmic_esum_thickness.py` — cosmic vs X17 E_sum; tables via `lnl/sim/fetch_sel.sh`


## n_TOF return: flash-proof MM readout — updated 2026-12-03 (dylan-MS-7C84)

**Resume:** readout spitball recorded (`ntof/READOUT_FLASH.md`); next = is the chamber live µs after the flash?

**Goal:** answer Pierfrancesco's idea of a new Micromegas readout board that survives the n_TOF gamma flash (DREAM
does not), for a possible high-energy return to n_TOF.

**Done:**
- `ntof/READOUT_FLASH.md` §1–6: DREAM sees ~100–140 pC/channel from the flash (160–230× its 600 fC full scale) and
  drains it at 9–90 nA, so it is dead 1.5–15 ms, as measured (0.5–25 ms, t ∝ Q^1.2). A new front end must drain
  ~100 pC in ~1 µs (EAR2: 1–20 MeV neutrons arrive 0.3–1.5 µs after the flash). Verdict: no own ASIC; a board from
  existing chips (VMM3a, SAMPA) or discrete parts (CSA with fast reset + ultrasound AFE ADCs + FPGA) is plausible.
- `ntof/README.md`, and a row in the main README layout table.

**In progress / where it stopped:**
- Dylan started a better analysis of the n_TOF data in another session (2026-12-03), to answer §5.

**Next steps:**
1. From the other session: does the 50 Ω MM electrode signal on the 1 GS/s n_TOF digitisers (runs 224302, 224327)
   show real hits µs after the flash? Record the answer in `READOUT_FLASH.md` §5.
2. Measure the prompt flash charge per strip in the beam spot; it sets the real design target (§3).
3. Then a short note for Pierfrancesco (offered, not written).

**Gotchas / decisions:**
- The 142 nC/pulse/chamber is integrated over the whole beam cycle, not only the prompt flash; the drain-time
  argument assumes most of it is prompt (agreement with the dead time suggests so, not shown).
- Cost/time figures in §4 are rough estimates, not quotes.

**Key files & commands:**
- `ntof/READOUT_FLASH.md` — the record
- `~/PycharmProjects/nTof_x17/ntof_july_analysis/flash_charge/HANDOFF_FLASH_CHARGE_2026-08-09.md` — flash charge
- `~/PycharmProjects/nTof_x17_DAQ/docs/flash_recovery_run57_HV_map_2026-07-20.md` — dead time vs resist HV



## Gas panel (slow_control) — updated 2026-11-27 (dylan-MS-7C84)

**Resume:** panel plan done (`slow_control/GAS_PANEL.md`); next = confirm the NSW gas, ask CEA the window limit.

**Goal:** plan the gas flow and pressure control for the LNL run with a premixed, non-flammable gas.

**Done:** `slow_control/GAS_PANEL.md` §1–7. The n_TOF Bronkhorst MFCs were borrowed from the CERN gas group, so the plan
is an inlet MFC sized for running (Vögtlin GSC / SFC5500 / Alicat, 0–200 mln/min), a same-family meter on the common
exhaust (or a Vögtlin back-pressure controller, quote), and a manual flush bypass. Filters and on/off valves sit on each
detector's inlet and outlet, and the exhaust sensor goes on the outlet before them.

**Split (27 Nov):** the exhaust sensor's hardware design (the "exhaust module") moved to the private repository
`Dyn0402/gas_analyzer`, with its history, and was scrubbed from this repository's history. Keep its design out of
this repository.

**Next steps:**
1. Confirm the NSW mixture and its non-flammable classification (supplier, LNL).
2. Ask CEA the largest overpressure the glued windows may see (relief + flush alarm limit).
3. Update `slowctl` in `budget/items.py` once the exhaust sensors are bench-tested.

## Measured σ_t (0.6 ns per arm) in every study — updated 2026-11-19 (dylan-MS-7C84)

**Resume:** code defaults use the measured σ_t; re-run the four-arm LNL, ILL, trigger_scint, sipm_wall tables when they matter.

**Done:** σ_t of the as-built SiPM walls measured on n_TOF beam-off cosmics: 0.52–0.64 ns per arm (plastics 0.95), nTof_x17
`ntof_cosmics/results/ac_tof/report.html`, `timing.json`. `sipm_wall/measured_timing.py` reads it (fallback: same numbers);
`lnl/sim/lnl_geant.TOF_SIGMA_NS` 0.3 → 0.60 (`LNL_TOF_SIGMA_NS` overrides), ILL `sim_variants` default 0.5 → measured,
`ill/sim/lxplus/conservative.py` has measured rows (the "5 ns" rows were the beam-on pulse fit), `trigger_scint` base and
`sipm_wall` ganged readout → measured. `lnl/FEASIBILITY_SIM.md` §0/§4, `ill/FEASIBILITY_SIM.md`, `sipm_wall/README.md`,
`trigger_scint/README.md` say which tables predate it. The lnl_x17 two-arm pass 3 (0.6 ns) is running (lnl_x17 HANDOFF).

**Next steps:**
1. Re-run the four-arm LNL tables (FEASIBILITY_SIM §4, §19) at 0.6 ns; fit each arm pair separately rather than summed.
2. ILL: run `conservative.py` with the measured rows on lxplus; trigger_scint `bkg_reach.py`; sipm_wall `wall_uplift.py`.

## Central hardware inventory started — updated 2026-11-19 (dylan-MS-7C84)

**Resume:** fill the (ask) owners and locations in `inventory/inventory.py`; new studies refer to it by id.

**Done:**
- `inventory/` (README, `inventory.py` → `out/inventory.json`, `INVENTORY.md`): 21 assets (Micromegas A–D, M1 cards, DREAM +
  cables, SiPM walls, spare bars, small plastics + their PMTs, LS cells, n_TOF ADQ14, the CERN-rented N1081B/428F/N93B,
  HV, DAQ PC, network switch, Cu hemisphere). Each names its `budget/items.py` item (all ids checked).
- Dylan, 19 Nov: the DAQ PC is CEA's (borrow it); the network switch is Dylan's.
- lnl_x17's Hardware tab reads it (`plan.py` `inventory()`).

**Next:** locations of the chambers, walls and LS cells after n_TOF; owners of the plastics, PMTs and LS cells.

## Mechanics for a horizontal beam: brainstorm started — updated 2026-11-18 (dylan-MS-7C84)

**Resume:** read `mechanics/BRAINSTORM.md`; next: get the (ask) facts from the n_TOF builders (§5.3) and decide plus vs X roll with a rolled-zenith cosmic sim.

**Goal (Dylan, 18 Nov):** n_TOF EAR2 beam is vertical; every other site is horizontal, so the setup turns 90° and gravity
acts across faces. New directory to brainstorm the mechanics and the issues.

**Done:**
- `mechanics/` with `README.md`, `BRAINSTORM.md` (§0–6) and `mech_estimates.py` → `out/*.csv`. Main points (ESTIMATES):
  - Roll about the beam is free for acceptance. **X (45°) is favoured** over plus: LS bubble stays in the neck, the
    SiPM-bar and cathode loads are ×0.71, and the four arms are alike. Cosmics at 45° are not simulated.
  - MM drift cathode (50 µm Kapton + 9 µm Cu, 406 mm span): 0.15–3 mm sag for 100–5 N/m foil tension, i.e. 0.5–10 % of
    the gap, with opposite sign top vs bottom. The tension is unknown.
  - SiPM bars held at the ends: 0.9–4.4 mm sag lying flat. A flat LS slab spreads its bubble over the face.
  - ~16 kg per arm known, big plastic 29 kg each. Frame concept: split end rings outside ±27 cm plus rails, able to roll.

**Next steps:**
1. Ask the builders: cathode tension, bulk or floating mesh, gas overpressure and ports, SiPM bar mounting, LS
   sealing and bubble, FEU and enclosure masses, n_TOF stand CAD.
2. Bench test: one MM module flat, face up and face down (cosmics or ⁵⁵Fe); LS vessel flat.
3. MX17_Full_Geant: generalise `--vertical-axis` to a roll angle; rerun the LNL/ILL cosmic cuts at 0° vs 45°.
4. Per facility: beam height, crane, floor load, seismic, gas safety.

**Key files:** `mechanics/BRAINSTORM.md`, `mechanics/mech_estimates.py`, `mechanics/README.md`

## LNL feasibility study: moved to repo lnl_x17 — updated 2026-11-18 (dylan-MS-7C84)

**Resume:** the PAC proposal work continues in `~/PycharmProjects/lnl_x17` (read its HANDOFF.md); this repo keeps the physics.

- Pierfrancesco replied: X17 feasibility study, ~8 days, H2 2027, co-proponents named. Summary in lnl_x17 `correspondence/`.
- lnl_x17 created: slot-1 plan, slot-2 outline, LaTeX proposal draft + Overleaf zip, `planning/plan.py`, and the page
  `facilities/lnl-feasibility.html` (deployed; linked from `lnl.html` and the facilities hub; dashboard `lnl_cn` next/links/LOG).
- Pointers added here: `lnl/README.md` read-first, `lnl/FACILITY.md` (Getting beam time).
- Open for this repo: a two-arm re-reduction of the L10–L13 tables (lnl_x17 task R1) to replace the ×2 scaling.

## LNL PAC test-run request — updated 2026-11-18 (dylan-MS-7C84)

**Resume:** emailed Pierfrancesco 18 Nov about a short LNL test run; next: read his reply, then draft the PAC proposal by 10 Dec.

**Goal:** get a short proof-of-concept run at LNL CN/AN2000 (one Micromegas module + a scintillator layer on a ⁷Li(p,γ)
target) through the Jan 2027 PAC, to strengthen funding proposals and prepare the full experiment.

**Done:**
- Re-read the PAC call (page + `Text_Call_Jan2027.pdf`): deadline **10 Dec 2026, 23:59 CET** on Indico
  (`agenda.infn.it/event/50487/`), PAC **25–29 Jan 2027**, CN and AN2000 in; Tandem only on the AGATA line.
  The call states no allocation period and says nothing about test / R&D requests.
- Dylan sent Pierfrancesco the email (18 Nov): propose a few-day test run; asked whether a test request fits this PAC,
  whether he would be local contact / co-proponent, and what period the beam time covers.
- Recorded in `lnl/FACILITY.md` ("Test-run request"), `lnl/README.md` (read-first block), and the dashboard
  (`survey/dashboard.py`: `lnl_cn` next + LOG line); site rebuilt and deployed (site commit f3dab40).

**Next steps:**
1. Read Pierfrancesco's reply (CERN mailbox, only that thread).
2. If yes: draft the proposal on the LNL template — motivation, setup (one module, scintillator, Li target), beam days
   from count rates (`lnl/FEASIBILITY_SIM.md`, `lnl/lnl_rates.py`), what the test proves for the full run. Name the
   spokesperson. Ask pacbeams@lnl.infn.it about energy (~0.44 / 1.03 MeV), current and free floor space.
3. Update `FACILITY.md` and the dashboard with his answer and the allocation period.

**Gotchas / decisions:**
- Beam-period estimate (~Feb–Mar 2027 onward) is an inference from the last cycle (PAC Oct 2025 → beam Oct 2025–Jul 2026).
- The Indico page sits behind an Anubis bot check: WebFetch can't read it; open it in a browser.
- Missing 10 Dec probably costs a year (previous call was 15 months earlier).

**Key files:**
- `lnl/FACILITY.md` — PAC route, contacts, the test-run request
- `lnl/README.md` — read-first block
- `survey/dashboard.py` — dashboard entry for `lnl_cn`

## Slow-control sensors: options, costs, readout — updated 2026-11-17 (dylan-Yoga)

**Resume:** slow-control plan, tubing and chain test written (`slow_control/SENSOR_OPTIONS.md` §6–8); next: Dylan reads the n_TOF gas-mixer logs, then ask CERN EP-DT about lending the DRD1 GMS.

**Goal (Dylan, 17 Nov):** file the n_TOF environment-sensor handoff in its own directory, then a deep dive on the cost,
feasibility and readout of the sensors: ambient T/p (cheap), gas-line H₂O and O₂, gas analysers, pressure.

**Done**
- `slow_control/` (the other session's `ENVIRONMENT_SENSORS.md` was already there) gets a `README.md`, the synthesis
  `SENSOR_OPTIONS.md` (§0 bottom line, §6 tiers), sourced research `research/A–D` (one link per price), `water_units.py`
  and `estimates.py`.
- Findings:
  - Cheap SHT85/SHT45 chips in stainless cells, zeroed on dry gas, read water to ±3–10 % at the 2,000–15,000 ppm inferred
    at n_TOF, and chamber-to-chamber differences to ~±50 ppm. ±2 °C dew-point transmitters are only ±15–20 % of reading.
  - Zirconia O₂ is unusable with isobutane, and that includes the CERN DRD1 gas monitor's sensor. Use a galvanic cell
    (AII GPR-12-333 DIY ~€1k, or GPR-1500 / Ntron ~€2–2.6k).
  - Measured tube ingress (CERN PU, Belle PE) is ~50–100 ppm/m at 0.5–1 L/h.
  - Estimate: a 60 µm mylar window passes 10²–10⁴ ppm depending on its metallisation, and dropping the Cu cathode at LNL
    removes a barrier.
  - Estimate: a full 95/5 bottle (~43 bar) has an isobutane dew point near +9 °C.
  - RGA, GC and chilled mirror are overkill.
  - Tiers: Tier 1 €1.9k, gas fixes €1.3k, Tier 2 €6.3k; recommended ≈ €9.5k (6–13k).
- Budget: new item `slowctl` (P2; Lean = Tier 1, Self and Upgrade = Tier 1 + 2). Totals: Lean €103.7k, Self €223.7k,
  Upgrade €279.0k. `UPDATED` is now 17 Nov. Deployed `facilities/budget.html` (site commit pushed to master, rsynced).

**Next steps**
1. Email CERN EP-DT (G. Rigoletti / O. Salomon / F. Brunbauer) to borrow the DRD1 GMS.
2. Ask LNL about the rules for sensors in a flammable-gas line.
3. Ask CEA about the FEU temperature and the window WVTR.
4. Recover n_TOF's tubing material, lengths and flow.
5. Bench-test 2 SHT85 cells and a GPR-12-333 on the bottle gas (isobutane cross-sensitivity), and order the SDP810
   early (20-week lead).
6. Get quotes: Keller PAA-33X, the premix fill pressure and minimum storage temperature from SIAD/Sapio.

**Evening follow-up (Dylan's answers, `SENSOR_OPTIONS.md` §7):**
- n_TOF had 5–10 m of plastic in and out and 0.5 m jumpers. At the measured rates that is ≲ 300 ppm and ~20–50 ppm from
  A to D, so the water most likely came in at the chambers. The plastic type is still unknown (PVC or silicone would
  change that).
- The CLAS12 FEU manual lists a MAX16031 with 3 temperature sensors plus the FPGA die temperature, readable with
  `MaxRead`. Nobody tried it at n_TOF; test it on the bench.
- Our Bronkhorst mixer logged flow and MFC temperature from 7 Jul to `daq:~/beam_july/slow_control/gas_flow/`. `daq`
  timed out from here: recover the files.
- The window barrier is a separate follow-up. The gas is not chosen, so the plan stays gas-agnostic (a CO₂ mix needs a
  CO₂-tolerant O₂ cell).

**Second follow-up (17 Nov):**
- FEU `MaxRead` polled between sub-runs is documented as a bonus for electronics drifts; the DS18B20s stay.
- §7.5 chain test: tubing-only predicts C/A ≤ 1.2 and D/A ≤ 1.3, against 3.0 and 2.9 observed, so the water enters in
  the chambers. No equal-source model fits C and D together: C lets in more, or D is under-measured.
- §8 tubing: Synflex 1300 aluminium-barrier at ~€2.7/m, new budget item `gaslines` (€0.4k).
- Budget totals: Lean €103.4k, Self €223.3k, Upgrade €278.7k.
- Dylan will look at the Bronkhorst gas-mixer logs.
- The tubing was yellow/blue CERN pneumatic tube, assumed to be the PU CERN tested.

**Gotchas**
- Several prices are US list converted, or estimates marked (est.).
- The window and bottle numbers are ideal estimates (`estimates.py`), not measurements.
- The site checkout (`~/PycharmProjects/dylan-cern-site`) has another session's uncommitted work and is behind origin
  (budget commits were made from a temporary worktree). Pull it once that work is committed.

**Key files:** `slow_control/SENSOR_OPTIONS.md`, `slow_control/research/`, `budget/items.py` (`slowctl`).

## Beam-time (PAC) calls on the funding page — updated 2026-11-13 (dylan-MS-7C84)

**Resume:** PAC calls are on the funding page; next: LNL PAC decision (deadline 10 Dec 2026), Birmingham access email.

**Goal (Dylan, 13 Nov):** dig into LNL and Birmingham access, and put all PAC calls we can find on the funding page timeline.

**Done**
- `funding/schemes.py`: new `BEAM_FAC` (route, rhythm, contacts, links per facility) and `BEAM` (one row per call, past and
  next, with `conf` and the basis of each estimate). `lnl_pac` scheme now dated 10 Dec 2026 (set). `UPDATED` 13 Nov.
- `funding/funding_template.html`: a "Beam time (PACs)" lane on top of the timeline (square markers; access schemes no longer
  drawn in the person lanes), a "Beam-time calls" table under it, beam calls in the overview's eight-month list, and the
  overview verdict now leads with the LNL deadline. `build_funding.py` also writes `out/beam_calls.csv`.
- Facts (web, checked 13 Nov): LNL call page re-read (10 Dec 2026 23:59 CET, PAC 25–29 Jan 2027, CN+AN2000, Tandem only
  AGATA, limited pulsed CN days, Indico event 50487; run period not stated). GANIL 2 Oct 2026 / PAC 23–24 Nov 2026, next
  ~1 Oct 2027. ILL 15 Sep 2026, next ~mid-Feb 2027 (not yet announced). INTC 2027 meetings 10–11 Feb, 19–20 May, 3–4 Nov
  (deadlines estimated). LANSCE ~Feb 2027, JRC Geel ~28 Feb 2027 (expected from 2026). Birmingham: no PAC, direct request
  (energy@contacts.bham.ac.uk), NNUF Successor access scheme (round 1 closed 31 Aug 2025, "refunded", next call not out).
  MLZ and Demokritos: no dates found.
- `lnl/FACILITY.md` "Getting beam time" and new `birmingham/FACILITY.md` §3a; dashboard `next`/links for lnl_cn, birmingham,
  ganil_nfs, ill_pf1b, ntof_ear2, lansce_wnr + a LOG line; site `lnl.html` access line. Deployed (funding, lnl, both
  dashboard JSONs) by rsync.

**Next steps**
1. Dylan/Pierfrancesco: decide whether the ⁸Be proposal goes to the 10 Dec LNL PAC; ask pacbeams which run period it allocates.
2. Birmingham: email asking about outside-user access and cost, and whether a UK partner (Manchester?) can apply to NNUF.
3. Re-check ILL spring 2027 (January announcement), LANSCE and JRC 2027 calls; turn the "expected" rows into "set".

**Gotchas:** the timeline's "today" is `UPDATED` in `schemes.py`, not the clock: bump it when editing.

**Key files:** `funding/schemes.py` (BEAM), `funding/out/beam_calls.csv`, `lnl/FACILITY.md`, `birmingham/FACILITY.md`.

## Collider X17 study (STAR, sPHENIX, ALICE) — 2026-11-12 (dylan-MS-7C84)

**Goal (Dylan, 12 Nov):** a rough analysis of X17 prospects in sPHENIX and STAR, and maybe the LHC experiments:
how much the e⁺e⁻ pairs scatter in the material, how much signal is recoverable, and how (bent TPC tracks?
sPHENIX silicon alone?). Asked for a new directory for high-energy colliders.

**Done**
- New `colliders/` with `star/`, `sphenix/`, `lhc/` notes (detector tables with sources and (ask) items),
  write-up `colliders/X17_COLLIDERS.md` (§0 bottom line) and a toy tracker in `colliders/toy/`:
  - vectorised helix simulation with Highland scattering and Bethe-Heitler brems;
  - broken-line primary fit (vertex prior plus kinks);
  - pair conversion-hypothesis fit used as a veto;
  - Tsallis/m_T π⁰ and η, P → γX17, Kroll-Wada Dalitz, π⁰-photon conversions;
  - 12 configurations × 13 sources (`campaign.sh`, ~1.5 h locally on 16 cores), analysis in `analyze.py`,
    analytic tables in `analytic.py`.
- Results (§0 of the write-up):
  - the at-rest/nuclear X17 is invisible;
  - meson radiative decays test only a vector X17 (C-parity, gauge invariance);
  - σ_M = 0.3–1.2 MeV (scattering floor 19 MeV·√(x/X₀));
  - thresholds: STAR 59 MeV, sPHENIX TPC 101 MeV, sPHENIX Si 16 MeV, ALICE ITS 18 MeV;
  - sPHENIX pipe conversions fake 16.8 MeV, and only a pair-level conversion fit removes them;
  - reach BR(π⁰ → γX17) ~10⁻⁷ stat but NA48/2-level with a 0.1 % shape systematic;
  - BR(η → γX17) ~2×10⁻⁷ stat / (2–15)×10⁻⁶ syst, vs (2.6–9)×10⁻⁵ for a protophobic vector (`analytic.py` estimate).

**Gotchas**
- `pkill -f <pattern>` kills your own shell if the pattern appears in the command line. Use
  `kill $(pgrep -f "colliders/toy/run[.]py")` in a separate call.
- A per-track vertex χ² does not reject conversions just outside the pipe. The broken-line fit
  absorbs them into two kinks. Keep the pair conversion fit.
- `out/pairs/*.csv` is gitignored (62 MB, regenerable with fixed seeds); the `.json` summaries are committed.

**Next steps**
1. Dylan: is the vector / η → γX17 case worth pursuing, given the SINDRUM exclusion of the protophobic vector?
   Check for any η → γe⁺e⁻ limit at 17 MeV since 2016.
2. If yes: add an η photon tag (m(γee) = m_η) and combinatorial background to the toy; start with ALICE pp and
   sPHENIX silicon.
3. (ask) items: sPHENIX pipe/MVTX X₀ (0.22 % vs 1.8 %), ITS2 radii, whether soft silicon tracks are kept in
   stored data, recorded MB samples.
4. Not on the facilities dashboard: it is not a neutron/proton site for the MX17 hardware. Add it if Dylan wants.

**Key files:** `colliders/X17_COLLIDERS.md`, `colliders/README.md`, `colliders/out/fig_reach.png`,
`colliders/out/fig_scan_acceptance_resolution.png`, `colliders/out/fig_mass_spectra.png`, `colliders/out/reach.csv`.

## LNL target decks and pages brought in line with the review — updated 2026-11-12 (dylan-MS-7C84)

**Resume:** decks published with the cap's days as an estimate; once L13/L14 finish merging on lxplus, fetch, fit, republish.

**State at wrap-up (12 Nov ~00:30):** L13 19/20 tables (job125 sim rerun, cluster 4667817, running; then its reduce/time/merge
by the driver); L14 55/58 (the 4 resubmitted parts finished; merges come from the driver). Both drivers alive under nohup on
lxplus966 (`l13_driver.log`, `l14_driver.log`). Dylan: let them run through, continue tomorrow. Check first that the counts
are 20 (L13: 10 asb incl. γ sel, 8 bigP + 2 sng) and 58 (L14), and that nothing new is missing (compare `parts_*` counts).

**EOS job I/O (decided 12 Nov):** jobs stage data with `~/bin/eosio in/out` (checksummed xrdcp) into scratch, never `/eos`
paths: `~/Software/claude-skills/claude/lxplus/EOS_JOB_IO.md`, global CLAUDE.md, memory `condor-eos-data-via-xrootd`, warning
in the lxplus `condor_submit` shim. Migrate the MX17_Full_Geant `submit_*.py` run scripts and `lnl_pipe.sh` / `l10_sng.sh`
after L13/L14 have merged (not mid-run).

**Goal (Dylan, 11 Nov, after the review below):** "update all slides/html pages with these findings and your new target idea such
that we maintain an up-to-date and accurate set of options. Also try to update with the L13 findings or estimates." The first
session (6e9d8f83, Dylan's account) handed the decks to five agents and hit the rate limit at 13:52; this session (Alexandra's
account) finished their work.

**Done**
- Shared data: `lnl/target/review_data.py` (verdicts, `CAP`, `cap_days()`, `days3()`, Li → LiOH table, `BASELINE`). Every deck
  reads it and `nd_reach_io`; nothing is typed in. `cap_days()` switches to Geant4 L14 by itself once `nd_reach_L14.csv` has rows.
- Thin-Li reach rows: `lnl/out/target/shapes/nd_reach_thinli.csv` (+ `_all_`), via the `_li10/_li12/_li15` configs in `shapes_nd.py`.
- Decks (all with a dated "where this stands (11 Nov)" slide; old designs kept as a record with a verdict):
  `lnl-target-compare` (cap first, live / dropped split, three day columns, Li slide, "how Li targets are made", practical slides),
  `lnl-cu-liner`, `lnl-culiner-pf` (+ PDF; reworked for Pierfrancesco, 7 slides), `lnl-target-options`, `lnl-target-shapes`
  (Mo K occupancy corrected ×2 to 30–45 %), `lnl-lithium-target` (LNL's own film record; its Li₂O spec marked superseded),
  main `lnl-x17-feasibility` (`lnl/deck/target_status.py`; the Geant4 reference labelled "baseline target"; appendix B reworded).
- Target page `lnl/viz/lnl_target_design.html`: new default tab "Review + flat cap (11 Nov)" (`#review`: verdict table, SVG
  section + 3D of the cap, build steps, 1 bar / heat, Li chart, baseline, questions), status banners on every older tab, header
  updated. Its data block is spliced by `lnl/viz/export_review_viz.py` (also writes the site copy, the LNL study page blocks and
  the hub line between marker comments).
- Budget: `chamber` → target end caps (Al caps / Cu ogive fallback), `targets` → rolled Li metal, new `fastvalve`
  (5–10 k€ if LNL has none). Totals: Lean 100.5 k€ (unchanged), Self 210.7 → 214.2 k€, Upgrade 266.0 → 269.5 k€.
- Pointer notes at the top of `lnl/TARGETS.md`, `lnl/target/TARGET_STUDY.md`, `lnl/target/SHAPES_GEANT.md`. Dashboard LOG line.
- **Published** (site `de2bb7b`, deployed, pushed): the seven notes + PDF, `facilities/{lnl-target,lnl,index,budget}.html`,
  `data/facilities-survey.json`.
- lxplus: the L13 driver had died (log silent since 10 Nov 17:22; only 4 tables merged) and L14's merge loop had run from the
  desktop session that hit the limit. Both restarted 14:50 under `setsid nohup` on lxplus966:
  `…/x17_lnl/analysis/l13_driver.log`, `l14_driver.log`.

**In progress / where it stopped**
- **12 Nov 00:20:** L13 19/20 merged tables, L14 55/58. All stuck on single failed parts, which the pipeline never retries
  (`…/condor/lnl/pipe/submitted.txt` records each submission once). L13 `E1_18.15_ogCu200_asb` job125: the ROOT file was
  truncated on its EOS FUSE write (634 MB vs 2.4 GB, no keys, yet "Run Summary" in the log); moved to `…/bad/`, sim rerun as
  cluster 4667817 (same seed). L14: 3 reduce parts and 1 singles part failed with EOS FUSE read errors ("received 0 bytes");
  their records were removed (backup `submitted.txt.bak_20261112`) and resubmitted, clusters 4667818–4667819. The drivers merge
  the rest by themselves. To find such parts next time: compare `parts_lnl`/`parts_time`/`parts_sng` counts with the sim count.
- L13 (11 Nov 15:05): 6 tables in `/eos/experiment/ntof/data/x17/lnl/target/sel_l13/` at 15:05 (ogCu200 M1/E1 15.1, M1 18.15, γ sel + sng;
  ogAl300cu12r8m4 γ sng). As built expected overnight.
- L14 (the cap, 50 clusters, ~290 jobs, priority 5, list `…/analysis/l14_clusters.txt`): no table yet.

**Next steps**
1. `ssh lxplus 'tail -2 /afs/cern.ch/work/d/dneff/git/x17_lnl/analysis/l1[34]_driver.log; ls /eos/experiment/ntof/data/x17/lnl/target/sel_l1[34]/'`
   (restart a dead driver: `cd …/analysis && RUN=L13 setsid nohup bash l13_driver.sh >> l13_driver.log 2>&1 < /dev/null &`).
2. L13: steps 2–6 of the INFN entry below (`fetch_l13.sh`, `shapes_nd.py reach --extra-run L13 … --suffix _L13` + `mcstat`,
   → `nd_reach_L13.csv`). The statement wording is due **12 Nov 23:59 CET**.
3. L14: `bash lnl/target/shapes/lxplus/fetch_l14.sh`, then `shapes_nd.py reach --extra-run L14 --configs cap45al400cu
   cap45al500cu cap45al400cu_ep03 ogAl400cu12 ogAl400cu12_tip --det bigP asb` (+ `mcstat`, + the `_li10/_li12` variants) →
   `nd_reach_L14.csv`. Also the Cu K x-ray occupancy of the caps from the `gam_lib xray_*` samples (the cap's x-rays are only
   estimated so far, from the ogive's Cu 12 / Al 400 row: 3.2 %).
4. Rebuild all seven decks + `export_review_viz.py`, then republish as in this entry (`add-note.py --force` per slug, copy the
   PDF to `notes/`, `scripts/build.py`, `deploy-eos.sh` if the site repo is clean). Replace "Geant4 run L14 is running" in the
   options deck's closing slide (typed text there).
5. Still waiting on Dylan: send Pierfrancesco the revised questions (`TARGET_REVIEW.md` §7, also in `lnl-culiner-pf`).

**Gotchas**
- `lnl-culiner-pf` quotes the light-shell gain as ×1.0–2.1 as built because it counts the cap and the plated ogive as light
  shells; the compare deck and the review quote ×1.0–1.7 (the 4 Nov liner design only). Both are computed, both are labelled.
- The main deck's `pitch-2d` slide overflows on the right by ~130 px; it did before today.
- `export_review_viz.py` overwrites the site's `facilities/lnl-target.html` with the repo page (import map swapped). Edit the
  repo page, never the site copy.
- Screenshot helpers for checking slide overflow: `$CLAUDE_JOB_DIR/tmp/shot.py` of this job (copy of the compare agent's
  `shot.py`); they die with the job.

**Key files:** `lnl/target/review_data.py`, `lnl/deck/target_status.py`, `lnl/viz/export_review_viz.py`,
`lnl/target/deck/build_compare_deck.py`, `lnl/target/shapes/lxplus/{submit,l14_configs,l14_driver,fetch_l14}.sh`, `budget/items.py`.

## LNL target designs: buildability review — updated 2026-11-11 (dylan-MS-7C84)

**Resume:** review written (`lnl/target/TARGET_REVIEW.md`), a proposal Dylan has not yet accepted. Next: his decision on the flat 45° Al end cap and on 10–12 µm Li, then Geant4 run L14 and the question list for Pierfrancesco. **L13 (entry below) is still to be fetched and folded in.**

**Goal (Dylan, 11 Nov):** a critical review of the LNL target designs: is any not feasible for budget, mechanics or technology? He asked Pierfrancesco whether depositing Li / Cu / Ti in vacuum in the beam pipe is feasible (no answer yet). Research how Li targets were built at LNL before, use it as the baseline, look for issues and better ideas.

**Done**
- Three web-research agents (LNL's own targets and coating groups; Li-target practice elsewhere; fabrication methods and prices) → baseline in `TARGET_REVIEW.md` §2, sources §10.
- **No laboratory deposits Li, Cu or Ti in a beam pipe; we do not need it.** LNL's CN group rolls Li to 20 µm in an Ar glovebox and presses it on Cu (arXiv:2605.12005); it reported a "dedicated evaporator" in 2015 with no result since. Novosibirsk evaporates on a separate stand and carries the target under vacuum behind a gate valve. Our 4 Nov slides ask for a coating chamber, not the beam pipe.
- **The Al ogive + Cu patch + masked evaporated Li needs three steps LNL has not shown**; as built it is ×1.0–1.3 against his Cu ogive at the recommended 0.4 mm wall (×1.4–1.7 at 0.3 mm). Plating the whole inside loses nothing.
- **New (`lnl/target/review_li_conversion.py`):** a 20 µm Li film half converted to LiOH lets a 1.10 MeV beam out at 454 keV; 52 % of the γ₀ then comes from the 441 keV resonance (91 % at 1.03 MeV). 10–12 µm stays ≤ 10 % even fully converted, for 51–61 % of the yield.
- **Drop:** Be (no supplier of machined Be vacuum parts since 2023; 20–60 k€, 6–12 months, estimate), Mo stops at 1 µA (x-rays 19–45 % per arm per µA), the diamond (a 0.4 mm Al face carries 1.1 W with 5 K; ray-trace `review_alt.py`: Al 300 for diamond 300 changes σ68 by 0.0°).
- **The thin LiF / Li₂O route is not a fallback at LNL:** the AN2000 group's films lasted hours to two days (Góngora-Servín thesis).
- **Proposed:** a one-piece Al 6061 end cap with a flat face at 45° (0.4–0.5 mm over Ø20: ×3.5–5.4 at 1 bar), a flat Cu stop, LNL's pressed Li. ESTIMATE (ray-trace and closed forms), not in Geant4.
- Pointer notes in `lnl/target/CU_LINER.md` (top), `lnl/target/TARGET_OPTIONS.md` (top and §6); `lnl/README.md` read-first block; `survey/dashboard.py` (`lnl_cn` next + LOG) and `survey/proton/proton_dashboard.py` (PEXTRA + PLOG); both dashboards regenerated and deployed.

**Not done (waiting for Dylan's decision)**
- The decks and the target page still recommend the 4 Nov design and still show the Mo, Be and diamond designs without a warning: `lnl-cu-liner`, `lnl-culiner-pf` (+ PDF), `lnl-target-compare`, `lnl-target-options`, `lnl-target-shapes`, `facilities/lnl-target.html`.
- `budget/items.py` lines `chamber` and `targets` still describe Li₂O films in a CFRP chamber.
- No Geant4 was run.

**Next steps**
1. Dylan: accept, change or reject the proposal (§0, §6); send Pierfrancesco the revised questions (§7), above all how he puts Li on the ogive, whether the 2015 evaporator works, the vacuum at the target, and whether a flat 45° face is acceptable.
2. Geant4 L14 after L13 has cleared the queue, at low job priority: the Al cap variants, config lines in `TARGET_REVIEW.md` §8 (existing binary `mx17_full_sim_culiner_812488b`; check the Ti-ring flag in `$WIN` of `l10_configs.sh` first).
3. Thinner Li (10 / 12 / 15 µm) in `shapes_nd.py`: yields and line mix only.
4. Then update the decks, the target page and the two budget lines.
5. A one-week Li film test on the LNL line (478 keV and γ₀ against time) goes on the list for the first beam-time contact.

**Gotchas**
- The as-built days are still the interim (pre-L13) values; the Cu ogive against Al comparisons sit inside their ±25 %.
- Literature facts tagged [snippet] in the review were seen in search results only, and quotes were not re-read by this session beyond the files in `lnl/refs/`.
- The Cu blistering flux argument (§4.7) rests on my recollection of the Novosibirsk conditions.
- The search saved the Góngora-Servín thesis to `~/Downloads/PhD_Thesis_Gongora.pdf` (32 MB); it is not in the repo.
- `review_alt.py` needs `L9_SEL=$WORK_DATA/x17_facility_search/sel_l9 LNL_SEL=$WORK_DATA/x17_facility_search/sel_v3`.

**Key files:** `lnl/target/TARGET_REVIEW.md`; `lnl/target/review_li_conversion.py`, `review_alt.py`; `lnl/out/target/options/review_{li_conversion,alt_trace}.csv`.

## INFN statement check: LNL as-built reach, pulsed beam, Birmingham month — updated 2026-11-10 (dylan-MS-7C84)

**Resume:** lxplus run L13 is still going; fetch its tables, rerun `shapes_nd.py` with `--extra-run L13`, finalise §19 and the decks, then give Dylan the final statement wording (due 12 Nov 23:59 CET).

**Goal (Dylan, 10 Nov):** check three claims in the INFN fellowship statement (`~/Documents/CV/Applications/INFN_Fellowship_29217_2027-28/Neff_Dylan_Research_Statement_proposed.tex`) before he submits: the CN pulsed beam, "3σ in a few days as built", and anything else worth running down. The statement itself was not edited by this session.

**Done**
- **"A few days as built" was a Monte Carlo artefact.** `lnl/out/target/shapes/geant_reach.csv` `asb` rows had 99.9 % of the Fisher information in bins with < 1 background MC event. New `lnl/target/shapes/shapes_nd.py` runs the §14.3 reference fit (shape floating) on the L10–L12 tables with two MC-safe estimators (floor, transplant). 1 µA, 1.10 MeV, m 16.8, 'MM 15° + TOF': Cu ogive 6 d (liquid repaired) / 11 d (liquid as at n_TOF) / 40–50 d (off); Al ogive + Cu liner 4.5 / 8.5 / 28–33 d; big plastics 1.4 and 0.4 d. With track pointing alone (no sub-ns timing) the liquid-as-at-n_TOF values are ~20 d and ~17 d. Write-up: `lnl/FEASIBILITY_SIM.md` §19 (interim until L13).
- **`lnl/out/target/shapes/nd_reach.csv`**: the same fit for every target configuration, both detectors, both E_p. `lnl/target/shapes/nd_reach_io.py` is the one reader; it prefers `nd_reach_L13.csv` rows when that file exists. The five target decks, the target page and the dashboards read it. `SHAPES_GEANT.md` §11 and `CU_LINER.md` §10 hold the tables.
- **Pulsed beam** (§19.4, `nd_modes.csv`): continuous 1 µA wins by ×1.43 with a working 0.3 ns time of flight or with big plastics; a wash with pointing alone; pulsing wins only without track-based cosmic rejection. Accidentals get worse when pulsed. 'MM 15°' smeared the muons by 15°: 89 % of its cosmic rate was that artefact (new level 'MM 15° point, μ 3°').
- **Beam facts** (`lnl/FACILITY.md`): 1 µA at 0.8–2 MeV on both machines; the CN's 4 µA is its high-energy limit; pulsed 3 MHz ≤ 700 nA with no energy stated. PAC call deadline 10 Dec 2026 for the 25–29 Jan 2027 PAC (web search by an agent, not re-read).
- **Programme** (§19.5): as built 23–49 d (Al + Cu liner) or 39–80 d (Cu ogive); a 20 µm film is not an off-resonance target.
- **Birmingham** (`birmingham/TARGET_GEANT.md` §10, `geant/bham_nd.py`): 29.6 / 6.7 d are statistics-only; with the reference shape uncertainty ~50 d as built, ~19 d big plastics; the room/wall term is 1–3 MC events.
- **Timing** (read-only scoping in `nTof_x17`): the 0.3 ns time of flight has no measurement behind it; the 6.65 ns wall top↔bottom width is not transit (that would be ~1.9 ns). A corrected wall-vs-plastic Δt is measurable in 1–2 days from `/media/dylan/data/x17/ntof_cosmics/cosmic_wall_scale/{tracks_A,wall_hits_A}.parquet` plus the n_TOF partials; the beam-off runs 224678–687 are the old official processing (wall top/bottom artefact), so they may need the v12 reprocessing first.
- **Published** (site master a29faa0, all live): `lnl-x17-feasibility`, `lnl-target-shapes`, `lnl-cu-liner`, `lnl-culiner-pf` (+ PDF), `lnl-target-compare`, `lnl-target-options`, `birmingham-target-geant`, `birmingham-x17-feasibility`, `he3-target-engineering`; pages `facilities/{index,lnl,lnl-target,lnl-setup-3d,neutron-facilities}.html`; both dashboards.
- Literature and claim-by-claim audit of the statement: given to Dylan in chat (below under "Statement wording").

**In progress / where it stopped**
- **lxplus L13** (submitted 15:15, all at raised job priority within dneff's queue; nothing of the n_TOF rerun was touched):
  - as built, priority 10: clusters 4666569–4666573 (ogCu200) and 4666574–4666578 (ogAl300cu12r8m4): M1/E1 at 18.15 and 15.1 at 150 × 100 k, ⁸Be γ at 150 × 2 M; retry 4666620;
  - big plastics, priority 5: clusters 4666607–4666614, the four IPC samples at 50 × 100 k;
  - output `/eos/experiment/ntof/data/x17/lnl/L13/`, merged tables → `/eos/experiment/ntof/data/x17/lnl/target/sel_l13/L13_<sample>_<config>_{asb,bigP}_sel.npz` (+ `_sng.npz` for the γ);
  - driver under `nohup` on lxplus (PID 2999329), log `/afs/cern.ch/work/d/dneff/git/x17_lnl/analysis/l13_driver.log`; cluster list `…/analysis/l13_clusters.txt`.
  - **At 18:22: no table merged yet**; 636 sim jobs idle, 102 running, 306 pipeline jobs idle. Slower than the agent's 21:00–23:00 estimate; expect the as-built tables overnight.
  - A smoke test (L13t) reproduced L11/L12 rows per generated event for both targets within statistics. One job in ~600 failed on an EOS write error and was resubmitted.
- The session's own poll of the tables stopped with the session.

**Next steps**
1. Progress: `ssh lxplus 'tail -3 /afs/cern.ch/work/d/dneff/git/x17_lnl/analysis/l13_driver.log; ls /eos/experiment/ntof/data/x17/lnl/target/sel_l13/; condor_q dneff -hold -totals | tail -1'`. Ten `_asb_sel.npz` tables = as built done.
2. `bash lnl/target/shapes/lxplus/fetch_l13.sh` (→ `/media/ucla/work/x17_facility_search/lnl_sel/`). Check L13 rows per generated event against L11/L12 for each sample before combining.
3. From `lnl/target/shapes/` with ≤ 4 workers: `shapes_nd.py reach --extra-run L13 --configs ogCu200 ogCu200_los ogCu200_tip ogAl300cu12r8m4 ogAl300cu12r8m4_m6 --det asb --suffix _L13`, then the same with `mcstat`. Trust the raw fit only if the ½ / ¼ / ⅛ subsample test is flat; otherwise keep the floored value. The output must end up as `lnl/out/target/shapes/nd_reach_L13.csv` with the columns of `nd_reach.csv` so `nd_reach_io.py` picks it up. Repeat with `--det bigP` when those tables exist. Rerun `modes` and `energies` with `--extra-run L13`.
4. Replace the interim numbers: `lnl/FEASIBILITY_SIM.md` §19.3–19.5, the read-first block of `lnl/README.md`, `SHAPES_GEANT.md` §11, `CU_LINER.md` §10, memory `lnl-study`.
5. Rebuild and republish what reads those two targets: `build_shapes_deck.py`, `build_culiner_deck.py`, `build_culiner_pf_deck.py` (+ PDF → `notes/lnl-culiner-pf.pdf`), `build_compare_deck.py`; splice the new `SKD.g4` / `CLD.rows` into `lnl/viz/lnl_target_design.html` and its site copy (keep the committed 3D data blocks; see Gotchas); `survey/catalogue.py` + `survey/dashboard.py`. Publish with `add-note.py <html> --slug <slug> --force` (no `--deploy`), `python3 scripts/build.py`, then `rsync -t --no-perms --no-owner --no-group` of `notes/<slug>.html`, `facilities/*.html`, `data/facilities-*.json` and `sw.js` to `lxplus:/eos/user/d/dneff/www/…`.
6. Give Dylan the final wording (below) with the L13 numbers.
7. Then, in order of value: the timing measurement on n_TOF cosmics; a "pulsed or continuous" slide and an "as built with the lithium-metal targets" slide in `lnl/deck/` (figure + csv from `nd_modes.csv`, `nd_reach.csv`); Birmingham biased room/wall run and ×50–100 IPC; ask LNL (pulsing at 1 MV, pick-up signal, more than 1 µA at 1.1 MeV) when outreach resumes.

**Statement wording proposed to Dylan (interim numbers)**
- As built: "reaches 3σ at the ATOMKI signal strength in one to three weeks at 1 µA" (was "a few days"). With the Al ogive + Cu liner and a repaired liquid it is about a week.
- Beam: drop "4 µA" and "accidental coincidences". "The measurement would use a continuous 1 µA beam, available on both accelerators at this energy. The CN can also provide a nanosecond-pulsed beam, an independent timing check of the cosmic-ray background that earlier ⁸Be measurements, all made with continuous beams, did not have."
- Programme: "one to two months of beam" (was "about a month").
- Birmingham: "about two months of beam" (was "about a month").
- "a fit … that includes the uncertainty on the shape of the background": true of the new LNL and Birmingham numbers, not of Demokritos.
- MEG II: "found no signal and set R(18.1) < 1.2×10⁻⁵ at 90 % CL; the ATOMKI hypothesis is disfavoured at 1.5σ, not excluded" (EPJC 85, 763 (2025)). Hanoi is a proceeding (Universe 10, 168 (2024)). PADME 2.5σ local / ~1.8σ global holds. A Sept 2026 preprint by MEG II members on cosmics in ATOMKI-type setups (arXiv:2609.18383) was found by an agent's web search only: check before citing.
- Run facts are loose: production data 26 Jul–10 Aug; 41.8 M events of which 5.8 M beam-off cosmics. "Lithium at its tip": the simulated Cu cone has lithium over the whole inside.

**Gotchas / decisions**
- A Fisher fit on thin templates overstates the reach without any warning. Run `shapes_nd.py mcstat` (subsample test) on every new as-built number.
- The floor estimator breaks when the cosmic weight is rescaled; use the transplant column for beam-mode comparisons.
- `shapes_nd.py` with 8 workers ran the desktop out of memory (six OOM kills, only its own workers). Use ≤ 4 workers, one BLAS thread.
- **LNL's direct current in the proton survey is now 1 µA** (`survey/proton/proton_catalogue.py`, `i_dc`), which moves LNL from 35th to 48th of 50 by days with big plastics. One-line revert if Dylan prefers 4 µA until LNL answers; he has been told.
- The survey dashboard's days are statistics-only for every facility: like for like, but optimistic in absolute terms.
- Target page: running `opt_sketch.export_viz()` or `export_culiner_viz.py` in full changes the embedded 3D pairs (input drift). Splice only the day rows.
- Deck layout and the 3D page were not looked at after the rewrites (generators build, live pages contain the new text).
- `lnl-culiner-pf.pdf` was regenerated: "at full current your Cu ogive is not slow" became "at 1 µA the x-rays limit neither design, so the Al one is ×2.4 faster". Dylan should read it before sending it to Pierfrancesco.
- Site repo: another session's uncommitted `pages/x17/analysis.html` and `x17/analysis.html` were left alone; never run the full `deploy-eos.sh` while they are there.
- The lxplus merges need `RequestCpus` kept small (CERN sets cores = memory / 3 GB; a 30 GB request sat idle for 1.7 h). The driver asks 18 GB.

**Key files:** `lnl/FEASIBILITY_SIM.md` §19; `lnl/target/shapes/shapes_nd.py`, `nd_reach_io.py`; `lnl/out/target/shapes/nd_*.csv`; `lnl/target/shapes/lxplus/{submit_l13.sh,l13_configs.sh,l13_driver.sh,fetch_l13.sh}`; `birmingham/TARGET_GEANT.md` §10, `birmingham/geant/bham_nd.py`; `lnl/FACILITY.md`; `survey/dashboard.py`, `survey/proton/proton_catalogue.py`.

## Neutron facilities: focus on Birmingham, follow-ups from the six-study survey — updated 2026-11-09 (dylan-MS-7C84)

**Resume:** survey finished, Birmingham chosen. Next: its room/port questions, then the WNR restatement and the sub-keV Geant4 run.

**Goal:** characterise every realistic neutron option fairly, then concentrate on the top few.

**Decisions (Dylan, 2026-11-09):** focus on **Birmingham**, as no other facility comes close. Shortlist backups: NPI Řež, LVR-15, LANSCE WNR, CSNS Back-n. Only existing beams count; no money for new machines; no outreach yet (ENEA and others on hold until wanted).

**Done:**
- Six studies: `bnct_accel/`, `reactor_fast/` (adds TAPIRO), `saraf/`, `lnl_neutrons/` (adds ANTHEM), `dd_sources/`, `pulsed_white/`, each with FACILITY, FEASIBILITY, beam model, reach CSV, slide note (live, `<slug>-x17-feasibility`).
- `survey/catalogue.py` (`UPDATES`, rows `tapiro`, `anthem_caserta`), `survey/dashboard.py` (block before `LOG`; the first g4 row ranks a facility, so real beams go first). Dashboard live.
- `lnl/NOTE_CN_AN2000_REPLACEMENT.md`: the director's idea of replacing AN2000 + CN with one machine.

| option | reach 50 d, big plastics | days | status |
|---|---|---|---|
| **Birmingham** (full Geant4) | 5.5e-4 | 6.7 | focus; no shielded port yet, needs a 30 bar cell |
| NPI Řež ⁹Be(p,n) | 8.7e-4 | 17 | backup; DREAM-limited; port unconfirmed |
| LVR-15 BNCT beam | 1.05e-3 | 25 | backup; sub-keV background uncertain (×10 → ~3e-3) |
| LANSCE WNR 90L | 8.4e-4 (1.8e-3 with flash cut) | 16 (72) | backup |
| CSNS Back-n ES#2 | 3.0e-3 today; 9.4e-4 new readout | 198; 20 | backup; readout untested |
| ANTHEM 1–3 mA + room factor | 6.6e-4 to 1.3e-3 (est.) | 10–37 | parked: not built |
| SARAF thick Li 4 MeV, 1 mA | 3.5e-4 | 2.6 | parked: no such beam |
| TAPIRO open channel | 4.8e-4 | 5.1 | parked: reactor modification |
| bare-target BNCT, Nagoya class | 5.1e-4 | 5.7 | parked: target inside the BSA |
| D-D 3e11 n/s, 35 cm | 6.5e-4 | 9.5 | closed: would have to be bought |
| GELINA 10 m / LNL CN | 3.0e-3 / 1.1e-2 | 201 / ~2600 | closed |

**In progress:** nothing running, on lxplus or locally.

**Next steps:**
1. Birmingham (existing list in its dashboard entry and `birmingham/TARGET_GEANT.md`): the real wall and room, where a port and dump go, pressure and RPA rules for a ³He cell; Geant4 of the code-sized 30 bar R 4 cell, 200 bar R 2 tube, stepped lined collimator. Outreach when Dylan says so (`email drafted, not sent`).
2. Restate `lansce_wnr/` with the measured 0.87 µs chamber recovery (`pulsed_white/out/pw_flash_scan.csv`); the WNR study and its CSV still show 8.4e-4.
3. Geant4: extend N5 below 1 keV to settle LVR-15 (spec `reactor_fast/FEASIBILITY.md`, moderated case `bnct_accel/FEASIBILITY.md` §7).
4. Only if Back-n stays of interest: bench-test a ~150-sample beam-synchronous DREAM readout; Geant4 the flash with Pb.
5. When outreach resumes: Pierfrancesco on the AN2000/CN replacement (`lnl/NOTE_CN_AN2000_REPLACEMENT.md`), CN current on Li.

**Gotchas / decisions:**
- All new numbers except Birmingham's 5.5e-4 are beam-only re-weightings of N5/G5/G6: expect ~×1.7 worse with a room. Compare like with like: Birmingham is 3.3e-4 in the same engine.
- ANTHEM's 1.7e-4 assumes a bare 30 mA view. The plan has a 36 m² research room, but one target + BSA is described, and clinical current may be 2–5× lower (`lnl_neutrons/FACILITY.md` addendum).
- D-D: N5 has no two-arm events at 1.5–10 MeV, so the correlated term there is unresolved.
- Site repo: another session had uncommitted `x17/analysis.html` work, so deploys were `rsync` of the notes and `data/*.json`, not `deploy-eos.sh`.

**Key files & commands:**
- `*/FEASIBILITY.md` in the six directories; `survey/dashboard.py`; `survey/catalogue.py`.
- `$PY survey/catalogue.py && $PY survey/dashboard.py`, then, from the site repo, `rsync -t data/facilities-*.json lxplus:/eos/user/d/dneff/www/data/`.

## Funding: ERC Consolidator 2027 eligibility (Pierfrancesco's mail of 5 Nov) — updated 2026-11-06 (dylan-Yoga)

**Resume:** done and deployed. Dylan sends PF the 3-sentence reply (not eligible; StG 2028 ~Oct 2027 with LNL as host); ask the Italian post-doc's PhD date.

**Next steps (Dylan, 6 Nov):**
1. Send PF the short reply drafted in chat (a longer draft is in `funding/ERC_COG_2027.md` §7). Dylan has already applied to the INFN fellowship (bando 29217).
2. Ask the Italian post-doc's PhD defence date (CoG 2027 only if 2012–2021; INFN form by 4 Dec 2026).
3. Besides the ERC StG 2028, the three strongest candidates agreed in chat: **STARS@UNIPD StG** (watch for the 2027 edition, Dec–Mar),
   **MSCA PF 2027** (8 Sep 2027, his only MSCA call with an Italian host), **PRIN 2027** (~Apr–Jun 2027, PF as PI, Dylan member).

**Goal:** PF forwarded LNL's CoG 2027 notice (deadline 12 Jan 2027, INFN interest form 4 Dec 2026) and asked to check the time since the PhD.

**Done**
- Read the binding ERC Work Programme 2027 (Table 4, §1.4.2.2, Table 6). **Dylan is not eligible**: CoG needs a PhD defended
  > 5 and ≤ 15 y before 1 Jan 2027 (1 Jan 2012 – 31 Dec 2021); his 10 Nov 2023 is 3.1 y. Extensions only lengthen the 15 y end.
  Not CoG 2028 either; the first CoG is 2029 if FP10 keeps 5–15 y (2031 under the old 7–12 y). His route stays StG 2028 (~Oct 2027).
- StG 2027 drew 7,710 applications for ~373 grants (~4.8 %). WP 2027: one eligible proposal per PI per WP, one under evaluation.
- `funding/ERC_COG_2027.md` (write-up, draft reply), `funding/build_erc_cog.py` → `out/erc-cog-2027.html` + `out/erc_windows.csv`;
  `schemes.py` erc_cog/erc_stg entries, `funding_template.html` (check row, link), `OPTIONS.md` §9, README.
- Site: new page `facilities/erc-cog-2027.html`, linked from the facilities landing page and the funding page; site master 61fc78b, on EOS.

**Gotchas**
- The PNG Dylan mentioned (`~/Downloads/download.png`) does not exist; the mail text pasted in the chat was used.
- FP10's 2028–29 windows and dates are not published (check ~spring 2027).

**Key files:** `funding/ERC_COG_2027.md`, `funding/build_erc_cog.py`, `funding/OPTIONS.md` §9, `funding/schemes.py`.

## LNL: target page tab + short deck for Pierfrancesco (Al ogive + Cu liner) — updated 2026-11-04 (dylan-MS-7C84)

**Resume:** done and deployed. Dylan sends PF the PDF (`lnl/out/target/lnl-culiner-pf.pdf`) or the link; then the next steps of the entry below.

**Done**
- New first (and default) tab **"Al ogive + Cu liner (4 Nov)"** on `lnl/viz/lnl_target_design.html` → site `facilities/lnl-target.html#culiner`:
  3D design viewer (on the beam line with X17 pairs coloured by the Al crossed, tip close-up, layers pulled apart, next to his Cu ogive);
  a 3D **build sequence** (Al shell → Ar etch → Cu from the axis through a Ø11.9 aperture → Li through Ø4.3 → on the line + PIGE), with
  animated line-of-sight particles; SVG tip section and Cu-thickness profile; options A/B/C, Geant4 L11/L12 table, checks, questions.
  The old "Design" tab is now "Diamond window (26 Oct)".
- Data: `lnl/viz/export_culiner_viz.py` (inner surface from `opt_cu_liner.surface`, profiles, apertures for a point source 150 mm
  upstream of the tip with the plate at y = −72, Geant4 rows, 139 L9 pairs at r ≤ 4 with a marched thin-wall Al trace — ESTIMATE).
- `?shot=d:<view>` / `?shot=b:<step>` renders one 3D view full-window; `lnl/viz/render_culiner_shots.sh` → `lnl/out/target/culiner_pf/*.jpg`.
- Deck `lnl/target/deck/build_culiner_pf_deck.py` → note **`lnl-culiner-pf`** (6 slides) + **PDF** (one 1920×1080 page per slide,
  headless Chrome) also served at `notes/lnl-culiner-pf.pdf`. LNL facility page card updated. Site master pushed.

**Gotchas**
- The coating station is schematic (point source; a real magnetron has a few-mm penumbra at the mask edge — said on the slides).
- The per-leg Al colours are a thin-wall trace, not Geant4.
- `pkill -f "http.server 8765"` in a compound command kills its own shell (exit 144); kill by PID.

**Key files:** `lnl/viz/lnl_target_design.html`, `lnl/viz/export_culiner_viz.py`, `lnl/viz/render_culiner_shots.sh`,
`lnl/target/deck/build_culiner_pf_deck.py`, `lnl/out/target/lnl-culiner-pf.{html,pdf}`.

## LNL: his ogive in Al with a Cu liner (Geant4 L12 + PIXE check) — updated 2026-11-04 (dylan-MS-7C84)

**Resume:** study done, written up (`lnl/target/CU_LINER.md`), slide note `lnl-cu-liner` live, dashboard updated. Next: Dylan sends PF the
proposal (last slide of the note); run the floating-shape fit (FEASIBILITY_SIM §14.3) on L11/L12 for the shortlisted designs.

**Goal (Dylan, 4 Nov):** narrow to two target designs; Cu ogive as default, then "a careful study" of the Al ogive with Cu only where
the beam stops, as the compromise to send Pierfrancesco.

**Done**
- `lnl/target/opt_cu_liner.py`: where the beam lands, Cu needed along the beam (12 µm), line-of-sight vs uniform coat profiles, the Li on
  the flank (line-of-sight Li removes the 17.64 MeV excess), the Al halo, heat, bimetal stress, the PIXE depth + x-ray escape model
  calibrated on the L11 x-ray library → `lnl/out/target/options/culiner_*.csv`.
- Geant4 PIXE check (TestEm5, lxplus condor, scripts `lnl/target/lxplus/pixe_check/`) → `pixe_testem5.csv`: Cu K = the BEA estimate;
  **Mo K ×2** (Empirical and ECPSSR agree) → correction note in SHAPES_GEANT §0.
- MX17_Full_Geant branch **`lnl_culiner`** (from `lnl_ogive`, pushed, 812488b): `--ogive-liner-r`, `--li-mask-r`. Binary
  `bin/mx17_full_sim_culiner_812488b`; the lxplus clone `…/x17_lnl/MX17_Full_Geant` is now on `lnl_culiner`.
- **Run L12** (`lnl/target/shapes/lxplus/l12_*.sh`; 5 configurations × 2 detectors + γ-line and x-ray libraries) merged; tables fetched
  to `$WORK_DATA/x17_facility_search/lnl_sel` (with L10/L11; also `sel_v3`, `sel_l9` there for local runs).
- `shapes_geant.py` (L12 tags, `_los` = line-of-sight-Li yields, `_m6` = yields-only, optimistic), `shapes_rates.py` (new designs, L12
  libraries), `shapes_backgrounds.py` designs; `opt_backing.AW` gained Ti.
- Result (big plastics, 1.10 MeV): Al 300 + Cu 12 (r ≤ 8), Li r ≤ 4: σ68 10.5°, 0.33 d/µA, EPC 3 %, 590 legs/s; his Cu ogive 18.5°, 1.13
  (line-of-sight Li) / 0.95 (L11's uniform Li); Al 400 + Cu 0.45 d; a Ti 15 liner 0.34 d with no x-rays. MM x-rays 12 % (Al 0.3) /
  2.5 % (Al 0.4) per arm per µA. Recommend Al 0.35–0.4 mm.
- Write-ups: CU_LINER.md (new), TARGET_OPTIONS §22, SHAPES_GEANT §0 note, lnl/README read-first; deck
  `lnl/target/deck/build_culiner_deck.py` → note `lnl-cu-liner` (deployed); `survey/dashboard.py` EXTRA/LOG; site master acc361e.

**In progress / where it stopped:** the Cu ECPSSR PIXE job (condor 4616844, `/afs/…/work/d/dneff/pixe_check`) is still running (ECPSSR is
slow); it only cross-checks Cu K (Empirical already agrees with BEA). `l12_driver.sh` has exited ("all merged").

**Next steps**
1. Dylan: send PF the proposal and the questions (spot σ and halo; can the thin-film lab ion-etch and coat Cu and Li from the axis; the
   current he expects; Ti instead of Cu?).
2. The floating-shape 3D fit (FEASIBILITY_SIM §14.3 settings) on the L11/L12 samples for the Cu ogive, the Al + Cu liner and the window on
   the Be tube.
3. A Geant4 run with `--li-mask-r 3/5/6` (vertices) to pin the Li-mask optimum; a vertex model that knows the tip shape might recover the
   flank loss.
4. Optional: put the L12 design and the Mo x-ray ×2 correction into `lnl-target-compare` and the target page.

**Gotchas**
- The lxplus PSI email (4 Nov, 13:16) was this session: a multithreaded TestEm5 test on the login node. Everything since ran on condor
  (memory `lxplus-usage` updated). `pgrep -f <pattern>` inside an ssh command matches its own command line.
- `_m6` rows reuse the r ≤ 4 vertices: optimistic, do not quote. Flank vertices sit up to 14 mm upstream of the nominal vertex.
- The rates code's x-ray column (BEA, mean E_out, masked vertices only) under-counts the Cu designs by ~×1.7: quote CU_LINER §6–7.
- Local runs need `L10_SEL=$WORK_DATA/x17_facility_search/lnl_sel LNL_SEL=$WORK_DATA/x17_facility_search/sel_v3
  L9_SEL=$WORK_DATA/x17_facility_search/sel_l9`.

**Key files:** `lnl/target/CU_LINER.md`, `lnl/target/opt_cu_liner.py`, `lnl/target/shapes/lxplus/l12_configs.sh`,
`lnl/target/deck/build_culiner_deck.py`, `lnl/out/target/options/{culiner_*,pixe_testem5}.csv`.

## Budget: INFN Torino scintillator / PMT reference quotes folded in — updated 2026-11-04 (dylan-MS-7C84)

**Resume:** budget current (Lean €100.5k / Self €210.7k / Upgrade €266k); next = TNE raw-plate quote, then the CAEN follow-ups.

**Goal:** file the 4 old quotes Pierfrancesco forwarded (from G. Gervino, INFN Torino, 4 Nov) and update the budgets from them.

**Done:**
- PDFs + summary in `budget/quotes/` (`infn_torino_scint_quotes.md`):
  - TNE (Eljen Italy): EJ-200 milled blocks €0.262/cm³ (2024); EJ-212 SiPM-wall bars €175 each (88 bought, 2025); EJ-550 grease €440 and
    EJ-560 pad sheet €895 (2026).
  - Hamamatsu: R1328U-53 €4,043 (2026).
- `trigger_scint/costs.py`:
  - **RAW_PER_CM3 = 0.064 / 0.064 / 0.50**. Dylan's decision: the central is Pierfrancesco's plan, buying large raw slabs at ~€2k a plate and
    preparing them by hand. The high end is the worst case, CERN's €0.5/cm³. TNE's €0.26 is the mid reference: ~€8.2k a plate, ~€47k for four.
  - CEMENT_PER_PIECE = 150 / 250 / 500; new PMT_FAST2_QUOTE.
  - In-house 5 cm plates: €30k (14–68k) → **€22k (14–94k)**.
- Totals: **Upgrade €274k → €266k (214–399k)**. Lean and Self are unchanged (they borrow the plastics).
- A first pass the same day used TNE as the central value (Upgrade €290.5k); this one replaced it.
- New option `plastics=diy5pmt` (+8 bought 2" PMTs at €4,043, no preset).
- WAITING box: Gervino's raw-plate RFQ to TNE.
- Docs: TRIGGER_OPTIONS §8.2 / §8.7, `budget/README.md` (Update 2026-11-04), both READMEs.
- Budget page + `big-trigger-plastics` deck deployed (site commit 18e4dae, deploy-eos.sh, no JS errors).

**Next steps:**
1. When TNE (via Gervino) quotes raw plates, put the price in RAW_PER_CM3 (conf → quote), rebuild the budget + deck, redeploy.
2. Ask Pierfrancesco/Gervino which fast PMT was meant (see the gotchas), and get Pierfrancesco's ~€2k Scionix figure in writing (size, PVT or PS).
3. CAEN follow-ups from the section below.

**Gotchas:**
- The R1328U-53 is a biplanar phototube (gain ~1), not a scintillator PMT. Its price is a scale only.
- Gervino's "reflective adhesive sheets" are EJ-560 optical pads on the quote. We still have no reflector price.
- The vendor-finished PVT/PS prices (pitch deck) were not changed.
- CERN mail is Thunderbird's snap profile, an mbox:
  `~/snap/thunderbird/common/.thunderbird/53ebmroq.default-release/ImapMail/outlook.office365-1.com/INBOX`. Read it with python `mailbox`.

**Key files & commands:**
- `budget/items.py`, `trigger_scint/costs.py` — the numbers.
- `python budget/build_budget.py`; `python trigger_scint/deck/make_big_plastics_deck.py` (nTof_x17 venv). Deploy as in `budget/README.md` "Update and redeploy".

---
## (superseded, 2026-11-04) Budget: CAEN offer folded into the budget and the DAQ plan — updated 2026-11-03 (dylan-MS-7C84)

**Resume:** decide the questions below (Dylan), then ask CAEN for a discount / delivery times / the unquoted items.

**Done:** every CAEN price in `budget/items.py` is now the list price of offer 26OFC.01101 (conf `quote`, no range).
**Lean €101k / Self €211k (after the ganged change) / Upgrade €274k** (were 82 / 190 / 243). `daq_trigger/daq_plan.py` and `sipm_readout.py` import the prices
from `items.py`. Docs: `budget/README.md` (Update 2026-11-03, with the was/now table), `daq_trigger/PLAN.md` §0/§9/§12,
`SIPM_READOUT.md` §0/§7/§8, READMEs, `caen_thread.md`. Pages rebuilt and deployed (budget.html, mx17-daq-trigger.html; site commit
on `master`, pushed; no JS errors). Not run through `deploy-eos.sh` because the site repo had another session's uncommitted work.

**Findings:** architecture D is now only €2k cheaper than B (€104k vs €106k); FERS per bar end costs €10k more than the ganged path
(was −€1k) because the DT5215 is €8,990 (guess €3k) and A5202 €91/ch; the digitizer-formed trigger C saves ~€42k (was ~€25k).

**Second pass, same day (Dylan's answers):** Self now reads the walls **ganged** with a bought V1742 (per-bar-end FERS is an option and the
Upgrade default): **Self €226k → €211k**, Lean €100.5k, Upgrade €274k. N93B = **borrow** (no used price exists), new €2,720 is the backup.
Fibre-to-PC assumption flagged (n_TOF has only Ethernet/HV/BNC through the wall): option `v1730pc` (local mini-PC) added; ask CAEN fibre length.
No follow-up email to Giordano wanted for now.

**Choices made (change if wrong):** VME = VME8004B crate + A4818 USB link (€4,760; A5818 PCIe instead +€2,850); NIM bin = NIM8303/30
(€5,110; range 4,390 GANIL – 6,220 7U); DT5495 option kept at 4.5–8k (mezzanines not quoted); Self/Lean still use a *used* N93B
(superseded: now borrowed, see above); no discount assumed.

**Next (when Dylan wants):** ask CAEN: fibre length/price, discount on the €109k list, delivery times, DT1081B / VX2730 / DT5730SB / mezzanine prices, N979 ×2 gain.
The offer is valid to ~2 Dec 2026 and is addressed to INFN Legnaro.

---

## (superseded, 2026-11-02) Budget: CAEN offer received and filed (dylan-MS-7C84)

**Resume:** analyse CAEN offer 26OFC.01101 (€108,960 ex VAT, in `budget/quotes/`) and fold its prices into `budget/items.py`.

**Goal:** a budget good enough for grant proposals; CAEN prices are the first real quotes. Nothing is waiting on CAEN now.

**2026-11-02, offer filed:** `budget/quotes/caen_offer_26OFC01101_2026-11-02.pdf`, with the 19 lines in
`budget/quotes/caen_offer_26OFC01101_2026-11-02.md`. The `WAITING` list in `items.py` is empty, so the budget page's
"Waiting to hear back" box is gone once rebuilt. The page and the deployed copy are **not rebuilt yet**.
The offer lacks the A3818 bridge (it has A5818 PCIe + A4818 USB) and the DT5730SB; it includes V1742, DT5495, N93B and N979.
Valid 30 days from 2 Nov (until about 2 Dec).

**Goal:** a budget good enough for grant proposals (purchasing probably via INFN): real prices for every line, CAEN first.

**2026-11-02: the CAEN thread** (`budget/quotes/caen_thread.md`)
- Ferdinando Giordano (Head of Innovation & Sales, CERN–CAEN relations, f.giordano@caen.it) asked whether the list is for a
  proposal budget, whether we run both NIM and VME, and offered a coffee at CERN or a Zoom with the LNL colleagues.
- Dylan answered the same day: ballpark estimates for costed options; NIM bins in hand, a VME crate probably borrowable
  (price wanted anyway); rough list prices are enough, priority on FERS ×4 + DT5215, V1730S, N1081B ×5–6, 2 × DT1471ET,
  2 × N1470; open to the coffee / Zoom.
- `WAITING` entry and budget README updated; budget page rebuilt and deployed (site commit ce37cbc). Totals unchanged.
- Notes made while preparing the reply: the only VME item we need is the PMT digitizer, and it has same-chip non-VME
  versions (2 × DT5730SB desktop, or 2 × N6730 NIM, 4 bin slots). DT1471ET = Micromegas HV (µA, per-channel polarity),
  N1470 = PMT HV (mA).

**Done**
- `budget/items.py`: Lean = path 1b (ganged walls, borrowed wall digitizer), Self = architecture D (micro-coax board + 4 × A5202, FERS
  wall OR, no M1/FIFOs, 1 × N979), Upgrade = 4 × A5204; 54 V bias, no preamp respin. **Lean €82k / Self €190k / Upgrade €243k.**
- Public prices with sources: `budget/quotes/catalog_2026-10-30.md` (3 web searches + Dylan's CERN-store gas scrape
  `~/PycharmProjects/Misc/cern_catalogue_scraper/cern_gases.csv`: Ar/iC₄H₁₀ 95/5, 50 L = 2.15 m³, CHF 262.50).
- CAEN RFQ `budget/quotes/caen_rfq_2026-10-30.txt` → info@caen.it from dylan.neff@cern.ch: sent per Dylan, **waiting**.
- Budget page: new "Waiting to hear back" box from `WAITING` in `items.py` (template + build_budget.py). daq-trigger page: CAEN
  pending in the modules intro and to-do, Self ≈ €76k for the trigger + scint DAQ scope. PLAN.md §0/§9/§12, SIPM_READOUT §6/§8,
  READMEs (root, budget, daq_trigger) updated. Both pages deployed (deploy-eos.sh), no JS errors (Playwright with /usr/bin/google-chrome).

**Next steps**
0. If Giordano proposes the coffee / Zoom, bring the priority list and the technical questions (PLAN §12 CAEN 2–5).
   Optional: add 2 × N6730 (NIM) as a PMT digitizer option in `items.py`.
1. CAEN reply → prices in items.py (conf `quote`), remove the CAEN `WAITING` entry, rebuild budget + `daq_trigger/page/build_page.py`
   (after `daq_plan.py`), redeploy both. Then ask the technical questions (PLAN §12 CAEN 2–5, SIPM_READOUT §8).
2. Gas: SIAD/Sapio quote for Ar/iC₄H₁₀ 95/5 in Italy (avoids ADR shipping from CERN); n_TOF flow rate sets the bottle count.
3. Plates: an 80 × 80 × 2 cm EJ-200 was ≈ 6k CHF; check Pierfrancesco's ~€2k per 5 cm plate (Scionix quote in writing).
4. CERN: M1 cards (€40k on ~€2k each, a guess): price asked on 2026-12-16, see the lnl_x17 HANDOFF. On hold (Dylan): the FEU cable part number (€25.6k placeholder).

**Gotchas**
- `daq_trigger/*.py` import budget constants (NIM_CRATE etc.); run them with `~/PycharmProjects/nTof_x17/.venv/bin/python` (system
  python has no pandas). Playwright: `~/PycharmProjects/Misc/venv/bin/python`, `executable_path="/usr/bin/google-chrome"`.
- Subagents must not `ssh lxplus` without the shared connection open: it sends Dylan a 2FA prompt (happened this session).
- CAEN prices are not public; INFN framework orders (servizi-dac.dsi.infn.it) were unreachable from desktop and lxplus.
- Several catalogue prices are search snippets (eBay, the INFN DT5742B offer): marked in the catalog file.
- The site repo's branch is `master`.

**Key files:** `budget/items.py` (data, `WAITING`), `budget/build_budget.py`, `budget/budget_template.html`, `budget/quotes/`,
`daq_trigger/page/template.html`; redeploy per `budget/README.md` "Update and redeploy".

## SiPM walls read channel by channel: DAQ plan + physics uplift — updated 2026-10-30 (dylan-Yoga)

**Resume:** plan, physics, staging and page done. Next: INFN/CAEN/LNL asks (SIPM_READOUT §1, §8); "TOF only" level in lnl_geant.py.

**Goal (Dylan, 30 Oct):** read each SiPM-wall bar individually (top and bottom, maybe each of the 2 SiPMs per end) instead of the
n_TOF 4-bar groups: a DAQ/trigger plan, and a new directory to measure the physics uplift.

**Done**
- `daq_trigger/SIPM_READOUT.md` + `sipm_readout.py` (→ `out/sipm_channels.csv`, `out/sipm_costs.csv`): 160 ch (bar ends) or 320
  (SiPMs) on CAEN FERS **A5204** (Radioroc 2 + picoTDC) mounted on each wall, fed by passive SiPM carriers (FERS biases them).
  The A5204's paired-channel AND (top·bottom per bar) is the wall OR → M3; M1 and the 4 sum FIFOs go. Triggered readout on the
  global TRIG (~10 µs, hidden by the DREAM busy lock). Cost: ganged €26 k, **F160 €37 k (+€10 k)**, F320 €64 k, preamp respin +
  digitizers €101–134 k (all FERS prices guesses). Bench tests S1–S5, questions for the wall builders / CAEN / PETsys.
  Linked from PLAN.md §5.4 and the daq_trigger README.
- New `sipm_wall/`: lxplus reduction `sim/lxplus/wall_reduce.py` (+ `wall_merge.py`, `wall_pipe.sh`; 220 condor jobs) extracts
  every SiPM-wall bar hit of the `lnl_merge` two-arm events from the raw L1 X17 16.7 and L4 cosmics HitTrees (as built and big
  plastics). Tables `/eos/experiment/ntof/data/x17/lnl/sel_wall/`. `wall_uplift.py` emulates ganged / per bar end / per SiPM.
  The reference rows reproduce lnl FEASIBILITY_SIM §4.
- **Findings:** the wall is a weak second space point (MM→wall line σ68 21–27° per bar, set by scattering in the MM stack), so
  pointing and collinearity barely touch cosmics. The uplift would be timing: per-bar σ_t 0.25 ns lets TOF alone replace MM 15°
  + TOF (as built ×0.65 days). But the **plastic PMT time gives the same** (n_TOF plastics 0.14–0.29 ns), so there is no LNL reach
  change with the walls ganged. Per SiPM adds nothing over per bar end. The MM road shrinks 25 % → 9 % of the chamber (stray
  neutron-recoil clusters at Birmingham 14 % → 5 %). By-product for `lnl/`: TOF alone beats MM 15° + TOF, ×0.65 as built and
  ×0.78 with big plastics.

- **Later the same day: the wall documentation** (`~/PycharmProjects/MX17_Documentation/sipm_wall/`, Dylan) rewrote SIPM_READOUT
  §0–§2:
  - each bar end is 2 channels (4 pixels each) of a 16-pixel linear SiPM array that spans 2 bars; 20 arrays and 80 channels per
    wall, each channel on its own blue micro-coax;
  - **Dylan's clarification:** at n_TOF, external boards took the micro-coax and summed it into the ganged LEMO outputs (M1 then
    used 428F pair sums). A future DAQ starts from (a) the micro-coax with a custom board (per channel) or (b) the ganged LEMOs;
  - the dark bars were a channel limit; bias 53–54 V at ~8 µA per array (the budget's 63 V / 10 A is wrong);
  - INFN (Cisbani et al.) used FERS (Citiroc) with the AND2_OR32 trigger on the bench (Sep 2025 test bar, May 2026 plane rebuild),
    not as the run's readout.

  New costs (with the custom micro-coax board): F160c (4 × A5202) €25 k, F160 (A5204) €33 k, vs ganged €26 k. Recommendation:
  go to 160 ch. The physics verdict is unchanged; 320 is worse than thought (the two channels split one end's light). Bars are
  25 mm (Dylan); the 17.5 mm Sep 2025 test bar was presumably an earlier design (ask); the ISD's 12 mm is ignored.

- **Staging (Dylan: LNL first with the ganged readout, something that scales later)** → SIPM_READOUT §7, `out/sipm_staged.csv`:
  - no single readout does both: the ganged LEMOs want a digitizer, the raw micro-coax wants FERS;
  - the VX2745 (64 ch) has only 20 MHz bandwidth, so it is out; the VX2730 (32 ch, 500 MS/s) is the modern analog board;
  - plan LNL as path 1b: borrow the ganged-wall digitizer, buy the PMT digitizer (~€32 k, nothing stranded);
  - develop path 3 in parallel (micro-coax board + FERS, ~€44 k incl. PMTs, 160 ch on day one, +€18 k to 320); switch when S2
    passes;
  - the fallback is re-cabling the micro-coax back onto the n_TOF summing boards.

- **Page `mx17-daq-trigger` updated and deployed** (site commits 90505f7, b3b58b4):
  - SiPM-wall facts and a staging card; architecture D goes through the micro-coax board (€73 k);
  - new section "Seen along the beam" (`#layout`): a to-scale view of the four arms with cables to the rack and animated
    pair / single / cosmic events, plus a one-arm close-up of the wall and its SINGLE chain, ganged (B) vs FERS (D);
  - checked with Playwright: no JS errors.
  - Schematic in it: PMT positions, rack and cable routes. Not checked: the n_TOF summing boards' wiring of groups vs
    arrays (a group spans 3 boards).

**Next steps**
0. LNL: ask the electronics pool for a V1742/V1730 to borrow for the ganged walls (path 1b).
1. Ask INFN (Cisbani, D'Incecco, Mastinu): did the bar design change from 17.5 to 25 mm; were planes 2–4 rebuilt like plane 1;
   SiPM model; their bench FERS (model, whose, loan); Sr-90 / thesis results; (the summing boards' schematic came 15 Dec 2026: MX17_Documentation/sipm_wall/summing_board/README.md) the
   micro-coax connector, for the custom board (SIPM_READOUT §1).
2. CAEN: A5202/A5204 prices, AND2 on arbitrary pairs, T-OUT latency/jitter, DT5215 clock in → bench S1–S3 on INFN's FERS.
3. `lnl/sim/lnl_geant.py`: add a "TOF only" level on the plastic time, redo `reach_geant.csv` (expect ×0.65 / ×0.78).
4. Birmingham: turn the MM road into days with the bham neutron-recoil MM clusters.
5. After INFN answers: update `budget/items.py` (`lvsipm` 54 V / mA, `sipmcomp` no respin, `lemo` → FERS adapters, `sipmdaq` borrow
   INFN FERS; SIPM_READOUT §6) and rebuild the budget page.

**Gotchas**
- Per-bar σ_t/σ_v and the big plates' σ_t are estimates; the as-built result sits on the steep 0.3–0.5 ns step of the TOF scan.
- `sel_wall/*_wall.npz` rows line up 1:1 with `sel_v3/*_sel.npz` (checked); `*_tplast.npz` carries their plastic/wall times.
- The bar index uses the pinwheel offset in local u (SiPM wall centred on the structure, local frame on the MM).
- `wall_uplift.py` takes ~10 min (1M big-plastic cosmic events).

**Key files:** `daq_trigger/page/template.html` (page; rebuild `page/build_page.py`, then `add-note.py daq_trigger/out/mx17-daq-trigger.html
--slug mx17-daq-trigger --force --deploy`), `daq_trigger/SIPM_READOUT.md`, `daq_trigger/sipm_readout.py`, `sipm_wall/README.md`, `sipm_wall/wall_uplift.py`,
`sipm_wall/out/cosmic_rejection.csv`, `sipm_wall/out/figures/cosmics_vs_resolution.png`.

## ³He target engineering plan (Birmingham case) — updated 2026-10-29 (dylan-Yoga)

**Resume:** plan + slides done (`he3_target/FEASIBILITY_PLAN.md` §0; note `he3-target-engineering`). Next: send the §9.1 asks (Birmingham pressure and
RPA rules; n_TOF capsule maker and fill pressure; ISIS/ILL ³He loan); Geant4 §8 items 1–3.

**Goal (Dylan, 29 Oct):** the ³He target looks like the real blocker for Birmingham. Take it seriously: what is
possible for the studied target options (vessel, getting gas in and out, approval), so we know what to simulate.

**Done**
- `he3_target/he3_target.py`: walls re-sized to code-like rules, real-gas ³He, PED/PER class, stored energy, leak budget,
  permeation, tritium (ENDF σ_np over the Birmingham spectrum), days interpolated from the Geant4 rows
  (σ68² = 10.9² + (1.41 θ₀)²; days = 32.6 · σ68 / L_beam, ±15 %). Outputs `he3_target/out/`.
- `FEASIBILITY_PLAN.md`:
  - build C under-sized; the code-sized version costs ~8 %;
  - baseline 30 bar R 4 Al-lined CFRP (62 L, ~7.2 d est, Cat I); fallback 10 bar (21 d est); 200 bar R 2 tube to simulate;
  - gas panel with a cryopump fill/recovery loop, a dump tank and a ⁴He bag sniffed for mass 3;
  - ³He loan first; 1C232 export licence;
  - tritium ~0.6 MBq + ~1 MBq per 10⁴ thermal n/cm²/s;
  - safety table, phases, budget lines (ESTIMATE), risks.
- READMEs (root, birmingham, he3_target), TARGET_GEANT §8 risk 5 pointer; dashboard EXTRA + LOG rebuilt and deployed
  (site commit 002df2f).
- Slide note <https://dylan-neff.web.cern.ch/notes/he3-target-engineering.html> (`he3_target/deck/build_deck.py`, 12 slides,
  reads `out/designs.csv`); dashboard link points at it (site commits 70a9830, aa99548). CLAUDE.md live-deck list updated.

**Next steps**
1. Send the §9.1 asks: Birmingham, n_TOF, ISIS / ILL ³He group / PSI, a COPV shop, ³He suppliers.
2. Geant4 (§8):
   - code-sized 30 bar cell at R 4 and R 4.5 with domes, bosses, valve and fill line (needs a `--target cell` extension
     on MX17_Full_Geant);
   - the 200 bar R 2 tube with a Ø4 cm beam;
   - ³He(n,p) count from R2/R3 (a re-reduction);
   - the capsule density.
3. Put the ³He, vessel and gas-panel lines on a budget page once quotes come back.

**Gotchas**
- **Capsule density:** MX17_Full_Geant `He3Gas_500bar` = 62.7 mg/cm³ is the ideal-gas value. The real gas at 500 bar and
  20 °C is ~50 mg/cm³ (Z ≈ 1.24). Not changed anywhere yet: ask n_TOF for the real fill pressure first, and tell the
  nTof_x17 side.
- Days for unsimulated designs ignore how the beam term scales with the beam area; the room loads need Geant4.
- PED category boundaries above 200 bar·L and the ADR transport point come from secondary sources; confirm them.
- `survey/dashboard.py` also rewrote `facilities-proton.json` (its date only).

**Key files:** `he3_target/FEASIBILITY_PLAN.md`, `he3_target/he3_target.py`, `he3_target/out/designs.csv`,
`he3_target/deck/build_deck.py` (rebuild + `add-note.py … --slug he3-target-engineering --force --deploy` after any number change).

## DAQ and trigger plan for a run away from n_TOF — updated 2026-10-29 (dylan-MS-7C84)

**Resume:** plan + interactive page done. Next: solder the LEMO on the DREAM TCM busy (Dylan); send CEA/CAEN/LNL asks (§12).

**Goal (Dylan, 29 Oct):** a realistic trigger + DAQ plan with options and contingencies. Assumptions: DREAM
borrowed from CEA; scintillator channels read out; scintillator coincidences trigger DREAM (there is no trigger
out from DREAM, and the MMs are too noisy). Also: a remote power switch, and whether the n_TOF split is the only way.

**Done**
- New `daq_trigger/`: `PLAN.md` (§0 bottom line, §1 n_TOF lessons, §4 the DREAM interface, §5 split vs
  digitizer-formed trigger, §7 remote power, §9 cost, §10 bench tests, §11 contingencies, §12 questions),
  `daq_plan.py` → `out/*.csv` + figure, README.
- Findings:
  - **The N1081B SCALER is a frequency divider** (manual p. 34; API `scale` 1…10⁸), so it is the prescaler. The
    budget had said no N1081B function divides.
  - **DREAM has no busy out**, so a 330–350 µs dual-timer busy lock keeps DREAM and the digitizer on the same
    event list. Costs ≤ 1 % live at LNL, 2 % at Birmingham.
  - **Active split:** N979 (two outputs per channel, ask for ×2 gain).
  - **Digitizers for the as-built detector:** a V1742 for the 32 ganged wall channels, a V1730S for the PMTs and
    the trigger word.
  - **Digitizer-formed trigger (C):** V1730 LVDS couples → DT5495, €58 k vs €86 k, gated on bench test T5.
  - **Remote power:** NETIO 8KS + Gude 8226-1, or DT1081B desktops for per-board cycling. ~2.1 kW total.
- Budget: prescale → N1081B section; the dual timer is priority 1 (busy lock); new `pdu` item. Totals Lean €104k,
  Self €203.5k, Upgrade €271k. Page rebuilt and deployed (site commit b08203b).

- **Later the same day (Dylan):**
  - **The DREAM TCM has a busy output; a LEMO must be soldered on before the next run (TODO, Dylan).** PLAN §4.2 now
    vetoes on the TCM busy plus an N1081B hold gate (no live-time penalty); the N93B is the fallback (budget `gate`,
    priority 3).
  - From the V1730 manual (UM2792): per-pair trigger logic (0x1n84), LVDS TRIGGER mode (0x811C/0x81A0), board majority
    in 8 ns steps (0x810C), and the 16-bit LVDS pattern latched into each event header (the trigger word). New option
    C′: one V1730S per arm, no FPGA (€66 k).
  - **Interactive page** `mx17-daq-trigger` deployed (site 668633a), linked from the facilities landing page. Source
    `daq_trigger/page/`.
  - No CAEN price is public (quote only; refurbished −30 %, open box −15 %): every module price is a labelled estimate.

**Next steps**
0. **Solder the LEMO onto the TCM busy output**, then bench test T2 (level, polarity, delays, 1:1 lock).
1. Questions to CEA (TCM latency, clock/reset input, pattern latch, busy), CAEN (quotes incl. DT1081B and N979 ×2,
   SSH reboot, even-P scaler, x730 LVDS couple triggers, FERS T-OUT), LNL (pool, mains circuits).
2. Bench tests T1–T8 (`PLAN.md` §10). T1 is possible on any spare N1081B (not one in a live trigger).
3. After T5 and the quotes: fold the N979 / V1742 / C choice into `budget/items.py`.

**Gotchas**
- Prices for the N979, N93B, V1730S, VME and DT1081B are guesses. The PDU prices are from catalogues.
- The x730 LVDS couple-trigger export and the FERS adjacent-channel AND come from product pages and memory of the
  manuals. Verify them before relying on C or D.

**Key files:** `daq_trigger/PLAN.md`, `daq_trigger/daq_plan.py`, `daq_trigger/page/` (interactive page → `add-note.py daq_trigger/out/mx17-daq-trigger.html --slug mx17-daq-trigger --force --deploy`), `budget/items.py` (`prescale`, `gate`, `pdu`).

## LNL: Geant4 run L11 done — the ogive, the light shells, the window's tube — updated 2026-10-27 (dylan-Yoga)

**Resume:** L11 analysed and published (SHAPES_GEANT.md §10, deck `lnl-target-compare`, target page, dashboard). Next: send PF §10 +
§19.5/§19.6 questions (Li on the flank, spot, Be/Al shell, Be tube); optional Geant4 PIXE run.

**Goal (Dylan, 27 Oct):** run Pierfrancesco's conical designs through Geant4 and fill the design gaps (the 45° window without its
Ø20 Al end piece had no background run; the Al/Be cup with a Mo liner was never simulated).

**Done**
- MX17_Full_Geant branch **`lnl_ogive`** (from `lnl_shapes`, pushed, commit b6b73e8): `--shape ogive`, `--ogive Mat:t_um[+Liner:um]`
  (the exact CAD meridian as G4Polycone layers, `include/OgiveProfile.hh`, shared by the geometry and the vertex sampler), liners
  inside the dome (`--dome Be:11:200+Mo:8`), `--win-plate Mat:t:r_out` and a radius on `--win-endpiece` (the wide adapter).
  Binary `bin/mx17_full_sim_ogive_b6b73e8` in `…/x17_lnl/MX17_Full_Geant` (clone now on `lnl_ogive`). Overlap checks clean.
- **Run L11** (`lnl/target/shapes/lxplus/l11_*.sh`): 10 full configurations × 2 detectors (ogive Cu 200, Be 200/300 + Mo, Al 200/300 + Mo;
  Be + Mo hemisphere; window on a Be 0.5 mm end piece; window on a wide adapter; flat L9 design in a buildable 1 mm × 300 mm chamber),
  γ-line and K x-ray libraries, X17-only mount diagnostics (Al 0.25, CFRP 0.5, 16 mm on the grey flange, bare ogive base). 1.6 TB in
  `/eos/…/lnl/L11/`, tables `…/lnl/target/sel_l11/` (local copies in `lnl/target/shapes/sel/`, gitignored).
- Analysis: `shapes_geant.py` (L11 tags, X17-only diagnostics, the ogive's flank-mixed yields via `opt_sketch.ogive_yield_mix`, and
  "Li on the tip only" variants with flat yields), `shapes_rates.py` / `shapes_backgrounds.py` (new designs, L11 libraries).
- **Findings** (big plastics, 1.10 MeV, days per µA to 3σ at ATOMKI): **Be ogive 300 µm + Mo 0.15 (σ68 7°)**, Al 300 + Mo 0.26, Cu 0.94
  (hemisphere 2.4); Be + Mo hemisphere 0.29; **window on a Be tube 0.22** (Al 0.27), wide adapter 0.37; flat design in a buildable
  chamber 0.28 (was 0.22). A tilted window's tube subtends the same solid angle whatever its shape, so only a lighter wall helps.
  The ogive's flank Li gives ×2.2 γ₀ per proton with 28 % at 17.64 MeV (69 % at 1.03 MeV); tip-only Li: Be ogive 0.20 d.
  The Mo liner's K x-rays cross 200 µm Be: 15 % MM occupancy per arm per µA (window on the Be tube: 22 %).
- Write-ups: SHAPES_GEANT.md §0 update + **§10**; TARGET_OPTIONS §19.6 and the §21 flat row (teammate's practical study, 21.3.1);
  lnl/README read-first; deck `lnl-target-compare` rebuilt (10 designs, two-row overview, the practical slides hooked in) and
  published; target page tab "His sketch" has a Geant4 (L11) table (`opt_sketch.export_viz`, site copy regenerated); dashboard
  EXTRA/LOG; site built, deployed and pushed (master 79b39b0).

**In progress / where it stopped:** nothing half-done. The `l11_driver.sh` on lxplus has exited or will ("all merged"); no L11
condor jobs left. The deck layout was not checked in a browser (the Chrome check needed Dylan to pick a browser).

**Next steps**
1. Send Pierfrancesco §10 and the questions: Li thickness on the ogive's flank (or mask it to the tip), beam spot size, Be vs Al shell,
   a Ø20 × 0.5 mm Be tube for the window (or Al 0.25 / CFRP 0.5).
2. Optional gap 4: a Geant4 PIXE run with protons (G4 ECPSSR) to replace the x-ray yield ESTIMATE (×2–3); it now matters for the
   Be/Al ogive too.
3. If the ogive goes ahead: a run with the Li restricted to the tip sphere in Geant4 (vertices) and a σ 1 mm spot; a 50 µm Cu foil on
   the MM windows against the Mo K x-rays.

**Gotchas**
- `shapes_rates.lib_table` now looks for `L10_` then `L11_` library files; `opt_sketch.ogive_yield_mix` caches by a `name` argument
  (lambda ids get reused: pass `name='tm'` / `'sb'`).
- The flat 1 mm chamber needs `--dump-dist 120` (the default 250 mm dump sits outside a 150 mm half-length chamber: the sim aborts).
- As-built days are statistics-limited (±30–50 %); the 17.64 MeV share of the ogive is counted as background, not signal.
- The Birmingham session's uncommitted files (`birmingham/…`, `.gitignore`) were left alone.

**Key files:** `lnl/target/SHAPES_GEANT.md` §10, `lnl/target/shapes/lxplus/l11_configs.sh`, `lnl/target/shapes/shapes_geant.py`,
`lnl/target/opt_sketch.py` (`ogive_yield_mix`, `geant_rows`), `lnl/target/deck/build_compare_deck.py`,
`~/CLionProjects/MX17_Full_Geant` branch `lnl_ogive` (`include/OgiveProfile.hh`).

## Birmingham: ³He target and full background in Geant4 — updated 2026-10-27 (dylan-Yoga)

**Resume:** study done (30 bar cell 6.7 d / 5.5×10⁻⁴ with a Pb + PE wall exit). Next: ask Birmingham for the real wall/room;
bench the MM cluster cut against neutron recoils; Geant4 a stepped, lined collimator.

**Goal (Dylan):** model Birmingham with the LNL L10 rigour. Is the 500 bar capsule needed, or would a mylar balloon do
(less scattering)? Geant4 the background; can DREAM take it; are the scintillators flooded?

**Done**
- `birmingham/TARGET_GEANT.md` (read §0), `bham_targets.py` (analytic trade), `geant/` (`bham_geant.py` reach,
  `bham_rates.py` loads, deck, lxplus copies), README block, FEASIBILITY.md marked superseded in part.
- MX17_Full_Geant branch **`bham`** (from `soft`, pushed): `--room`, `--shield`, `--bore`, `--plug`, `--src`,
  `--ps-plane`/`--ps-gun`/`--ps-gkeep`/`--ps-drop-uncol`, BPE/PE/concrete/Pb; scripts `submit_bham.py`,
  `submit_room.py`, `bham_chan_reduce.py`/`_merge.py` (quenched light, quenched legs), `bham_ps_merge.py`.
  Binary `…/x17_nfs/MX17_Full_Geant/bin/mx17_full_sim_bham_7182359` (that clone is on `bham`).
- Runs B1–B3 (5 targets × 2 detectors: pairs, forced beam n, 478 keV / ⁸Be γ), R1 (wall stages), R2 (leakage into the
  room: as modelled, +10 cm Pb, +10 cm BPE), R3/R4 (room return, dump 2.5 / 6 m). EOS `…/x17/bham/`, tables `…/bham/sel/`.
- Answer: no capsule, no balloon. The ³He in the beam sets the rate; the balloon matches the cell's σ68 (vertex-limited,
  11°) but holds ×30 less gas (247 d); capsule 58 d; 30 bar cell 6.7 d (87 L ³He, ~217 k€). The room and the wall, not
  the target, load DREAM (pair-only, 85 % live), the big slab (5×10⁷ /s, 33 µA at gain 10⁶) and the MM (0.6 cluster
  per arm per µs).
- Slide note `birmingham-target-geant` deployed; survey dashboard (EXTRA, LOG, g4 rows from
  `birmingham/out/geant/combo/dashboard_reach.csv`) rebuilt and deployed (site commit 3373ab4 on master).

**Next steps**
1. Ask Birmingham: wall thickness and materials, room layout, where a port and a dump could go; measured 0° spectrum and
   γ yields.
2. Bench: one MM chamber with AmBe / D-D, a charge/size cut against recoil clusters. It is worth ×3.4 in days.
3. Geant4: a stepped collimator lined with borated PE / ⁶Li (the halo is 90 % of the leaking neutrons); Pb + PE exit
   simulated together (the headline combines two separate runs); a thicker bunker; dump at 6 m, lined.
4. Budget: the ³He (87 L for the 30 bar cell) is not on the budget page.

**Gotchas**
- `R2_leak_*` (first leakage runs) still contain the uncollided bore beam; use `R2_leakr_*` (filtered: collided, inside
  the room footprint; `geant/lxplus/bham_ps_filter.py`). `R2_leakc_*` were cancelled.
- The quenched spectra come from the 2 kept ROOT files per sample (`*_chanq.npz`, `geant/lxplus/requench.sh`),
  normalised to all files; legs stay in deposited energy (quenched/deposited = 0.98).
- The beam term is factorised (few MC events pass); doubling it costs ≤ 10 % in days.
- The LNL L11 dashboard text of another session is in the deployed facilities JSON (it was in the working tree);
  its code changes are left uncommitted for that session.
- `bham_driver.sh` (lxplus, nohup) was stopped after the last merges.

**Key files:** `birmingham/TARGET_GEANT.md`, `birmingham/geant/{bham_common,bham_geant,bham_rates}.py`,
`birmingham/geant/deck/build_target_deck.py`, `birmingham/out/geant/{,leakpb/,combo/}`.

## LNL: target materials and buildability (Be ogive §20, all designs §21) — updated 2026-10-27 (dylan-Yoga)

**Resume:** analysis done and live; next, check that L11's commit keeps the PS hook, then send PF §20.9 and request quotes.

**Goal (Dylan):** before going back to Pierfrancesco, check that every target design works practically (machining, cost, lead
time, 1 bar, heat, joint, safety) as well as in Geant4. It started as "is Be feasible for his ogive?" (§20) and widened to all
designs (§21).

**Done:**
- **§20, `lnl/target/opt_shell_material.py`** (the ogive shell; → `shell_*.csv`):
  - **Be 0.3 mm + Mo** works: ×20 margins at 1 bar, σ68 ~6° traced. But it is a custom Be-shop part (~5–25 k€, 3–6 months),
    the joint goes on a thick collar the vendor bonds into a Ti/SS CF ring, and it needs LNL safety (RSPP) approval.
  - **Al 6061-T6 0.3–0.4 mm + Mo** is the cheap, in-house version, at the window's level. Mask the Li to the tip.
  - Out: Al 0.2 mm (buckles at 1.8 bar), Ti (too hot).
  - §20.9 is the draft message for PF.
- **§21, `lnl/target/opt_practical.py`** (every deck design; → `practical*.csv`): 1 bar margins, the full heat path at 4 µA,
  parts / cost / lead time / difficulty / gates.
  - The L9 flat target's CFRP chamber (0.4 mm × 600 mm) buckles at ~0.35 bar. It needs ≥ 1 mm and ≤ 300 mm (trace: σ68
    7.4 → 8.2°).
  - Window diamond: 300 µm, not 200 (×1.4 → ×3.3).
  - Cu ogive 200 µm: 3.0 bar.
  - Heat ≤ 70 K everywhere.
  - Be designs: 9–35 k€, 3–6 months plus approval. Everything else: 1–12 k€, 3–14 weeks.
- **Deck `lnl-target-compare`** is live with a build line per design and three new slides ("can we build it?", "physics against
  practicality", "what must change"), from `lnl/target/deck/practical_slides.py`.
- Facilities dashboard LOG lines added; the site is deployed (dylan-cern-site master 99a8b5b, b710f13).

**In progress / where it stopped:**
- The live deck was built from the committed `build_compare_deck.py` with the hook applied in memory (scratch script, now gone).
  The **L11 session (l11-ogive-geant4-gaps) has the 3-line hook in its working copy** and commits it with the L11 results,
  then deploys. It also added a Geant4 flat-target run in a 1 mm × 300 mm chamber, and was asked to update §21's flat row with
  it.

**Next steps:**
1. After L11 commits, `grep -n "PS\." lnl/target/deck/build_compare_deck.py`: expect `PS.enrich`, `PS.strip` and `PS.slides`.
   If they are missing, add them (see the `practical_slides.py` docstring), rebuild, and redeploy with `add-note.py ... --deploy`.
2. Dylan: send PF §20.9 and §21.4.
3. Quotes: CVD diamond Ø20 × 0.3 mm brazed into Ti rings (Diamond Materials / Element Six / Coherent); Be, with the STEP
   (Materion / IBC; ask CERN TE-VSC).
4. LNL mechanical office: an FEA of the window, the shells and the joints. LNL RSPP: Be on a beam line.

**Gotchas / decisions:**
- Everything here is ESTIMATE: closed-form formulas, 1D heat paths, public prices.
- Assumptions to check: the CFRP hoop modulus (50 GPa); diamond strength 280 MPa (growth side) as the design value; Li–Be
  compatibility.
- The Mo liner is traced over the whole ogive wall, which is conservative for Be.
- Do not edit `build_compare_deck.py` while another session holds uncommitted edits to it. Coordinate through SendMessage.

**Key files & commands:**
- `lnl/target/opt_shell_material.py`, `lnl/target/opt_practical.py`: run with `~/PycharmProjects/nTof_x17/.venv/bin/python <file>`.
- `lnl/target/deck/practical_slides.py`: the deck hook.
- `lnl/out/target/options/{shell,practical}*.csv`: the outputs.
- `lnl/target/TARGET_OPTIONS.md` §20–21: the write-up.

## LNL: Pierfrancesco's CAD sketch against our designs — updated 2026-10-27 (dylan-Yoga)

**Resume:** sketch analysed (target-page tab + `lnl-target-compare` deck); Geant4 follow-up is the L11 section below. Dylan: send PF §19.5.

**Goal (Dylan):** analyse PF's sketch (`lnl/mech_models/sketch li target X17.step`), compare it with our designs, and say whether his vision
matches ours. Add a tab with the sketch to the site's target page.

**Done**
- Read the STEP exactly (gmsh/OCC + the STEP entities). There are four loose bodies:
  - A, a pointed 0.2 mm ogive, Ø50 × 63 mm, tip R 3;
  - B, a solid R 25 hemisphere;
  - C, a Ø41 × 1 mm tube, 300 mm long, with a ring channel and two Ø0.56 bores;
  - D, a Li disc Ø40 × 20 µm.
  No materials, and no diamond or tilted window.
- `lnl/target/opt_sketch.py`: the §17 ray-trace with the ogive's exact convex solids; the beam landing on the tip and the Li path
  (`target_model.layered_yield`). Outputs: `out/target/options/sketch_*.csv` and `sketch_viz.json`, injected into the page.
- TARGET_OPTIONS §19; lnl/README read-first line; dashboard LOG + LNL `next`.
- Page `lnl/viz/lnl_target_design.html`, new tab "His sketch (27 Oct)" with:
  - the file in 3D, the Cu ogive with pairs, a Be variant, and a same-scale view next to the L10 hemisphere and our window;
  - a dimensions table, a his-vs-ours table, the trace table, the beam/441 keV table and the questions.
  Site: `facilities/lnl-target.html#sketch`.

**Findings**
- The shape is better than the R 11 hemisphere: 2.9 % X₀ per lepton (hemisphere 4.7 %), and no flange in view. In Cu it is still
  ~5× the window (0.6 %); in Be/Al it is clean. Trace only: Geant4 found the trace far too kind to Cu shells.
- New: 44 % of the beam spot lands on the flank at 65° incidence (2.4× the Li along the path). At 1.03 MeV, 42 % of the protons
  cross 441 keV and the 17.64 line is 69 % of γ₀ (28 % at 1.10).

- Follow-up (same day): slide note **`lnl-target-compare`** (`lnl/target/deck/build_compare_deck.py`), with an overview card for each of
  7 designs and one slide per design. The designs: flat in a chamber, window 45°, 45° on a wide adapter, 0°, Cu hemisphere, Cu ogive,
  Be ogive. `opt_sketch.py` now also traces the 0° window and the window with no end piece.

**Next steps**
1. Send PF the §19.5 questions (Dylan writes the mail).
2. Geant4: an ogive shell in `lnl_shapes` (G4Polycone from `opt_sketch.profiles()`), Cu and Be, with the tip vertex distribution.
3. If he confirms C+D, trace/simulate it with the real tube material.

**Gotchas**
- The STEP bodies are not positioned relative to one another; the "as drawn" view keeps his coordinates.
- The trace's σ68 is not days: no days are quoted for the ogive.
- The site repo had another session's uncommitted work (hub, notes index, sw.js, mx17-model-audit); only lnl-target + the survey json were committed and rsynced.

## Budget: the trigger logic counted in full — updated 2026-10-27 (dylan-Yoga)

**Resume:** trigger + "nothing from n_TOF" folded into the budget (Self €203k). Next: CAEN quotes, LNL loans of NIM gear.

**Goal (Dylan):** the budget page left out most of the triggering (6 N1081B, 6 linear FIFOs, dozens of splitters at n_TOF).
Check what was built and estimate what a future run needs.

**Done**
- What was built comes from `nTof_x17_DAQ/n1081b/n1081b_module_map.py` and `RUN_MODES_2026-07.md`:
  - M1–M6 roles;
  - 4 × 428F wall sums and 2 plastic FIFOs;
  - BNC-T splits.
- `budget/items.py`, trigger group:
  - N1081B: 6 (Lean 5).
  - New **prescaler + trigger word** item. The N1081B has no divide-by-N and its time tags stop above ~50 Hz.
    Self: N1145-class, €2.5k; Upgrade: DT5495-class, €8k.
  - FIFOs: 6.
  - New **splitters + patch cables** item, €5.9k.
  - NIM bins: 3 (23–27 slots).
  - Cabling no longer counts the trigger patch.
- Trigger group: Self €28k → €51k. Totals: Lean €104k, Self €197k, Upgrade €262k. README "Update 2026-10-27".
- Deployed to `facilities/budget.html` (site commit 868282e on master, by rsync: the site repo had another session's
  uncommitted work).

**Next steps**
1. Get CAEN quotes: N1081B × 6, N625 × 6, N1145; DT5495 for comparison.
2. Ask LNL whether they can lend NIM bins or FIFOs.
3. Check whether the FERS can give one OR per wall. That saves M1 and the 4 wall FIFOs.

- Second pass (Dylan: we have nothing from n_TOF; CEA may lend one large NIM bin, no modules): the support stand is now
  bought (it had been "bring the n_TOF stand"), and the questions about owning n_TOF items are gone. Totals: Lean €106k,
  Self €203k, Upgrade €268k.

**Gotchas:** all the trigger prices are guesses; the splitter count (~40) assumes the 32 ganged wall channels.

## Funding: wider and deeper survey, dashboard v2 — updated 2026-10-27 (DESKTOP-BCED9EL)

**Resume:** funding dashboard v2 is live; next: Dylan submits INFN fellowship 29217 by 12 Nov, then STARS/Cariparo asks.

**In progress / where it stopped:** nothing half-done; dashboard live (site commit ebee415), repo on main. No background jobs left.

**Goal (Dylan):** a wider and deeper dive on the external funding options, using the dashboard built on 26 Oct.

**Done**
- Read the call texts where published: INFN bando 29217 (fellowship for non-Italians) and 29230 (the LNL incarico), the ERC
  Work Programme 2027, the STARS@UNIPD 2025 call summary, Cariparo's 2026 call page, DOE DE-FOA-0003665, NSF 26-523, MSCA unit costs.
- `funding/schemes.py`: 30 schemes (was 21). New: STARS@UNIPD, Cariparo excellence call, LNL beam time, ERC Synergy, MSCA Staff
  Exchanges, Twinning, INFRA-2027 access, JRC Geel, MAECI bilateral, Heising-Simons events, Moore EPI. Each scheme now has `call`
  (open / soon / rolling / closed / watch), `eur`, `effort`, `odds`, `facts` (the deep dive) and `next`; `PAY` lists Dylan's salary options.
- Dashboard: "Deadlines in the next eight months" on the overview, call filter and status chips, deep-dive rows, a new Money tab
  (salary options; size of each scheme, log scale). Dark-mode region colours re-stepped (validator: band passes; red/green 6.0 in the
  CVD floor band, so every bar carries its region as text).
- `OPTIONS.md` rewritten: §1 short answer, §6 deep dive, §7 calendar Nov 2026 – Dec 2027, §8 salary comparison; README block.

**Headline:** the INFN fellowship (bando 29217) closes **12 Nov 2026**; Dylan qualifies until he signs the incarico (excluded once he
holds an INFN fixed-term contract); €36 k gross/y × 2 y vs the incarico's €28.8 k × 1 y. STARS@UNIPD (€175 k + PI salary) is his best
pre-ERC grant if a 2027 edition opens.

**Next steps**
1. Dylan: referees today; submit bando 29217 by 12 Nov (LNL + Padova); ask INFN whether holding the incarico until the fellowship starts voids it.
2. Email talent.stars@unipd.it about STARS 2027; Pierfrancesco: Cariparo eligibility of INFN-LNL, CSN3 calendar, LNL PAC for the ⁸Be run.
3. Sound out ATOMKI and a US group for an MSCA Staff Exchange (15 Apr 2027).

**Gotchas**
- MSCA pay for Dylan is an estimate (employer cost €81 k → ~€62 k gross; Italy coefficient 95.3 % from the last table).
- STARS 2027, Cariparo 2027, PRIN 2027 and the ERC StG 2028 dates are expected, not announced; ERC 2028 is the first FP10 call.

**Key files:** `funding/OPTIONS.md`, `funding/schemes.py`, `funding/funding_template.html`, `funding/build_funding.py`.

## LNL: the two target designs in Geant4 (run L10) — updated 2026-10-27 (dylan-Yoga)

**Resume:** study done (window 0.27 d/µA, Cu dome 2.4). Next: send Pierfrancesco the note + asks; Geant4 the window adapter shape.

**Goal (Dylan):** a full Geant4 study of Pierfrancesco's Cu hemisphere and the flat diamond window: anything that can go
wrong (contamination, material backgrounds), the trigger rate against DREAM, the γ load on the scintillators (big plastics).
Choices: dome 200 µm (300 variant), Li 20 µm inside; window Ø20 Ti rings, 45° and 0°, 200/300 µm; 1.03 and 1.10 MeV;
as built and big plastics.

**Done**
- MX17_Full_Geant branch **`lnl_shapes`** (from `lnl_target`, pushed): `--shape dome|window`, `--dome`, `--dome-rim`,
  `--win-plane` (not `--window`: that is the ILL cell option), `--win-ring`, `--win-glue`, `--win-endpiece`, `--line`;
  vertices on the shape; PVC/Epoxy/PEEK/Be/Al. Binary `bin/mx17_full_sim_shapes_39662ea` in `…/x17_lnl/MX17_Full_Geant`
  (that clone is now on `lnl_shapes`). Local worktree removed; the local clone stays on `main` (`git checkout lnl_shapes` for this code).
- Run **L10**: 7 configs × 2 detectors × (X17, M1/E1 at 18.15 and 15.1, 2e7 ⁸Be γ) + γ-line libraries + x-ray lines, all
  reduced and merged (`/eos/…/lnl/target/sel_l10/`, local `lnl/target/shapes/sel/` via `fetch_l10.sh`).
- **`lnl/target/SHAPES_GEANT.md`** (read §0), deck `lnl-target-shapes`, README block, TARGET_OPTIONS §17 marked superseded,
  both dashboards (EXTRA/PEXTRA, LOG/PLOG), LNL page card.
- Headline: window 45° 0.27 d/µA (big plastics), dome 2.4 d/µA (σ68 22°, EPC 46 %); DREAM fine with P = 5–10 on the
  single-arm output; scintillators do not saturate; new: Mo K x-rays in the MM (window), ¹⁹F at the Li/Mo interface at 1.10 MeV.

- Follow-up (same day): diagnostic X17 runs (`X17_m16.8_diag_*`): the window's 55 mm Ø20 Al end piece is the whole extra
  cost (σ68 9.1° → 6.2° without it; bare window 5.7°, better than the flat design's 6.6°). Mount it on a wide, short adapter.
- 3D pages updated (27 Oct, after Dylan asked): `lnl/viz/lnl_target_design.html` (shapes tab: Geant4 boxes above the
  superseded ray-trace text; answers, open questions with a new `done` tag, dropped ideas) and `lnl/viz/lnl_beamline_3d.html`
  (verdicts, answers); site copies `pages/facilities/lnl-target.html`, `lnl-beamline.html` regenerated (import map → vendored
  three.js, fonts removed, back link kept) and deployed. The SHP/BL data tables in those pages are still the ray-trace
  (regenerated by `opt_shapes.export_viz` / `opt_beamline.py`).
- Site: note `lnl-target-shapes` deployed (rsync, site repo had another session's uncommitted work); LNL page card; dashboards.
  Site commit went to `master` (a stray `main` branch I pushed by mistake was deleted).

**Next steps**
1. Send Pierfrancesco the note; ask: grey flange material, how the Mo is deposited/cleaned (no fluorides), Li transfer under Ar.
2. Geant4: the window adapter shape (cone or step to ≥ Ø60 within a few mm; window on the grey flange); an Al/Be cup with a Mo liner (rescue of the dome idea), a 50 µm Cu foil on the MM windows (x-rays), the end piece
   options of §4.1; a Geant4 PIXE run with protons (G4 ECPSSR) to replace the x-ray yield estimate.
3. Bench: ¹⁰⁹Cd / Mo-tube on an MM to see the point clusters; vendor CoA for the Li (Na, N).

**Gotchas**
- `l10_sng.sh` logs `sng … :sng` in the pipe's `submitted.txt`; before that fix its lines matched `lnl_pipe.sh reduce`'s
  pattern and the EPC reduces were silently skipped (fixed 27 Oct, backup `submitted.bak`).
- As-built reach numbers are statistics-limited (±30–50 %).
- The PIXE yields are a BEA scaling (×2–3); the room γ flux is a stand-in.
- `l10_driver.sh` on lxplus was stopped after all merges (27 Oct).

**Key files:** `lnl/target/SHAPES_GEANT.md`, `lnl/target/shapes/{shapes_geant,shapes_backgrounds,shapes_rates}.py`,
`lnl/target/shapes/deck/build_shapes_deck.py`, `lnl/target/shapes/lxplus/`, `lnl/out/target/shapes/`.

## Funding opportunities survey and dashboard — 2026-10-26 (laptop, dylan-Yoga)

**Goal (Dylan):** Pierfrancesco suggested applying for EU/US money with the feasibility studies. Is Dylan (US citizen,
soon on an LNL contract, resident in Italy) eligible for EU schemes? Could the Italian postdoc or Pierfrancesco apply
instead? Any US routes?

**Done:** new `funding/` (README + `OPTIONS.md`, sourced, with **(check)**/**(ask)** marks). Summary: ERC and MSCA
European Fellowships are open to any nationality; ERC StG 2028 (~Oct 2027) is the realistic experiment-sized grant for
Dylan; MSCA PF 2027 (8 Sep 2027) only if ≤ 12 months in Italy by then; apparatus money via INFN CSN3 + PRIN
(Pierfrancesco PI); US federal schemes need a US employer, so Templeton (2027 OFI), a US university PI, or Fulbright.

**Follow-up (same day):** dashboard `funding/` → site `facilities/funding.html` (deployed, linked from the facilities hub);
`schemes.py` is the data, `build_funding.py` builds it. §0 of OPTIONS.md now has Dylan's facts from `~/Documents/CV`
(PhD 10 Nov 2023, France since) and the LNL call (bando 29230/2026, incarico post-doc 12 months renewable, Pierfrancesco
Dirigente di Ricerca). The "latest PDF in Downloads" on the laptop was unrelated; the call was fetched from jobs.dsi.infn.it.
Open: the INFN non-Italian fellowship may exclude Dylan once he holds the incarico (deadline ~15 Dec 2026).

**Next steps (original):** get the §0 facts (PhD dates, LNL contract type and start date, residence for the last 36 months, the
Italian postdoc's details, Pierfrancesco's post); then check the INFN CSN3 cycle and any INFN young-researcher call with
Pierfrancesco; then decide the target scheme and start a proposal outline in `funding/`.

**Gotchas:** first pass from secondary web pages; FP10 (from 2028) may change ERC/MSCA rules and sizes.

## LNL beam line as photographed, around the arms — 2026-10-26 (laptop, dylan-Yoga)

**Resume:** (site deployed 26 Oct, live at facilities/lnl-beamline.html) B1: rewrite §17 item 5 + the design page's window bullet
to the Ø20 Ti-ring window (now traced: 7.1°, 0.21 d), then send Pierfrancesco the links + the §18 asks.

**Goal (Dylan):** show the photographed beam-line components together with the full set-up; is the target centred or
offset; how does scattering in the beam line compare with the target backing.

**Done**
- **The audit's beam-line reading was reversed:** the Cu cup is at the *left* end of `lnl/pictures/LNL_beam_with_li_cu_hemi_target.png`,
  on a ~15 cm grey (insulating?) tube; the right-hand flange is DN63 CF to the accelerator. Correction note in AUDIT §A2.
- `lnl/target/opt_beamline.py` → TARGET_OPTIONS **§18**, `out/target/options/beamline_{trace,theta_profile,clash}.csv`,
  `beamline_viz.json`: every photographed part as analytic solids (scale 1.23 mm/px from the DN40 tube, ±20 %), the 65 k L9
  X17 legs traced through each. Target **at the detector centre** (as every Geant4 run). Results: no accepted leg crosses the
  steel tube, valve, tees, bellows or flanges; the Cu cup costs 9.1° of σ68 (6.8 % X₀ on every leg), the grey flange 0.2°
  (22 % of pairs, 3.4 % X₀ if PVC). With the Ø20 window: window and 0.5 mm Al end piece ~0.6 % X₀ each on half the legs,
  7.1° / 0.21 d; on the grey flange directly 7.6° / 0.23 d. **Clash: the floor stand at ~17 cm hits the bottom arm**; supports ≥ 27 cm back.
- `opt_shapes.main()` run on the L9 legs (they are on the laptop): the audit's new §17 rows filled (photographed cup 15.4°;
  Ø20 Ti-ring window 200/300 µm: 7.1/7.3°, 0.21 d — resolves B1 in favour of the small aperture).
- New page `lnl/viz/lnl_beamline_3d.html` (3 tabs, target-position slider with clash / in-view list, traced pairs coloured by
  what they cross, per-part table, annotated photo, answers). Site copy `pages/facilities/lnl-beamline.html` + card on
  `lnl.html`; both dashboards updated (EXTRA/PEXTRA, LOG/PLOG; proton entry no longer says Ta). Site built, committed and deployed
  (rsync of the four files).
- Desktop: not reachable (not on LAN; Tailscale wanted browser approval). The photos were already pushed from there in
  `0eb8707` and are on the laptop; nothing else on the desktop was checked.

**Follow-up (same day, deployed):**
- **B1 decided by Dylan:** the window is Ø20 mm, 200–300 µm diamond in 0.5 mm Ti rings. Design page (`viz/lnl_target_design.html`,
  site `lnl-target.html`) updated: new recommended variant `t45_ti20` in `opt_shapes.VIZ` (7.1°, 0.21 d), the page's window builder
  reads `ring_mm/ring_w/ring_mat`, and the stress text, open question and answer are corrected. §17 item 5 marked decided.
- Pierfrancesco (via Dylan): the vertical post may just be dangling; the Cu cup can be "glued directly to the CF tube" with much
  less material. New `glued` variant (cup R 17.5, 300 µm, on steel CF or CFRP tube): the tube is out of view either way (0.2–0.3 %
  of pairs), σ68 still 14.2° — the Cu shell is the cost. §18 update, new tab on the beam-line page, pairs off by default.
- To ask/measure: apex-to-first-flange distance and OD, tube OD/wall/material, cup radius/wall; whether "CF" is ConFlat.

**Next steps**
1. Deploy: `! ssh lxplus true`, then in `~/PycharmProjects/dylan-cern-site`:
   `rsync -t facilities/lnl-beamline.html facilities/lnl.html lxplus:/eos/user/d/dneff/www/facilities/ && rsync -t data/facilities-survey.json data/facilities-proton.json lxplus:/eos/user/d/dneff/www/data/`
   (the site repo has another session's uncommitted note, so not the full `deploy-eos.sh`).
2. (done 26 Oct) B1: window → Ø20 in thin Ti rings.
3. Ask Pierfrancesco: grey tube material/wall, the Cu line, moving the stand ≥ 27 cm back, the cup drawing and Li disc size.
4. Geant4 L9 round 5: add the grey flange/tube and the end piece to the target geometry.

**Gotchas:** dimensions are photo estimates (±20 %); the grey material is assumed PVC. The traced pairs are only valid
for the centred target (the page hides them when the slider moves). `export_viz` in `opt_beamline.py` injects the data
between `// BEAMLINE_DATA_BEGIN/END`; re-copy the page to the site with the import-map/fonts edits (see the site README).

**Key files:** `lnl/target/opt_beamline.py`, `lnl/viz/lnl_beamline_3d.html`, `lnl/target/TARGET_OPTIONS.md` §17–18,
`lnl/AUDIT_2026-10-26.md` §A2, `lnl/out/target/options/beamline_*.csv`.

## LNL audit and Pierfrancesco's photos — 2026-10-26 (desktop, dylan-MS-7C84)

**Resume:** decide on the window fix (B1 below), then update §17 + the design page + dashboards and redeploy, then send the
#shapes links. Open the lxplus connection first (`! ssh lxplus true`): it refused non-interactive login today.

**Goal (Dylan):** check the two photos he added to `lnl/pictures/` against the §17 assumptions, then a full audit of the LNL
study. Write-up: **`lnl/AUDIT_2026-10-26.md`** (read it; this entry is the summary).

**Done**
- Photos vs §17: the cup is concave with the Li at the apex as read, but it is the **CN neutron target: 300 µm Cu, thick rim,
  pressed Li disc Ø 6–8 mm** (13–32 % of a σ = 2 mm beam misses it). The beam line is DN40 SS with a gate valve and a vertical
  stub within ~30 cm of the end: they clash with the top arm; ask for ≥ 30 cm of plain pipe.
- **Error found (B1): `opt_shapes.membrane()` was membrane-only; a clamped edge adds bending.** With Roark's large-deflection
  clamped plate: 50 / 100 / 200 / 300 µm over Ø35 mm = 1.26 / 0.97 / 0.60 / 0.28 GPa at 1 bar (old: 0.46 / 0.29 / 0.18). The
  page's "100–200 µm over Ø35 mm" is unsafe. Safe: ≥ 400 µm at Ø35, or 200–300 µm over Ø20–25 mm in thin Ti rings. Added
  `plate_stress()`; `shapes_pressure.csv` regenerated; a correction note under §17 item 5. **Page and §17 text not changed**
  (Dylan's call; it changes the advice to Pierfrancesco).
- `opt_shapes.py`: `dome(rim=)`, `window(ring_mat=)`, Ti in X0, new trace rows (cup 300 µm R 11 with rim; 300/500 µm windows;
  Ø20 window in 0.5 mm Ti rings). Smoke-tested on synthetic legs; **not run on the L9 legs** (table not on this machine, lxplus
  unreachable without an interactive login).
- Everything else recomputed (kinematics, resonance σ, IPC α, R, ATOMKI 2016 target/current, yields, fluence, Li–water,
  conductance, thermal, DAQ live time, thresholds) agrees. Cosmetic: Γ_lab 168 vs Γ_cm 138 (= 158 lab) wording; the proton
  dashboard's `lnl_cn` entry is at 22 Oct / "Ta-coated".

**Next steps**
1. Dylan decides B1; then edit §17 item 5, `viz/lnl_target_design.html` (window bullet + open questions), copy to the site,
   update `survey/dashboard.py` + `proton_dashboard.py`, deploy.
2. `! ssh lxplus true`, `bash lnl/target/lxplus/fetch_l9.sh`, `python lnl/target/opt_shapes.py` → fill the new §17 rows.
3. Questions for Pierfrancesco: cup drawing, Li disc size, spot σ, end flange, valve distance, plain pipe ≥ 30 cm.
4. Geant4 L9 round 5 with the cup as photographed, the Ø20 Ti-ring window, 400–500 µm diamond, CFRP tube end.

**Gotchas:** the Roark K coefficients in `plate_stress()` are from memory (limits check out); get a vendor burst rating.
`lnl/pictures/` is now tracked (two PNGs, 0.7 MB).

**Key files:** `lnl/AUDIT_2026-10-26.md`, `lnl/target/opt_shapes.py`, `lnl/out/target/options/shapes_pressure.csv`,
`lnl/target/TARGET_OPTIONS.md` §17, `lnl/pictures/`.

## LNL target: Pierfrancesco's dome and tilted window — updated 2026-10-24 (dylan-Yoga)

**Resume:** Dylan sends the #shapes-dome / #shapes-window links; on his feedback or sketch, run Geant4 L9 round 5.

**Status at wrap-up:** all committed, pushed and deployed (x17 `fc815bf`, site `22b4857`). Nothing running locally or on lxplus.
Live links to send: `dylan-neff.web.cern.ch/facilities/lnl-target.html#shapes-dome` and `#shapes-window`.

**Goal (Dylan):** understand Pierfrancesco's two target ideas (24 Oct) and check whether they make sense, especially the e⁺e⁻
scattering in the dome and in a LN₂ shield.

**Done**
- `lnl/target/opt_shapes.py` → TARGET_OPTIONS §17 (ESTIMATE):
  - Method: ray-trace of the 65 k accepted X17 legs of Geant4 L9 `li20_mo8_dia50` through analytic solids, plus a Highland toy.
    Calibrated on the six flat L9 configs (σ_int 4.95°, k 0.55, residuals ≤ 1.6°); days come from the Geant4 σ68 → days relation.
  - **200 µm Cu dome: 13.8°, 0.40 d/µA** (design 0.22). Every leg crosses ≥ 1.4 % X₀; near 90° the shell is tangent (8 %);
    past 135° the legs hit the CF flange. Be 250 / Al 200 + Mo 8 domes: 0.21 / 0.25.
  - **Tilted (45°) diamond end window: 7.2°, 0.21 d/µA if the last ~40 mm of tube is ≤ 0.5 mm Al/CFRP**; a SS CF tube there
    gives 14°. The tilt helps because it moves the Cu clamp rings out of the 90° plane. At 45° use 14 µm Li.
  - **LN₂ shroud around the target: 13–15°.** Put the cold trap upstream in the pipe instead; ~10⁻⁹ mbar H₂O stays at the target.
  - Heat at 4 µA with forced air: 24–44 K above the air for all shapes. Pressure: 50 µm diamond over Ø35 mm sees ~460 MPa;
    use 100–200 µm at the full Ø35 mm (a smaller aperture brings the rings into view: r 10 mm → 9.6°), brazed, fast valve.
- **New tab "His two shapes (24 Oct)"** with sub-tabs `#shapes-dome` / `#shapes-window`: a three.js 3D view per variant with 160
  traced X17 pairs coloured by x/X₀, KPIs, a θ-profile chart, the analysis text and a variants table. Its data comes from
  `opt_shapes.export_viz()`, which injects it between `// SHAPES_DATA_BEGIN/END` in the page. The site copy uses the vendored
  three.js: when copying, sed the import map to `../js/vendor/three/`.
- Window trace corrected: the rings now follow the tube's oblique cut. 45° on Al is 7.2° (not 6.9°); a smaller aperture costs the
  leptons (r 10 mm: 9.6°), so the advice is 100–200 µm diamond over the full Ø35 mm.
- Design page (step 3 is now the upstream cold trap; answers, open questions and dropped ideas updated) is live at
  facilities/lnl-target.html. Dashboard EXTRA/LOG updated. lnl/README updated.

**Next steps**
1. Dylan replies to Pierfrancesco: dome only in Be/Al(+Mo); window idea fine with a thin tube end and the flange ≥ 40 mm back;
   the LN₂ trap upstream; ask for the dimensions and the joint (the page's "Open questions" tab).
2. Once the sketch arrives: on `lnl_target`, add `--target-shape dome:R:t` (G4Sphere shell + liner) and a tilted end window
   with a tube end piece, then run L9 round 5 (X17, M1, E1, EPC) and replace the §17 estimates.
3. Unchanged from 23 Oct: bench and irradiation tests; full 3D refit of the chosen stack.

**Gotchas**
- The §17 trace has no EPC of its own: EPC enters only through the flat-set σ68 → days map. Rows above 14.7° are off the
  calibration.
- The L9 "design" has a CFRP 0.4 mm chamber and a Cu holder ring r 10–20 mm right behind the backing. The holder is what legs at
  75–90° cross edge-on.

**Key files:** `lnl/target/opt_shapes.py`, `lnl/out/target/options/shapes_*.csv`, `lnl/target/TARGET_OPTIONS.md` §17,
`lnl/viz/lnl_target_design.html`.

## LNL target design (Li on diamond / Cu foil) — updated 2026-10-23 (dylan-Yoga)

**Resume:** design is live at facilities/lnl-target.html; waiting on Pierfrancesco/LNL feedback, then fold it into the page.

**Goal (Dylan):** a target design for ⁷Li(p,e⁺e⁻)⁸Be at LNL that answers Pierfrancesco's points, documented on an
interactive site page (design, open questions, answers to him, dropped ideas).

**Done (22–23 Oct)**
- Options study `lnl/target/TARGET_OPTIONS.md` §0–13 (22 Oct): 20 µm metallic Li (×8.2 γ₀/proton, 441 share 0.85 %); diamond
  spreads the heat; backing lines never reach 13–18 MeV; Geant4 L9 of 14 assemblies. Design: **Li 20 / Mo 8 / CVD diamond
  50–100 µm at the centre, LN₂ shroud**, 0.22 d/µA to 3σ at R(ATOMKI) (baseline 1.0).
- §14 (23 Oct) **no water needed at LNL**: `opt_thermal.holder()` → a Cu arm Ø10 × 150 mm to the flange keeps the film at 56 °C
  at 4 µA; stainless holders are out; isolate electrically (AlN/sapphire) to keep the target a current monitor.
- §15 **Cu substrate** (his 23 Oct question): Geant4 L9 round 4 (`CFG2_li20_cu{25,100,300,1000}`): 0.21 / 0.30–0.35 / 0.37 /
  0.41 d/µA; `opt_thermal.substrate()`. A 25 µm Cu foil matches the diamond design but caps at ~5 µA and blisters in 1–3 weeks;
  machined Cu ≥ 100 µm costs ×1.6–1.9. Machine the ring/holder in Cu, keep the material under the leptons thin.
- §16 **Li thickness** (his 23 Oct question): `opt_backing.li_thickness_scan()`: keep Li thin (out at 872 keV) and stop the beam in
  the backing; a stopping-thick film gives ×2.2 signal but is 77 % 441 keV; the cliff is at 45–49 µm (1.10 MeV).
- Page `lnl/viz/lnl_target_design.html` → site `pages/facilities/lnl-target.html` (standalone), card on `facilities/lnl.html`,
  slide note `notes/lnl-target-options`, dashboard EXTRA/LOG updated.

**Next steps**
1. Dylan sends Pierfrancesco/Stephan the page; the "Open questions" tab is the list to ask (Li evaporator, Mo on diamond,
   LN₂ shroud, holder/current readout, HPGe, irradiation test, diamond vs Cu foil).
2. Fold the feedback into the page + TARGET_OPTIONS (new dated section), rebuild and redeploy the site.
3. Bench/beam tests: diamond and Mo blistering at 10¹⁹–10²⁰ /cm²; Li adhesion on Mo-coated diamond; Li at known p(H₂O).
4. Full 3D template refit of the chosen stack (needs γ₁ and 17.64 MeV templates for it); Mo-on-Cu foil if the foil is chosen.

**Gotchas**
- `opt_geant.py` is a relative comparison scaled to the FEAS §14 fit. Cu 100 µm: fit 0.35 vs counting 0.30 (thin EPC template).
- The page's data arrays (HOLD, PROF, LIS) are pasted from `thermal_holder.csv`, `depth_profile`, `li_thickness_scan.csv`;
  re-paste if the model changes, then re-copy the page into the site repo (not generated) and run build + deploy.
- ESTIMATES: AlN washer and joint resistances, water sticking on Li, Mo H tolerance, Coulomb excitation of Mo/Ta/Cu.
- lxplus: `l9_driver.sh` (nohup, `analysis/l9_driver_c.log`) was still finishing timing jobs at wrap-up; all 16 Cu tables
  are merged in `$E/target/sel_l9/` and it exits by itself. Nothing else queued.

**Key files:** `lnl/target/TARGET_OPTIONS.md`, `lnl/target/opt_{thermal,backing,geant}.py`, `lnl/viz/lnl_target_design.html`,
`lnl/target/lxplus/{l9_configs.sh,submit_l9b.sh,l9_driver.sh,fetch_l9.sh}`, outputs `lnl/out/target/options/*.csv`.

## Dashboards: AMANDE, studied rings, days-to-ATOMKI metric — updated 2026-10-22 (dylan-Yoga)

**Resume:** done and live; nothing half-done. Optional next: ask ASNR AMANDE its DC proton current at 0.9–1.1 MeV.

**Goal (Dylan):** add AMANDE (Cadarache) to the neutron dashboard; bring the dashboard up to date; make "Studied" a
secondary flag (ring) with Potential/Marginal/Eliminated as the fill colour.

**Done**
- AMANDE (ASNR, ex-IRSN): neutron row `amande` in `survey/catalogue.py` + `dashboard.py`, verdict **TARGET**. Max
  5.9e8 n/s into 4π (Ti-T, 2 MeV; Lebreton CYGNUS 2011), ×3 forward (est.), Demokritos 1.7 cm geometry: ×~49 the
  Demokritos lab flux, ~260 d to 3σ, and the Ti-T target makes p + ³H pairs itself. It was already in the proton survey
  (`irsn_amande`, MARGINAL, current unknown); added a `PEXTRA` next step there.
- `STUDIED` is no longer a verdict in either catalogue. New verdicts: ILL PF1B and GANIL/NFS MARGINAL, n_TOF EAR2 DUTY,
  Demokritos (neutron) TARGET; proton LNL and Demokritos POTENTIAL. The JSON has `studied` = effort ≥ 3.
- Site (`js/facilities-survey.js`, shared by both dashboards): verdict = fill, blue ring = studied, gray ring = not;
  a Studied / Not studied filter in the legend; legend counts show "rows · sites" when they differ (the "4 potential
  but 7 dots" confusion: the cyclotron ⁹Be(p,n) row sits at 4 sites). Neutron page's "Where it stands" card rewritten
  for 22 Oct. SURVEY.md §0/§1.3/§5 regenerated from `facilities.csv` (it predated the dedicated studies).

**Follow-up (same day):** the headline metric is now **days to the ATOMKI strength**: it sizes the map markers
(log scale; neutron 1 d → 10⁵ d, proton 45 min → 3 d via `NF_CONFIG.size`), orders the ranking (days panel, raw X17/day
beside it) and the table (default sort). The page quotes the reach for a 2-week run, ρ₅₀ √(50/14) (the write-ups keep
50 d = one ILL cycle). Studied = a black ring then a yellow ring around the verdict colour (map, table, ranking; `--v-ring`/`--v-studied`
in the page CSS); the selected site gets a dashed outer ring. The detail panel shows X17/day as the head with days
to ATOMKI under it. Dylan decided the write-ups/slides keep their 50-day reach (no update needed). `dashboard.py`
`study_days` gives Demokritos (12 600 d) and AMANDE (~260 d, est.) a days value. The hub's mini chart is in days too.

**Gotchas:** the site repo still has another session's uncommitted det3 work; only the facilities files were committed
and rsynced. Hub cards now show ILL/GANIL as Marginal and n_TOF/Demokritos as Closed (from their verdicts).

**Key files:** `survey/catalogue.py`, `survey/dashboard.py`, `survey/proton/proton_catalogue.py`, `proton_dashboard.py`;
site `js/facilities-survey.js`, `pages/facilities/{neutron,proton}-facilities.html`.

## Proton world survey and dashboard — updated 2026-10-22 (dylan-Yoga)

**Resume:** proton survey live; next: Geant4 ¹¹B(p,γ)¹²C at 1.88 MeV, then ask LNGS / JRC / Felsenkeller.

**Goal (Dylan):** a full world search of proton beams for X17, catalogued and ranked like the neutron survey, on its
own dashboard.

**Done**
- `survey/proton/`: `PROTON_SURVEY.md` (§0 answer), `proton_reach.py` (model), `proton_catalogue.py` (60 named rows +
  verdicts; census of the 267 electrostatic machines in the IAEA list), `proton_dashboard.py` (site data, `PEXTRA`/`PLOG`),
  `SOURCES.md`, `RESEARCH_NOTES.md`, `iaea_electrostatic.csv`; outputs `out/current_scan.*`, `out/ranking.*`,
  `out/triage.csv`, `out/census.csv`.
- Model: days to 3σ at the ATOMKI strength per µA from the Geant4 anchors (⁸Be LNL 1.0 / 17 d; ⁴He Demokritos
  3.6 / 35 d, big plastics / as built); ¹²C = 0.63 × ⁸Be (ESTIMATE); DREAM live from LNL §14.1; target caps 4 µA thin,
  20 µA cooled (10 µA Ti-T), ESTIMATE.
- **Result:** the target sets the reach. Above ~20 µA every machine gives ⁸Be in ~1.3 h (big) / 0.9 d (as built); the
  best machine beats LNL CN by ≤ ×5. POTENTIAL: LUNA-MV, JRC MONNET, Felsenkeller, PTB PIAF, TUNL LENA, Notre Dame 5U,
  iThemba. X17 LAB: ATOMKI, MEG II, Hanoi, Montréal, IEAP Prague, Melbourne. WATCH: NPL (new ≥ 300 µA Tandetron).
- Site live: <https://dylan-neff.web.cern.ch/facilities/proton-facilities.html> (site commit fb8529d, files rsynced to
  EOS). `js/facilities-survey.js` takes `window.NF_CONFIG` (`js/facilities-proton-config.js`) so one script draws both
  dashboards. Hub proton panel updated.

**In progress / where it stopped:** nothing half-done. Nothing running on lxplus from this workstream.

**Next steps** (in order of what moves the ranking most)
1. **Geant4 ¹²C** (replaces the §1.3 ESTIMATE; it may be the fastest claim). On the `lnl` branch: `--target li` with a
   ¹¹B film (~2 mg/cm², enriched) on a cooled C or Cu backing; samples X17 m 16.86 from E* ≈ 17.7 MeV (E_p 1.88),
   E1 IPC at 17.7 MeV, `--gamma-lines` 17.7 + 12.7 (γ₁ to 4.44) + 4.44 for EPC/singles. Reduce with `lnl_pipe.sh`, fit
   with the LNL 3D fit, then put the days into `proton_reach.REACTIONS['c12']` (status 'Geant4') and rerun the chain.
2. **Fix the cooled-target cap** (every POTENTIAL day scales with it): Geant4 the thick cooled backing at the
   Demokritos +12 cm offset for Li₂O (`--backing Cu:1000`, `--target-y`), plus a hydrogen-fluence/blistering estimate
   (~4×10¹⁹ /cm²/day at 20 µA, σ = 2 mm) and a wobbler. Update `CAP` in `proton_reach.py`.
3. **Emails** (then set `contact`/`next` in `PEXTRA`, add a `PLOG` line, rerun `survey/dashboard.py`, rsync the data):
   - LNGS Bellotti IBF (via Gustavino, LUNA): Ti-T targets underground, hall space for a ~1.6 m apparatus, beam-time cycle.
   - JRC Geel MONNET: next EUFRAT call, lowest proton energy of the tandem, Ti-T/⁷Li at 10–20 µA.
   - Felsenkeller (HZDR): proton current from the terminal RF source at 1–2 MeV; ChETEC/EURO-LABS TA.
4. Ask the Tandetron labs (iThemba, HZDR, IFIN-HH, CMAM, Surrey, JSI, RBI, NPI) their proton current at 0.45–0.55 MV
   terminal: most MARGINAL currents are class defaults (marked est.).
5. Collaboration question for Dylan: is a joint run at ATOMKI (200 µA Tandetron, tritium, our µRWELL demonstrator
   already tested there) acceptable, given ATOMKI is the lab being checked?
6. Optional: a slide note (`slide-note` skill) summarising the proton survey, like the neutron ones.

**Gotchas / decisions**
- The site repo has another session's uncommitted det3 work (notes/det3-*, hub/index.html, notes/index.html, sw.js).
  Don't run full `deploy-eos.sh` over it; rsync only the facilities files. sw.js doesn't cache them.
- Claim windows: ⁸Be needs 1.03–1.10 MeV, ⁴He 0.9 MeV and tritium ≠ "no", ¹²C 1.88 MeV.
- Census verdicts are rule-based (terminal voltage, AMS words in the name); the IAEA list is mostly 2015 vintage. Pulled
  from its public SharePoint REST API: `nucleus.iaea.org/sites/accelerators/_api/web/lists/getbytitle('Accelerators Public List')/items`.
- Proton reach is quoted in days to the ATOMKI strength (R or B_x are not X17/IPC); the dashboard's "50-day reach" is √(days/50).

**Key files & commands**
- `survey/proton/PROTON_SURVEY.md`, `proton_reach.py`, `proton_catalogue.py`, `proton_dashboard.py`
- `PY=~/PycharmProjects/nTof_x17/.venv/bin/python; $PY survey/proton/proton_reach.py; $PY survey/proton/proton_catalogue.py; $PY survey/dashboard.py`
- Site: `cd ~/PycharmProjects/dylan-cern-site && python3 scripts/build.py && rsync -t data/facilities-proton.json lxplus:/eos/user/d/dneff/www/data/`

## LNL lithium target study — updated 2026-10-22 (dylan-MS-7C84)

**Resume:** done and live as notes/lnl-lithium-target. Next: ask the LNL ⁸Be group the four questions in TARGET_STUDY §11.

**Goal (Dylan, from Pierfrancesco):** find why the LNL 2023–24 ⁸Be run never reported, suspected to be the Li target, and
study in depth how a thin Li target is made and what goes wrong (thickness, contamination, carbon, ...).

**Done**
- `lnl/target/TARGET_STUDY.md` (§0 is the bottom line).
  - **Likeliest LNL problem:** LiF at 1.03 MeV. ¹⁹F(p,α_π) makes 2.5–3.5×10³ 6.05 MeV E0 pairs per ⁸Be pair. Hanoi/ATOMKI
    (arXiv:2401.11676) say this "would overload" a ΔE–E DAQ, and switched to Li₂O. This is an inference from public facts.
  - **Second:** heat. ATOMKI-style 10 µm Al strips run at 440–660 °C per µA (Li diffuses through the Al, the foil
    punctures). This reproduces ATOMKI 2016 and Hanoi.
- MX17 spec:
  - Li₂O (no LiF above 441 keV) on an edge-clamped cooled disk (graphite or Cu at 4 µA), moved under Ar, PIGE plus
    441 keV scans.
  - 3D-fit bias < 0.06 R_ATOMKI for a 20 % 441-keV share; an angle-only fit gives +0.20.
  - Boron: a fit bias of −0.02 even at B/Li = 0.24.
  - Carbon hurts only the 441 calibration.
- Code: `lnl/target/target_model.py` (yields, ¹⁹F/¹¹B, heat, diffusion, evaporation, carbon, fluence), `target_rates.py`
  (MX17 and LNL-like rates from Geant4 singles), `target_fit_bias.py` (Fisher bias through lnl_nd), `deck/build_deck.py`.
- Geant4 run L8 on lxplus (binary `mx17_full_sim_lnl_bc4cd6c`): E0_6.05_bigP, gam_19F_bigP, E1_16.9 (as built and bigP),
  E1_16.9_bigP_open70.
- Singles libraries: `$E/target/*_singles.npz` → `lnl/target/sel/` (gitignored). The boron template was merged to
  `$E/sel_v3/L8_E1_16.9_bigP_sel.npz` and copied locally as `lnl/sim/sel_v3/L2_E1_16.9_bigP_sel.npz` (the name the fit loads).
- Live: <https://dylan-neff.web.cern.ch/notes/lnl-lithium-target.html>. Facilities LNL page card, dashboard EXTRA/PROTON/LOG
  updated; README read-first; pointer in TARGETS.md.

**In progress / where it stopped**
- Condor reduces of `L8/E1_16.9_bigP_open70` (cluster 4526754) were still running. They are not needed: the fit uses the
  no-cut sample. To upgrade: `SEL=$E/sel_v3 bash lnl_pipe.sh merge L8/E1_16.9_bigP_open70`, copy it as
  `L7_E1_16.9_bigP_sel.npz`, rerun `target_fit_bias.py`.

**Next steps**
1. Ask Marchi / Góngora-Servín:
   - trigger rate and dead time at 1.03 MeV against 441 keV;
   - backing, holder and target history;
   - the α absorber;
   - the thesis and the LDMA 2025 slides (agenda.infn.it/event/43758 was unreachable).
2. Ask the LNL target lab about Li₂O deposition, Ar transfer and B analysis.

**Gotchas**
- The ¹⁹F α_π below E_cm 1.0 MeV is a constant-S extrapolation (±×3). The ¹¹B σ is a Breit-Wigner estimate. The heat
  model's emissivity is the main unknown.
- E0 pairs never make two-arm legs (0 in 1.8×10⁶), so fluorine reaches the E_sum window only as accidentals.

**Key files:** `lnl/target/TARGET_STUDY.md`, `lnl/out/target/*.csv`, `lnl/data/f19/`.

## (p,n) neutron-source primer slides — updated 2026-10-21 (dylan-MS-7C84)

**Resume:** finished, live as notes/pn-neutron-sources-explained; nothing left (delete this section next time).

**Goal (Dylan):** a simple, picture-first explainer of the ⁹Be(p,n)-type source principle for a newcomer.

**Live:** <https://dylan-neff.web.cern.ch/notes/pn-neutron-sources-explained.html> (site commit 47d29ad, master).

**Done**
- `docs/pn_source_explainer/build_deck.py` (10 slides, reads the studies' outputs; no new physics): what the
  neutron is for and the 2.75 MeV window; p in, n out; threshold and two-body E_n(0°) vs E_p (Li 1.88, Be 2.06 MeV);
  thick-target spread (Birmingham spectra vs E_p); Li vs Be spectra (Li 100 %, Be 42 % useful at 0°); fast
  neutrons fake legs (×64, DREAM live 0.99 vs 0.45); 4π field + wall; ranking (×N past ATOMKI); takeaways.
- Framing correction: the top (p,n) sites (Birmingham, FRANZ) are **lithium** ⁷Li(p,n); Be(p,n) (NPI Řež) trails ×2.6.

**Gotchas:** the shield slide's "×113 per bare arm" is the same for Li and Be at 2 m without filters (pure geometry);
Birmingham's FEASIBILITY ×300 is relative to the 5 cm-Pb-filtered cell flux.

## Three more dedicated facility studies: FRANZ, ⁹Be(p,n) cyclotron, LANSCE WNR — updated 2026-10-21

**Resume:** finished and deployed. Next: send the facility questions (each `FACILITY.md` lists them).

**Goal (Dylan):** study the next three most promising neutron facilities in parallel (by days-to-ATOMKI
among those not yet past effort 2).

**Done** (three parallel agents, no new Geant4; all re-weight the existing soft-beam N5/G5/G6 and NFS N4 runs)
- `franz/`: thin Li, cell 0.5 m. **3.3e-4 / 50 d at the design 20 mA DC** (ties Birmingham, ~2.4 d);
  licence (< 5 % duty) 2.2e-3; today's ion source (~1 %) 4.9e-3. Statistics-limited. Thick Li crosses the ⁸Be
  resonances (×1.6 worse). 2 MeV beam not reported yet. Stays WATCH.
- `bepn_cyclotron/`: ENDF/B-VIII.0 (LA150) thick-Be model, checked to 1 % on two published yields.
  **NPI Řež TR-24, 18 MeV, 0°, 2 m: 8.7e-4** (~17 d); 57 % of neutrons > 2.75 MeV make legs, DREAM live 0.45.
  KURNS 30 MeV / 1 mA 1.5e-3. MARGINAL → POTENTIAL (weak).
- `lansce_wnr/`: Nowicki 2017 per-angle yield, macropulse-resolved live time, ToF 0.2–2.75 MeV.
  **4FP90L at 10 m: 8.4e-4** (~16 d); 100 Hz upgrade 5.5e-4. Reproduces NFS (3.31e-3 / 0.030). MARGINAL → POTENTIAL.
- `survey/dashboard.py`: `g4` entries may now name a study's own reach CSV (`(label, key, (csv, {col: val}))`);
  EXTRA/LOG/HUB for the three. `catalogue.py` verdicts/reasons, `SURVEY.md` §6.1, `SOURCES.md` updated.
- Live: notes `franz-x17-feasibility`, `bepn-cyclotron-x17-feasibility`, `lansce-wnr-x17-feasibility`; dashboard
  data deployed.

**Next steps**
1. Ask FRANZ (2 MeV yet? path to DC, Li target, hall space), NPI (converter running? port through the TR-24 vault
   wall?), LANSCE (90L beam time, room at 7–10 m, γ flash at 90°, 2027–28 current).
2. Not modelled anywhere: the room/hall return, MM occupancy from soft γ, the WNR γ flash in the drift.
3. FRANZ's 0.5 m leaves ~0.3 m for chamber + shield (estimate); the cyclotron shield (~1 m BPE + Fe) is an estimate.

**Gotchas**
- `survey/soft_sim/sel/` and `survey/.cache/` were (re)filled by the agents (gitignored).
- bepn's > 20 MeV rows use N4 with legs = ok singles × 10.3 (N5's 10–20 MeV ratio); 18 MeV baseline doesn't use them.
- WNR spectrum is read by eye from one figure (±20 %); current taken as 1.56 µA (older docs: ~4 µA).

**Key files:** `{franz,bepn_cyclotron,lansce_wnr}/FEASIBILITY.md`, `*/deck/build_deck.py`, `survey/dashboard.py`.

## Facilities hub reorganised: neutron and proton dashboards — updated 2026-10-21

**Resume:** hub done and deployed. Next: build the proton dashboard (survey + reach per machine).

**Done**
- `dylan-cern-site/facilities/` is now a dashboard: neutron and proton mini-dashboards side by side, then a card list
  (status, latest work, next, links), then the cross-facility hardware studies. `proton-facilities.html` is a stub.
- Crumbs run Facilities › dashboard › facility on ILL, LNL, GANIL, budget; the site hub lists both dashboards.
- `survey/dashboard.py` now writes `hub` (which cards, route, page), `proton` (LNL, Demokritos) and tags each `LOG` line with facility keys.
  Adding a facility card: add it to `HUB`; its "latest" line comes from a `LOG` entry carrying its key.

**Next steps:** proton `EXTRA`-style catalogue; ask whether LNL/Demokritos should also stay under neutron cards (Demokritos is on both).

## FRM II MEDAPP and Birmingham HF-ADNeF: dedicated studies with Geant4 — updated 2026-10-20 (dylan-Yoga)

**Resume:** finished. Next: email FRM II (restart, space) and Birmingham (beam port, room size); Geant4 the
Birmingham shield wall + room.

**Goal (Dylan):** deeper research and feasibility for the two most promising survey sites; a directory each,
simulations as needed, and a cern-note slide deck each (where they are, a beamline cartoon, the potential).

**Done**
- `frm2_medapp/` and `birmingham/`: `FACILITY.md` (sourced records), `FEASIBILITY.md` (numbered, dated),
  beam models (`medapp_beam.py`, `bham_beam.py` with a thick-Li slowing-down MC and `shield()`), decks.
- Geant4, MX17_Full_Geant branch **`soft`** (from `nfs`, pushed; 8f96537 + data file): `--beam-particle gamma`,
  `submit_nfs.py --spectrum`. Broad-band runs on the NFS cell/arms, both hardware sets, reduced in the job:
  N5 (9×10⁷ forced neutrons, 1/E 1 keV–20 MeV), G5 (2×10⁸ γ, 1/E 0.1–20 MeV), G6 (2×10⁸ γ, flat 14–19 MeV).
  Merged with `survey/soft_sim/lxplus/soft_beam_merge.py` into `/eos/experiment/ntof/data/x17/nfs/sel_soft/`.
- `survey/soft_sim/soft_reach.py`: re-weights every Geant4 row to a source; own accidentals, correlated
  (factorised; direct agrees to 1–3 %), live time, occupancy, NFS signal tables, DC θ fit, throttle scan.
- **Results (50 d, big plastics, E* ≤ 22 MeV):** MEDAPP **4.2×10⁻⁴** (as built 5.4×10⁻⁴; γ/n = 3: 6.5×10⁻⁴),
  ~4 d to ATOMKI, γ-limited, throttle ×0.32. Birmingham **3.3×10⁻⁴** at 2.8 MeV / 2 m / 5 cm Pb (as built
  1.0×10⁻³), ~2.4 d, statistics-limited at full current. Soft neutrons: 2–5×10⁻⁷ singles per arm, ×30 below
  the survey's flat bound; γ below 2.7 MeV make no legs.
- **Live:** <https://dylan-neff.web.cern.ch/notes/frm2-medapp-x17-feasibility.html>,
  <https://dylan-neff.web.cern.ch/notes/birmingham-x17-feasibility.html>; facilities landing page cards; the
  dashboard (EXTRA effort 4, `g4` reach rows from `soft_reach.csv`, LOG line, catalogue reasons). Site
  commit cf383bf (master).

**Next steps**
1. Ask FRM II: restart date, space in MEDAPP/NECTAR, γ field at the cell, beam time (FACILITY.md §4).
2. Ask Birmingham: room dimensions, a port through a wall, measured 0° spectrum and γ yields, protons after the
   deuteron upgrade (FACILITY.md §3).
3. Geant4 the Birmingham shield wall + room (the ~50 cm BPE is an estimate with a ×100 range in its input).
4. Micromegas occupancy from γ that make no leg (478 keV at Birmingham) is not in the model.
5. A cosmic veto would help both (cosmics are a third of Birmingham's background).

**Gotchas**
- The x17_nfs lxplus clone is now on branch `soft` (a superset of `nfs`).
- Leg = SiPM ≥ 0.5 MIP AND back plastic ≥ 0.5 MIP (1.7 MeV): soft γ and < 1.7 MeV neutrons cannot make one.
- `soft_reach.py --hw/--tag/--corr` for tests; decks run with the nTof_x17 venv (pandas).
- `bham_beam.py` needs `soft_reach.py` outputs for `out/bham_shield.csv`; run it after.

**Key files:** `frm2_medapp/FEASIBILITY.md`, `birmingham/FEASIBILITY.md`, `survey/soft_sim/README.md`,
`survey/soft_sim/soft_reach.py`, `*/deck/build_deck.py`.

## X17/IPC normalisation documented; dashboard map fixes — updated 2026-10-20 (dylan-Yoga)

**Resume:** finished; only open item is asking the rate-table author what the 2.5 % X17/IPC is relative to.

**Goal:** check that the dashboard's "X17/day" is fair across facilities; map usability.

**Done**
- `docs/X17_IPC_NORMALISATION.md`: the 2.5×10⁻² in the Dec-2025 n_TOF rate table (42 X17/day) has no
  source and is ×17 above ATOMKI (⁴He 1.5×10⁻³, ⁸Be 1.6×10⁻³). Decision: 1.5×10⁻³ everywhere here.
  §4 is the factor-by-factor comparison of the rate table against the dashboard's n_TOF row (7.7/day).
- Site map (`dylan-cern-site`, deployed): 4:3 frame capped to the viewport (floor 320 px), scroll-wheel
  zoom about the cursor, World view fits the sites, refit of the active region on resize.
- Dashboard "Days to ATOMKI" (table column, panel row, ranking tooltip; `dashboard.csv` `days_to_atomki`):
  days = 50 × (ρ₅₀ / 1.5×10⁻³)², since the Fisher reach falls as 1/√T at a fixed (throttled) rate.
  Statistics only. FRM II MEDAPP < 1 d – 1.3 yr, Birmingham 1.4 – 300 d, ILL PF1B 620 d. Ranking plot unchanged.
- `survey/dashboard_map.py`: land rings cut at the antimeridian. Russia's Chukotka ring was smearing a
  band of land across Canada/Greenland at ~66°N. `data/world-map.json` regenerated.

**Decisions:** the dashboard's two approximations stay as they are (Dylan, 2026-10-20): the capsule is
8 cm long (as built it averages ~5.3 cm; ×1.5 bias toward fast beams) and n_TOF uses the isolethargic
stand-in spectrum, not the measured EAR2 one. The two roughly cancel for n_TOF (7.7 vs ~8.4/day).

**Next steps**
1. Ask the rate table's author what the 2.5 % is relative to; pull the ⁴He papers into `survey/refs/`.

**Gotchas:** the site repo's branch is `master`, not `main`. `pkill -f <pattern>` kills your own shell
if the pattern is in the command line; use `fuser -k <port>/tcp`. Headless Chrome `--dump-dom` ignores
`--window-size` (~780×490 viewport).

## Big trigger plastics refreshed: DIY cost, γ sensitivity, splitting, light — updated 2026-10-20 (dylan-Yoga)

**Resume:** `trigger_scint/TRIGGER_OPTIONS.md` §8. Next: ask Pierfrancesco what his €2k/plate covers, then do the
γ follow-up (§8.6), starting with `C1w_P5` on lxplus.

**Goal (Dylan):**
- Fold Pierfrancesco's comment ("buy the plastic, polish/wrap/couple PMTs ourselves") into the large-scintillator
  plan and the budget, and cross-check it.
- Record the γ-sensitivity follow-up.
- Consider splitting the plate in 2+.
- Check light uniformity for thick and wide plates.

**Done:**
- Read the comments through the page's Apps Script GET endpoint. The Drive connector here is another Google
  account and can't open the sheet.
  - Pierfrancesco: €8k for 4 plates (Scionix), PMTs borrowable; LS rebuild €7k (cases + 16 PMTs).
  - Stephan: MM re-bulk / new PCB batch. **Not folded in yet.**
- `costs.py`: DIY route (`piece_cost_diy`, `arms_diy`), with anchors: Scionix/Pierfrancesco, cast ~$40/kg (2001),
  CERN 2025 EJ-200 80 × 80 × 2 at 6k CHF, Felsenkeller Scionix 5 cm panels.
  - 4 × 78 × 80 × 5: **€30k (14–68k)**, against €82k vendor-finished.
- Budget: new options (diy5 = Upgrade default, diy5split, diy4, LS rebuild) and confidence level "collab".
  - **Upgrade €286k → €234k.** Deployed (site commits e6c1a14 + next).
- `sim/trig_threshold.py` (T1 parts copied to the job tmp, not kept):
  - leptons leave a median 7.6 MeV even in 10 cm;
  - a 2.5 MeV leg threshold costs 6 % of the E_sum > 13 signal (3 MeV: 15 %);
  - seams: 3.9 % of legs within 1 cm for N = 2.
- `gamma_toy.py` (analytic): a 5 cm plate is ×2.4–2.8 the γ singles of a 2 cm one; a 2.5 MeV threshold kills
  H-capture and natural γ. Rates per µSv/h in `out/gamma_rates.csv`.
- `optics_toy.py --refresh`:
  - thickness keeps uniformity (PVT 4–5 % xy, ~2 % depth) but costs pe/MeV ∝ 1/T;
  - polystyrene (1 m attenuation) gives 10–18 %;
  - a split doubles the light per bar.
- Slide note **live: https://dylan-neff.web.cern.ch/notes/big-trigger-plastics.html** (8 slides), built by
  `trigger_scint/deck/make_big_plastics_deck.py` from the study's CSVs. Rebuild, then
  `add-note.py trigger_scint/deck/out/big-plastics.html --slug big-trigger-plastics --force --deploy`.
- ILL P5L/P5B analyses (finished 2026-10-02, never pulled) are in `sim/bkg/`:
  - **P5B 4.1e-3 / He tube 3.3e-3 vs as built 8.4e-3 / 7.3e-3.**

**Next steps:**
1. Ask Pierfrancesco: €2k for 78 × 80 × 5? PVT or PS? Which PMTs are the 8 borrowed ones (2"/3")? Get the
   Scionix quote.
2. γ follow-up (TRIGGER_OPTIONS §8.6):
   - lxplus: make `C1w_P5` and run `bkg_reach.py` for bare P5; rerun P5B with a 2.5 MeV leg;
   - NFS N3/N4 with 4 cm, split, 2.5 MeV;
   - put the big plate (1 vs 2 bars) in the survey soft-beam run;
   - ask the ILL for the casemate dose rate.
3. A two-bar option in Geant4 (`--big-plastic`), or per-bar scoring in `trig_reduce.py`.
4. Fold Stephan's MM comments into `budget/items.py`.
5. LNL deck price slide still shows the vendor-finished ~€93k (unchanged model). Update it if Dylan wants the
   DIY number there.

**Gotchas:**
- The thick-plate threshold cannot scale with T: the deposit is the residual energy.
- `gamma_toy` deposits are unsmeared; use 2.7–3 MeV where ²⁰⁸Tl matters.
- `optics_toy --refresh` takes ~1 h locally.
- Headless Chrome screenshots hang with the default profile: pass `--user-data-dir=<tmp>`. A render takes ~2.5 min
  (font fetch).
- The site deploy for the note ran `--deploy` while the site repo held another session's uncommitted
  neutron-facilities/dashboard edits. Those went live on EOS but are **not committed by me**; that session owns them.

## Neutron-facility dashboard on the site — 2026-10-20 (dylan-Yoga)

**Resume:** dashboard live (facilities/neutron-facilities.html); next = Geant4 soft-beam run, then update EXTRA/LOG + redeploy.

**Goal (Dylan):** a shareable dashboard of every neutron facility: world map with clickable sites, per-beam
info, how far each has been explored, headline "X17 per day" (crude, asterisked).

**Done:**
- `survey/dashboard.py` → site `data/facilities-survey.json` + `survey/out/dashboard.csv`. Headline:
  n/s on the n_TOF capsule (500 bar, Ø2 cm × 8 cm; flux × π cm²) × ⟨P⟩ (survey_yield, 500 bar capsule) ×
  1.5e-3 × 86400. Rows without a number are bounded (≲/≈ another row); `est` flags guessed inputs.
  Effort 1–4 (catalogued / scaled model / dedicated study / Geant4).
- Examples: MEDAPP 3 900/day, Birmingham (2 m) 900 est., PF1B 120, NFS 50, n_TOF EAR2 7.7, Demokritos 0.76/µA.
  The ⁹Be(p,n) cyclotron row tops raw production at 10 000 est., on a guessed yield.
- `survey/dashboard_map.py`: Natural Earth 110m (world-atlas 2.0.2) pre-projected, Equal Earth.
- Site (dylan-cern-site master): `pages/facilities/neutron-facilities.html`, `js/facilities-survey.js`,
  linked from `facilities/`; deployed.

**Next steps:** update EXTRA/LOG + rerun + build/deploy whenever a facility moves (Geant4 soft-beam run,
emails to FRM II / Birmingham / LANSCE).

**Gotchas:** the reach column is the survey's E* ≤ 22 MeV value (NFS shows 0.0165, not the 3.3e-3 all-E*
headline). `dashboard.py` asserts every catalogue key has an EXTRA entry: add one with each new catalogue row.

## World survey of neutron facilities (for a paper) — updated 2026-10-20 (dylan-Yoga)

**Resume:** survey done (`survey/SURVEY.md` §0, sources in `survey/SOURCES.md`); next = Geant4 soft-beam singles run, then ask FRM II / Birmingham.

**Goal (Dylan):** the facilities studied so far are not feasible in ~weeks with a ³He target. Survey every
current and near-future neutron facility, analyse the highest-flux ones (thermal and ~MeV), eliminate the rest
by comparison, and keep a "potential" list for dedicated study. Possibly a paper.

**Done:**
- Web survey and catalogue: `survey/catalogue.py` → `survey/facilities.csv`, 59 rows, each with status, number,
  verdict and source.
- `survey_yield.py`: pairs per entering neutron vs E_n. Thermal 4.8e-11; ~1e-8 at 1 MeV (×200 per neutron).
  Epithermal 1/E only ×3.6.
- `survey_absorbed.py`: the ILL rate walls (walls_tubeMy_e14) carried to every cold/thermal beam.
  - None beats PF1B: the detector caps the useful rate at ~6e10 absorbed n/s, and PF1B delivers 1.2e11.
  - BNCT epithermal: 2.5e-3 (MARGINAL).
- `survey_fast.py`: the NFS Geant4 event lists re-weighted per source.
  - What it scales: spectrum, intensity, TOF-window duty with wrap-around, LANSCE macropulses,
    prompt/delayed singles, DREAM live time, MM occupancy, and a best-throttle scan.
  - `--check` reproduces NFS exactly.
- **`survey/SOURCES.md`: the sources ledger.**
  - For every number: value, where it is used, the URL with the quote or table location, and a confidence
    code (V verified / S search summary / L literature / E estimate / R repo).
  - Open items per facility, and a "look up first" list for a paper.
  - Local PDFs of the key papers in `survey/refs/` (8.9 MB; the big ones were dropped, with their quotes
    kept in the ledger).
- The Back-n spectrum now uses the measured per-decade flux (IHEP 2024, NIM A 1060 169045): 3.6e-3, still
  DUTY.
- Results at 50 d, big plastics, E* ≤ 22 MeV:
  - pulsed white sources are duty-limited (EAR2 0.12, Back-n 3.6e-3);
  - **POTENTIAL: FRM II MEDAPP fission beam (2e-4 to 4.6e-3; reactor off) and Birmingham HF-ADNeF 30 mA
    ⁷Li(p,n) (2.5e-4 to 3.7e-3 with the cell at 2 m; operating)**;
  - MARGINAL: LANSCE WNR, D-D generators, Be(p,n) cyclotrons.

**In progress / where it stopped:** nothing running.

**Next steps:**
1. Geant4 (lxplus, branch `nfs`): forced-collision run of a fission-spectrum and a thick ⁷Li(p,n) beam on the
   NFS geometry, ~2e8 events. It gives singles per neutron below 3 MeV, which N4 cannot measure. Feed it to
   `survey_fast.py` (replace `M['ps']`).
2. Add a hall and a beam dump (room return), the Birmingham target shield and γ filter, and the MEDAPP γ beam.
3. Emails (not sent):
   - FRM II: restart date; MEDAPP access and space.
   - Birmingham: an unmoderated collimated port; protons after the d upgrade.
   - LANSCE: WNR flux below 1 MeV.
4. Site page: done (the neutron-facility dashboard, see the section above). A slide deck for the survey: not made.

**Gotchas / decisions:**
- The desktop's venv uses system numpy 1.26: every survey script aliases `np.trapezoid`. `nfs_reach.py` itself
  needs a wrapper to run (it does not alias).
- `figstyle.save(path)` writes `<path>.csv`: never give a figure the basename of a data table (it overwrote
  `fast_reach.csv` once; the figures are now `*_fig`).
- `survey_fast.py` needs `ganil_nfs/sim/sel*` and the LNL `L4_cosmic*` tables copied into `ganil_nfs/sim/sel/`
  (`fetch_sel.sh` copies them only if `lnl/sim/sel_v3` exists; fetched by hand this time). The full run takes
  ~25 min; `--only <keys>` merges a subset; `--figures` redraws.
- The "flat singles" bound is deliberately pessimistic (NFS average, from > 10 MeV neutrons). The 1 m
  generator/Li rows are unshielded optimistic bounds; the 2-2.5 m rows are the realistic ones.
- Inputs that are estimates: the WNR spectrum split, the Be(p,n) yield, the Birmingham 0° factor, and the
  spectrum shapes (per-decade stand-ins). See `SURVEY.md` §4.1.

**Key files:** `survey/SURVEY.md`, `survey/README.md`, `survey/out/{fast_reach,absorbed_reach,triage}.csv`,
`survey/out/{yield_vs_En,fast_reach_fig,absorbed_reach_fig}.png`.

## GANIL/NFS: Geant4 reach with beam backgrounds (forced-collision run) — updated 2026-10-19 (dylan-MS-7C84)

**Resume:** GANIL/NFS reach done incl. beam bkg (3.3e-3 bigP, ×2.2 short); next = cosmic veto + coincidence-window scan, then ask Dylan.

**Goal:** can fast neutrons at GANIL/NFS test the ATOMKI ⁴He X17 with the MX17 arms? Gate 2 of
`docs/PLAN_GANIL_NFS.md` plus a Geant4 reach with every background.

**Done (2026-10-19):**
- Fold (`ganil_nfs/nfs_fold.py`), Geant4 N1 X17 / N2 E1 IPC at 9 E_n / N3 analog beam, first reach
  (`ganil_nfs/sim/nfs_reach.py`), write-up `ganil_nfs/FEASIBILITY_SIM.md` §1–3.
- Option 2 (Dylan chose it): MX17_Full_Geant branch `nfs` 9d183c8 `--force-beam` (forced first collision,
  event weight ΣP, validated: track weight = 1−e^(−τ) to 3e-5) + `--roulette p1 p0`; submit_nfs.py
  `--reduce-in-job`. N4 campaign: 2×10⁸ forced events per hw (≈2.2 s of beam, 7.6× analog), done.
- New time-cluster beam reduction (`ganil_nfs/sim/lxplus/nfs_beam_reduce.py`, `nfs_beam_merge.py`;
  `nfs_pipe.sh breduce|bmerge`): half the single-arm hits are µs–s late; the old reduction glued them on.
  N3 re-reduced the same way: forced and analog rates agree within 3 %.
- Reach with accidentals (|Δt| < 5 ns) + correlated beam (direct / `--beam-fact`): big plastics
  3.3e-3 all E_n (×2.2 short of ATOMKI 1.5e-3), 0.031 below 2.75 MeV (×20); as built 8.5e-3 / 0.16.
  FEASIBILITY_SIM.md §4.
- Slides live: https://dylan-neff.web.cern.ch/notes/ganil-nfs-x17-feasibility.html (`ganil_nfs/deck/build_deck.py`).

**In progress / where it stopped:** nothing running. No condor jobs of this workstream left.

**Next steps:**
1. Cosmic veto (arm-to-arm TOF, as LNL `lnl_time.py`): cosmics dominate every bin in m_ee (θ 150–180°).
2. Scan the coincidence window (±2…10 ns) and cluster gap; accidentals scale with the window.
3. If the high-E_n route still matters: a second N4 batch with a different `--seed` (another ~20 CPU-h)
   to put the correlated term on more than 1–2 MC events per bin; or a θ×|y|×E_sum 3D fit as at LNL.
4. Update the site's `facilities/ganil-nfs.html` (dylan-cern-site pages/facilities/) with the headline.
5. Ask GANIL: current at 440 kHz (README §10 Q3). Ask Dylan whether X17/IPC(E*) constant is acceptable.

**Gotchas / decisions:**
- Brute force can't reach a day of beam (3e13 n). The forced run gives shapes/fractions; the correlated
  term in the X17 window is factorised (f_vertex × f_E_sum, pooled, independence assumed).
- Air first collisions are not forced (~3 % of legs). Weights max 20 (p0 = 0.05) → lumpy tails.
- Reduce memory: the old ill_pairs/seg reduce peaked ~8 GB for 160 MB files; the cluster reducer
  needs 0.6 GB for 1e6 events. Keep ≤ 4e5 forced events/job (1.6 kB/event ROOT in scratch).
- `nfs_fold.py` used to overwrite its full table with the figure CSV: full table is now `out/fold_table.csv`.
- Don't `pkill -f <pattern>` with a pattern that appears in your own command line (kills the shell).

**Key files & commands:**
- `ganil_nfs/FEASIBILITY_SIM.md` §4 — results; `ganil_nfs/README.md` — beam reference.
- `bash ganil_nfs/sim/fetch_sel.sh` — tables from EOS (`…/x17/nfs/sel/`, `…/nfs/sel_beam/`).
- `python ganil_nfs/sim/nfs_reach.py --beam none|N3c|N4 [--beam-fact] [--tag x]` → `ganil_nfs/out/reach*/`.
- `python ganil_nfs/deck/build_deck.py` then `add-note.py … --slug ganil-nfs-x17-feasibility --force --deploy`.
- lxplus: clone `…/work/git/x17_nfs/` (binary `bin/mx17_full_sim_nfs_9d183c8`), analysis scripts
  `…/x17_nfs/analysis/`, EOS `/eos/experiment/ntof/data/x17/nfs/{N1..N4,sel,sel_beam}`.

## Demokritos (Athens): ⁴He X17, proton route open, neutron beams closed — updated 2026-10-19 (dylan-MS-7C84)

**Resume:** proton route Geant4 done (35 d / 3.6 d); neutron beams closed. Next: S/B ≈ 1 % systematics (3D fit + pseudo-data), if Dylan returns to it.

**Goal:** can the MX17 apparatus test the ATOMKI ⁴He claim at the NCSR Demokritos tandem? Dylan's main interest was
the neutron beams on the n_TOF ³He capsule. That is now closed; the proton route, p + ³H on the lab's Ti-T, is the
open option ("we can return to the proton idea later").

**Done:**
- **Neutron beams on ³He: closed.**
  - Files: `demokritos/neutron/neutron_beam.py` → `out/neutron/`; write-up `demokritos/neutron/NEUTRON_BEAM.md`.
  - Deck `deck/build_neutron_deck.py`, live: https://dylan-neff.web.cern.ch/notes/demokritos-neutron-beam.html
  - At the lab's flux (10⁶ n/cm²/s at 1.7 cm): 504 ³He pairs/day/µA, half of n_TOF EAR2. 3σ takes 34 years with big
    plastics; 50 days would need 251 µA. Moderating gives ≤ 615 pairs/day.
  - Best-case sources (all tritium; thick Li; capsule 1 cm away) reach 50 days at 3–9 µA. But the production
    target's own pairs are then ×360–720 (p + ³H, the same ⁴He\*) or ×4,400 (⁷Li(p,γ)⁸Be) the capsule's, and the
    vertices can't be separated.
- **Proton route, Geant4 D1–D3 analysed.**
  - Files: `sim/demok_geant.py` → `out/geant/`, write-up `ESTIMATES.md` §6.
  - Days to 3σ at B_x(ATOMKI), 1 µA, θ × |y| fit, statistics only:
    - Cu 50 µm: 45 d as built / 3.4 d with big plastics;
    - **the lab's 1 mm Cu target moved +12 cm: 35 d / 3.6 d** (no thin target needed);
    - 1 mm Cu at the centre: 94 d / 7.5 d.
  - EPC is 1–15 % of the background; S/B 1–2 %.
  - The D2 70° bias was checked against `cu50_all`: OK above 80°, so the fits start at 80°.
  - Deck live: https://dylan-neff.web.cern.ch/notes/demokritos-x17-feasibility.html

**In progress / where it stopped:** nothing half-done. No jobs running.

**Next steps (proton route, only if Dylan returns to it):**
1. Systematics at S/B ≈ 1 %: the 3D fit (`lnl_nd`) and the impostor / pseudo-data tests (LNL §14–17), on the Cu 1 mm
   +12 cm and Cu 50 µm templates. This is the main risk.
2. Then:
   - the γ\* anisotropy of E1 capture (a stand-in);
   - the raw single-arm rate / DREAM dead time;
   - the site page `facilities/demokritos.html`.
3. Emails to Lagoyannis and Kokkoris/Vlastou (not sent). Ask:
   - the current at 0.9 MeV;
   - can the Ti-T on 1 mm Cu sit 12 cm downstream?

**Gotchas / decisions:**
- D3 (EPC) has 10⁷ γ: one MC event ≈ 40 pairs/day, and only 30–190 events are selected. The E_sum window is scanned
  per config, a mild look-elsewhere bias.
- Neutron bound inputs, each set generous to the neutrons:
  - σ(³H(p,n)) = 0.6 b (Brune 1999, cited, not tabulated);
  - thick-Li 10⁹ n/s/µA (Lee & Zhou 1999, rounded up);
  - the ⁸Be yield holds the direct capture flat above the last Zahnow point.
  - The days scaling from p + t Geant4 is ~×2 optimistic against the full ILL study.
- `ganil_nfs/` changes in the tree belong to another session.

**Key files & commands:**
- `demokritos/README.md` (read first); `ESTIMATES.md`, `GEANT_PREP.md`, `neutron/NEUTRON_BEAM.md`.
- `bash demokritos/sim/fetch_sel.sh`, then
  `LNL_SEL=lnl/sim/sel_v3 DEMOK_SEL=demokritos/sim/sel ~/PycharmProjects/nTof_x17/.venv/bin/python demokritos/sim/demok_geant.py`
- `~/PycharmProjects/nTof_x17/.venv/bin/python demokritos/neutron/neutron_beam.py`
- Decks: `deck/build_deck.py`, `deck/build_neutron_deck.py`, then `add-note.py <html> --slug <slug> --force --deploy`.
- MX17_Full_Geant branch `demokritos` (4bad297); lxplus worktree `…/work/git/x17_demok/`.

## Budget: what it takes to run again, at LNL — updated 2026-10-16 (dylan-MS-7C84)

**Resume:** live and taking comments. Next: fold collaborator comments and quotes into `budget/items.py`, rebuild, redeploy.

**Goal (Dylan, after the meeting budget discussion):** a complete budget for running the apparatus again (LNL as the case), as a
site page collaborators can comment on. Every component gets borrow or buy options, a priority, a cost, and "?" where a follow-up is
needed.

**Done:**
- The page is live: `dylan-neff.web.cern.ch/facilities/budget.html` (unlisted), linked from `facilities/index.html` and `lnl.html`.
  - Five views: apparatus map, list, charts, follow-ups and comments.
  - Scenarios: Lean €98k, **Self-sufficient €174k (the default)**, Upgrade €286k.
- Dylan's answers are in:
  - SiPM bias ~63 V, still needed even with FERS;
  - DREAM LV ~45 A (8 FEUs + TCM);
  - the N1081Bs and FIFOs were rented from CERN, so they are bought now;
  - the plastics and PMTs were lent by a colleague in Italy;
  - from CEA: the DAQ PC (confirmed) and one NIM bin;
  - premixed Ar/iC₄H₁₀ gas is bought;
  - the target chamber and Li targets stay at €?.
- Per-MM status (`MM_STATUS`), with June-bench efficiencies:
  - A (det3) good, 92.9 %;
  - B (det2) needs its drift fixed, 91.3 %;
  - C (det6) re-bulk, 57.8 %;
  - D (det7) re-bulk and the worst, 43.1 %; ~130 of 512 X channels were dead at n_TOF;
  - all four get new aluminised-mylar-only drift windows.
- Comments: a general comment, a suggested missing item, and 💬 on every item; the name is remembered in the browser.
  - They are POSTed to a Google Apps Script web app (`budget/feedback_apps_script.gs`), bound to the sheet "MX17 run budget —
    collaborator feedback (v2)" in Dylan's Drive, which appends rows to its "Comments" tab.
  - Endpoint: `FEEDBACK_ENDPOINT` in `items.py`. Verified live: GET works, and the validation and honeypot behave on POST.

**Next steps:**
1. Dylan posts one real test comment to confirm the full round trip, then deletes the row in the sheet.
2. As comments and quotes arrive: read the "Comments" tab (Drive `read_file_content` on the v2 sheet), update `items.py`, rebuild,
   copy to the site, redeploy. Mark a handled comment with `status` = done in the sheet.
3. Get quotes: M1 cards (CERN), the FEU cables, CAEN HV / N1081B / FIFOs, the plates (Nuvia/Epic), FERS.

**Gotchas / decisions:**
- The plates exclude HV and digitizer, which are separate items; the deck's €93k includes them.
- An Apps Script deployment needs the owner to authorise it once (Run `doGet` in the editor). Without that, "Anyone" access still
  returns 403. After editing the script, use Manage deployments → New version, so the URL stays the same.
- Testing the POST with curl needs `--data` without `-X POST` (curl must switch to GET on the 302, as a browser does).
- The selected options are stored in localStorage under `mx17-budget-sel2`, so the earlier "lean" picks reset.
- Superseded: feedback sheet v1 (empty, private); Dylan can delete it. Sheet editing as the feedback channel was dropped at Dylan's
  request.
- The site repo's branch is `master`, not `main`.
- The Apps Script is shared with the detector-spec page (`nTof_x17/docs/detector_spec/`): `page: "detector"` goes to
  a "Detector" tab. Redeployed 2026-10-16 (same URL); the budget GET is unchanged.

**Key files & commands:**
- `budget/items.py` — all the data (items, options, presets, MM_STATUS, endpoint); `budget/README.md` — how to update.
- `python3 budget/build_budget.py && cp budget/out/budget.html ~/PycharmProjects/dylan-cern-site/pages/facilities/budget.html`, then
  in the site repo `python3 scripts/build.py`, commit, `bash scripts/deploy-eos.sh`.
- Local test with a mock backend: `BUDGET_FEEDBACK_ENDPOINT=http://127.0.0.1:8765/mock python3 budget/build_budget.py`.

## LNL: one closing slide for the n_TOF talk (§18) — updated 2026-10-14 (dylan-MS-7C84)

**Resume:** the figures and the draft slide are done and deployed. Dylan will build the real slide himself.

**Goal (Dylan):** one slide, "Possible measurement at LNL", to end the 15 Oct n_TOF talk. It should cover:
- ⁷Li + p, an exact ATOMKI re-measurement;
- X17 per day in acceptance and the days to the ATOMKI sensitivity, for the n_TOF stack and for the big plastics;
- the trigger-acceptance factor and the price;
- scattering and calorimetry as the open studies.

Most of all he wanted the figures and scripts, so he can regenerate them.

**Done:**
- `lnl/talk/lnl_summary_figs.py` → `lnl/out/talk/`:
  - figures `x17_per_day`, `significance_days` and `lnl_summary`, each as png, pdf and csv;
  - `numbers.json`.
  - All numbers are read from `reach_geant.csv` (`days_3d`, `S3d_per_day`), `acceptance_geant.csv` (`pair_tag`) and `trigger_scint/costs.py`.
- `lnl/deck/summary_slide.py`: the slide `lnl-summary` (deck slide 3, after the pitch cover). It uses the same `numbers()`.
- Headline, 1 µA:
  - X17/day: 17 → 135 (×7.8);
  - 3σ at R(ATOMKI): 17.0 → 1.00 d;
  - pair trigger: 3.3 → 23.2 % (×7.1);
  - plates: €93k in polystyrene, ~€121k with the SiPM readout.
- FEASIBILITY_SIM §18 and the README "read this first" block are updated.
- Deck deployed: site commit 59b6907, with only the note file rsynced. The site repo still has the other session's
  uncommitted work, which was left untouched.

**Next steps:** Dylan pastes the figures into the talk. Rerun the script if `reach_geant.csv` changes.

**Gotchas:**
- The significance curve uses Z ∝ √t. Past ~a week this is optimistic unless the wider fit is used (§17.3).
- "X17 in acceptance" means inside the 3D fit after MM 15° + TOF, not just triggered.

**Key files:** `lnl/talk/lnl_summary_figs.py`, `lnl/deck/summary_slide.py`, `lnl/out/talk/`.

## LNL: analysis end to end on pseudo-data (§17) — updated 2026-10-14 (dylan-MS-7C84)

**Resume:** §17 and its 5 slides are done, committed and deployed; next: review slides, optionally write §17.4 (controls).

**Goal (Dylan):** a full step-by-step analysis on simulated data "as if experimental, without perfect knowledge of the
background", plus a scan of X17 couplings, for the 15 Oct talk.

**Done:**
- `lnl/sim/lnl_pseudo.py` (→ `lnl/out/pseudo/`): walkthrough (blind, predict, unblind, full fit) and toy scans. Variants:
  reference (1, 7, 30 d), MC halves (7 d), and `--widened-only` (the fit also floats S_θE and S_m; 7 and 30 d, 500 toys).
- `lnl_nd.fisher_nd(..., templates=True)` returns μ, the parameter rows g and the priors. Default path unchanged.
- `lnl/deck/pseudo_slides.py`: five slides after the impostor ones; `price_slide` added to `pitch_slides.py` (reads
  `trigger_scint/costs.py`). The pitch block is now 19 slides. Deck rebuilt OK (17.0 d / 1.00 d headline unchanged).
- FEASIBILITY_SIM §17: the previous session's usage ran out mid-way, so its §17.3 table was from an older run. This
  session rewrote it from `scan.csv`, `scan_widened.csv` and `walk_summary.json` and added the wider-fit result.

**In progress / where it stopped:**
- §17.4 ("validate the width of the wider fit on the controls") is referred to but not written. No code for it.
- Deployed 2026-10-14 13:04: only `notes/lnl-x17-feasibility.html` was rsynced to EOS (the site repo had another session's
  uncommitted `mx17-feedback-and-ions`, hub/index and sw.js, so no full `deploy-eos.sh`). Redeploy decks liberally (CLAUDE.md).

**Next steps:**
1. Dylan: look at the new slides (pseudo block and price) in `lnl/out/lnl-x17-feasibility.html`.
2. Optional: §17.4, a realistic wider fit (not spanning the truth exactly); a bigger template MC.

**Gotchas:**
- Run with `LNL_SEL=$PWD/lnl/sim/sel_v3` (gitignored, fetch with `lnl/sim/fetch_sel.sh`) and the nTof_x17 venv python
  (`.venv/bin/python` on Linux); system python has no pandas.
- The wider fit is idealised: it contains exactly the structure the truth has, so its good coverage is an upper bound.
- The walkthrough seed 20261015 was not chosen; r̂ was 0.87, not a lucky draw.

**Key files:** `lnl/sim/lnl_pseudo.py`, `lnl/deck/pseudo_slides.py`, `lnl/out/pseudo/`, `lnl/FEASIBILITY_SIM.md` §17.

## LNL: 2D views of the 3D fit and the impostor test, for the 15 Oct talk — updated 2026-10-14 (dylan-MS-7C84)

**Resume:** three pitch slides (9–11) are in the deck. Dylan: review them before the talk.

**Goal (Dylan):** show the θ × |y| × E_sum fit as 2D plots, raw counts as well as S/B. Answer "how do you know your excess
isn't poorly modelled background?", and say why LNL can work where n_TOF did not.

**Done:**
- New `lnl/sim/lnl_nd_maps.py` → `lnl/out/nd/maps/{maps,proj,bias}.csv` (FEASIBILITY_SIM §16). It uses the reference
  fit's event list.
  - The **impostor** is a background error that copies the X17 angle spectrum exactly. Each X17 event takes |y| and
    E_sum from a background event at the same angle. A: acceptance-type (all E_sum). B: 18 MeV-only.
  - The angle-only fit reads it as 100 % of an X17. The 3D fit reads 13 % (A) or 24 % (B), ~1–2σ in a week against 7.5σ
    for a real X17, with χ² ≈ 20 left over (big plastics).
- `lnl_nd.fisher_nd(delta=(v, w))` returns `b` and `dd` for the linear bias. The default path is unchanged: the deck
  still quotes 1.00 / 17.0 d.
- `lnl/deck/maps_slides.py`: slides `pitch-2d`, `pitch-impostor`, `pitch-impostor-2d`, called from `pitch_slides`
  after "S/B". The pitch block is now slides 2–15.

**Next steps:**
1. Dylan: review slides 9–11 (wording of the n_TOF contrast in the Details of slide 11).
2. Earlier list still open: confirm the SiPM count, LNL beam-line drawings → Geant4, bench-test a 5 cm plate.
3. Optional: run the impostor at 1 and 30 days (in `bias.csv`), or with a Poisson pseudo-data map, if a "what you would
   see" figure is wanted.

**Gotchas:**
- The impostor is defined against the X17 at R(ATOMKI); the bias is linear, so it scales.
- Rendering slides for checking: headless Chrome on a copy of the deck HTML with a CSS override that shows one
  `.frame` and removes the scale transform.

**Key files:** `lnl/sim/lnl_nd_maps.py`, `lnl/deck/maps_slides.py`, `lnl/out/nd/maps/`, `lnl/FEASIBILITY_SIM.md` §16.

## LNL pitch slides, 3D-fit reference, scattering scan — updated 2026-10-13 (dylan-MS-7C84)

**Resume:** pitch slides live for the 15 Oct talk; next: confirm SiPM count (160/320), Geant4 with the real LNL beam line.

**Goal (Dylan):** pitch slides for the 15 Oct talk in the LNL deck. They cover:
- the case;
- LNL against n_TOF;
- issues and unknowns, especially beam-pipe scattering smearing the bump;
- S/B as the real limit, and what to study;
- n_TOF against the big-plastic setup, with a price;
- DAQ options for the plates and the SiPM walls.

**Done:**
- `lnl/deck/pitch_slides.py`, 11 slides inserted after the cover (slides 2–12); the rest of the deck is backup:
  - pitch, why, plan, vs n_TOF, lessons, setup (price tag ≈ €93–136k from trigger_scint/costs.py);
  - S/B, smearing, studies, unknowns, DAQ.
  - The run plan reads `reach_geant.csv` `days_3d`. Setup and the 441 keV calibration are 1-day allowances, not computed.
- `plastics_scatter.config_slide(..., panels_only=True)` reuses the to-scale drawings.
- **New result** (`lnl/sim/lnl_smear_nd.py` → `out/nd/smear_scan.csv`, FEASIBILITY_SIM §15):
  - Scaling each event's reco−truth residual by f, the 3D fit goes 1.0 → 2.5 → 6.8 → 31 d at
    σ68 4.5 / 9 / 14 / 27°; m_ee alone 1.7 → 7.7 → 28 → 284 d.
  - With the shape free, the wall is the design driver; the §10 counting estimate (×1.5 at 14.5°) was optimistic.
  - Cone rule: accepted leptons fly at ≥ 48.6° to the beam axis, so thick material is harmless inside r < 1.1·|z|.
- Deck rebuilt and deployed: site commit e3c024e. Only `notes/lnl-x17-feasibility.html` was rsynced to EOS, because another
  session had uncommitted site work (same-chamber-pairs, mx17-feedback-and-ions, mx17-response-chain), which was left
  untouched. The next full `deploy-eos.sh` will also push whatever that session has committed by then.

**Next steps:**
1. Dylan: review the n_TOF comparison table and the "lessons" slide before Thursday.
2. Confirm SiPMs per bar end (160 or 320 channels); update `pitch_slides.daq_slide` if 320.
3. Ask LNL for the beam-line and chamber drawings; run Geant4 (L5-type) with them, and a no-wall run.
4. Bench-test a 5 cm plate (response and timing).

**Gotchas:**
- **The SiPM channel count is open.** Dylan said 80 per wall / 320 in all; trigger_scint assumed 1 SiPM per bar end
  (160). The DAQ slide shows both. Confirm.
- The n_TOF column of the comparison table cites nTof_x17 STATUS/OCTOBER/IPC_MISSING as of 2026-10-12. "No X17 result
  yet" is the analysis status, not a final verdict.
- `lnl_smear_nd.py` monkeypatches `lnl_nd.kvary`. Cosmics (no truth angle) are not smeared.

**Key files:** `lnl/deck/pitch_slides.py`, `lnl/sim/lnl_smear_nd.py`, `lnl/out/nd/smear_scan.csv`, `lnl/FEASIBILITY_SIM.md` §15.

### Earlier the same day: the 3D fit is the reference in `reach_geant.csv` (§14.5)

Still open from it: the 441 keV run and the mass scan (look-elsewhere) in `lnl_nd.py`; a bench test of a 5 cm plate.

**Goal (Dylan):** deploy the §14 deck, then make the θ×|y|×E_sum fit the reference in `lnl_geant.py`.

**Done:**
- **Site deployed** (site 6779af0): the deck with slides 25–27, and `facilities/lnl.html` (1.0 / 17 d, a "Fit in three
  variables" paragraph). Dylan's uncommitted `mx17-response-chain` edits were stashed for the deploy and restored,
  still uncommitted.
- **`lnl_geant.py`:** `add_nd()` writes `days_3d`, `S3d_per_day`, `B3d_per_day` and `esum_3d` into
  `reach_geant.csv`. They are on the REF_LEVEL rows of as built and big plastics, for every scenario, current and
  mass. `summary.json` gets a `reference` block. `--nd` recomputes only these columns on the existing CSV.
- **`lnl_nd.py`:** `collect()` takes `mx` (signal mass) and `live`. New `reference_days()`, `REF_*` constants and
  `load_windows()`.
- **The ATOMKI 2016 anomaly row reproduces §14.3:** 1.00 d (big plastics) and 17.0 d (as built). The old columns are
  byte-identical (checked with pandas). Write-up: `FEASIBILITY_SIM.md` §14.5; README "read this first".

**Not done:**
- The deck's "Statistics alone" reach slide (11) and `lnl_week.py` still read the old counting / ideal-energy
  columns. The cover already quotes the 3D numbers. Switching slide 11 to `days_3d` (it is within 6–25 %) is an
  optional next step.

**Gotchas:**
- Run with `LNL_SEL=<absolute path>/lnl/sim/sel_v3` and BLAS threads capped. A relative `LNL_SEL` breaks if you `cd`.
- `lnl_nd` imports `lnl_calo`, which monkeypatches `lnl_geant._load` at import. `add_nd` imports it lazily, at the
  end of `main()`, and `reference_days()` resets the response to 'ideal' afterwards.
- The `reach_geant.csv` base columns are still from the 2026-10-08 run on the old `sel/` tables. `--nd` did not
  rerun them.

**Key files:** `lnl/sim/lnl_geant.py` (`add_nd`, `print_reference`), `lnl/sim/lnl_nd.py` (`reference_days`),
`lnl/out/geant/{reach_geant.csv,summary.json}`.

## Facilities 3D viewers: label stacking fix — updated 2026-10-13 (dylan-MS-7C84)

**Resume:** done and confirmed working by Dylan; nothing further unless a viewer is added (reuse `dropLabels`).

**Goal:** labels in the facilities 3D viewers stacked up on every view/tab change.

**Done:**
- Cause: three.js CSS2DObject removes its DOM element only when removed directly from its parent; labels sit inside
  the `world`/`events` groups, so `scene.remove(group)` leaked them. Added `dropLabels(group)` before each
  `scene.remove` in `ill/viz/ill_beams_3d.html` and `lnl/viz/lnl_setup_3d.html` (pushed to main) and the site copies
  `facilities/` + `pages/facilities/` in dylan-cern-site (commit 416d546, pushed). Confirmed working by Dylan.
- `lnl-run-animation.html` uses canvases, no change needed.

**Gotchas:** any new viewer with CSS2D labels in a rebuilt group needs the same helper. dylan-cern-site had
unrelated uncommitted edits (`notes/mx17-response-chain.html`, `sw.js`) that were left alone.

## LNL §14: single-arm trigger, realistic calorimetry, 3D fit — updated 2026-10-12 (dylan-MS-7C84)

**Resume:** make the θ×|y|×E_sum fit the reference in `lnl_geant.py`.

**Site deployed 2026-10-13** (site commit 6779af0): the deck with slides 25–27 is live at `notes/lnl-x17-feasibility.html`.
`facilities/lnl.html` now quotes 1.0 d / 17 d and has a "Fit in three variables" paragraph with a table. The §13
pair-mass paragraph is marked "ideal Geant4 energies". The "site NOT deployed" step below is done.

**Goal (Dylan):**
1. Design for taking all single-arm triggers, with a prescale always available.
2. Realistic calorimetry from what n_TOF measured. Is more n_TOF analysis needed?
3. Do the energy variables give a 2D/3D fit with more discovery power, and robustness against an
   imprecise background spectrum?

**Done** (`lnl/FEASIBILITY_SIM.md` §14, §0 update, README "read this first"; deck slides 25–27 "Trigger",
"Calorimetry", "2D fit"; the cover, record and closing now quote the 3D numbers):
- **sel_v3 re-merge.** `lnl_merge.py` now keeps per-arm `E_sipm_a`, `E_plast_a`, `E_ls_a` (and `sg_E_*`).
  44 condor merges went to `$E/sel_v3` (L1–L4, L7). Local copy: main checkout `lnl/sim/sel_v3`, symlinked in
  the worktree. Run with `LNL_SEL=lnl/sim/sel_v3`.
- **Trigger** (`lnl/sim/lnl_trigger.py` → `out/trigger/`):
  - logic: PAIR (≥ 2 legs) never prescaled; SINGLE (≥ 1 leg) prescaled 1/P; a clock trigger;
  - P = 1 up to 2–4 µA, 91–98 % live;
  - cosmic MIPs give each arm's gain to ~1 %/h even at P = 10.
- **Calorimetry** (`lnl/sim/lnl_calo.py` → `out/calo/`): a per-layer response anchored on n_TOF C1/C4 and
  the scint-stack per-cell maps. The face term is 4–5 % (arm B 9.5 %), found this session. The per-arm gain
  nuisance is in `lnl_syst.py` (`PRIOR_G`, `gain_var`). The E_sum window is re-optimised per response.
  - Big plastics: 0.83 → 1.4 d (calibrated), 2.4 d (n_TOF-quality), 5 d (poor plates).
  - As built: 8 → 35 d (liquid repaired), 190 d (liquid as at n_TOF), 490 d (no liquid). The floor is
    ~3 weeks even with a perfect liquid (`ls_scan.csv`).
  - Gains cost ≤ 15–25 % even at σ_g = 10–20 %.
- **N-D fits** (`lnl/sim/lnl_nd.py` → `out/nd/`): an event-level Fisher in which the structure (Gaussian
  process) is defined on the events in θ, m_ee, (θ, |y|) and (θ, E_sum), so that every analysis sees the
  same background error.
  - Calibrated response, θ × |y| × E_sum: **1.0 d big plastics, 17 d as built**. m_ee alone gives 1.7 and
    41 d.
  - Under the worst structure (5 %, ℓ/2, in m_ee): 3D 1.2 / 21 d against m_ee alone 3.1 / 529 d.
  - The 2D/3D fits are stable between MC halves (≲ 10 %); the angle-only fits swing ×2–3.
- **n_TOF question answered:** no more n_TOF analysis is needed. The open numbers need bench tests: the
  5 cm plate response, and a repairable liquid. An optional cheap check is to split the 2 cm bar's 19 %
  MIP width into photostatistics and path terms.

**In progress / where it stopped:**
- Everything is committed and pushed to `main`. **The site is NOT deployed:** this session (a worktree) could not
  run git in dylan-cern-site, and deploying from a stale checkout regressed a note before. To do:
  `cd ~/PycharmProjects/dylan-cern-site && git pull --ff-only && python scripts/add-note.py
  <x17_facility_search>/lnl/out/lnl-x17-feasibility.html --slug lnl-x17-feasibility --force --deploy`.
  Also hand-edit `pages/facilities/lnl.html` (it still quotes 0.83 / 8.0 d), then commit the site.

**Next steps** (FEASIBILITY_SIM §14.4):
0. Site deploy (above).
1. Bench test of a 5 cm plate.
2. Decide on as built: a repaired liquid gives ~3 weeks at best.
3. Make the 3D fit the reference in `lnl_geant.py`, and add the 441 keV run and the mass scan to
   `lnl_nd.py`.
4. More as-built IPC MC.
5. Fluorine singles on LiF (ask).

**Gotchas:**
- **Cap BLAS threads** (`OMP_NUM_THREADS=4` etc.) when running two `lnl_nd.py` in parallel. Uncapped,
  the load hit 40 on 16 cores and each fit went from ~2 s to minutes.
- **`pkill -f <pattern>` kills your own shell** if the pattern appears in the command line. Use
  `ps -eo pid,args | grep "[l]nl_nd"`.
- **Re-rsync with `--checksum`.** An rsync started before a merge job finished left a truncated npz
  (BadZipFile).
- In the as-built "LS off" variant of `lnl_geant`, E1/E2 still contained the liquid; only Esum dropped
  it. `lnl_calo` does it consistently.
- `lnl_nd.py` reads the per-response E_sum windows from `out/calo/resolution.csv`, so run `lnl_calo.py`
  first.

**Key files:** `lnl/sim/lnl_{trigger,calo,nd}.py`, `lnl/sim/lnl_syst.py` (gain nuisance),
`lnl/sim/lxplus/lnl_merge.py`, `lnl/deck/calo_slides.py`, `lnl/out/{trigger,calo,nd}/`.

## LNL §13: L7 IPC statistics, γ* anisotropy, event mixing, the pair-mass fit — 2026-10-12 (dylan-MS-7C84)

**Goal (Dylan):**
- sync the laptop;
- do the four next steps of §12;
- add a slide explaining the |y| cut: how it correlates with the background, where the statistics go,
  and whether it is offline.

**Done:**
- **Laptop sync.**
  - Merged the unpushed dylan-Yoga branch `worktree-lnl-slides-13-16` ("Configs" and "One week" slides,
    `lnl_week.py`; its study became §11, so the systematics study is §12).
  - Committed Yoga's newer `mx17-detector-paper-status` note (10-10) to the site. My earlier deploy had
    regressed it; it is restored and deployed.
  - Yoga's site checkout was reset to master; its old diff is saved in `~/site-uncommitted-backup-2026-10-12.patch`
    on Yoga.
  - Both repos are pulled on Yoga.
- **L7 IPC samples** (`--ipc-min-open 70`, MX17_Full_Geant `lnl` bc4cd6c, pushed). 172 condor jobs, ~0.9 TB in
  `$E/L7/`, merged to `$E/sel/L7_*`. They agree with L2 (§13.1). The merge now keeps the truth momenta
  (`lnl_merge.py`; `lnl_pipe.sh` takes `SEL=` for re-merges into `$E/sel_v2/`).
- **γ* anisotropy** a₁ ≈ 1.0 (Zahnow 0°/150°) and a₂ = 0.36 (Hayes et al. 2021): P₁ cancels, P₂ reshapes
  the IPC by +3 to +10 %. They are fit nuisances.
- **Event mixing** (`lnl_mixing.py`): singles mixing gets the local acceptance structure to 1–2 %, but the
  tilt is wrong. A single-arm trigger is needed.
- **The pair mass** m_ee = W√((1 − y²)(1 − cos θ)/2) as the fitted variable. Robust result (2 % structure
  + in-run controls): **0.83 d big plastics, 8.0 d as built**. The θ fit with |y| < 0.3 gives 1.2 / 17 d.
- **Slides** 18–24: new "Why |y|" (S/B map with the iso-mass line, |y| in the window, the cut scan;
  offline), "Mass fit" and "Checks"; ladder with m_ee columns. The cover and record slides now quote m_ee.
- **Animation:** angle / angle |y| < 0.3 / pair mass views (`viz/export_anim_data.py`).

**Next steps:** `FEASIBILITY_SIM.md` §13.6:
1. a per-arm gain nuisance;
2. m_ee as the reference in `lnl_geant.py`;
3. re-time L2 E1 or retire L2 for the IPC;
4. a mass scan with the look-elsewhere effect;
5. ask whether the DAQ can take a prescaled single-arm trigger.

**Gotchas:**
- `lnl_syst.py` needs `LNL_SEL` pointing at a directory with `sel/` overlaid by `sel_v2/`; locally that is
  `lnl/sim/sel_all` (symlinks; rebuild with a loop over both dirs).
- The L2 E1 tables have no arm times, so TOF never applied to them.
- `lnl_geant.kde_hist` drops negative weights. Use `lnl_syst.kde` for signed weights.
- `ssh` inside a `while read` loop eats stdin. Use `ssh -n`.

**Key files:** `lnl/sim/lnl_syst.py`, `lnl/sim/lnl_mixing.py`, `lnl/deck/syst_slides.py`,
`lnl/viz/export_anim_data.py`, `lnl/FEASIBILITY_SIM.md` §13.

## LNL §12: is the significance real? Shape systematics, |y| cut, controls — 2026-10-12 (dylan-MS-7C84)

**Goal (Dylan):** the claimed significance sits on a peak you can't see by eye. Was the background assumed
known perfectly? Are ATOMKI's peaks raw data? Do they have less scattering? Do all four follow-ups and
put them in the slides.

**Done** (write-up `lnl/FEASIBILITY_SIM.md` §12, a new §0 preamble, README "read this first"):
- `lnl/sim/lnl_syst.py` → `lnl/out/syst/`. Local, about 10 s, from the `sim/sel` tables.
  1. **ATOMKI at truth level.** Their Fig. 4 was digitised: +26/35/21 % at 135/145/155°, i.e. S/B ≈ 0.3.
     - The data are acceptance-corrected and the IPC is a fitted simulation; their scattering is like ours.
     - Their |y| ≤ 0.5 cut gives ×2 in S/B and the 23 % E1 share ×1.7.
     - With their cuts and mix, our generator needs R ≈ 1.2×10⁻⁵ to match their figure.
  2. **Symmetric cut** |y| = |E₁−E₂|/(E₁+E₂) from the arm energies. At |y| < 0.3 it keeps 69 % of the
     X17 and 42 % of the background, so S/B goes 7 → 18 %.
  3. **Fisher fit with nuisances.** Each row adds freedom:
     - M1/E1/γ₁ normalisations free;
     - resolution ±10 %, E scale ±2 %;
     - an acceptance cubic;
     - Gaussian-process "unknown structure" δ (ℓ = 10°).
  4. **Controls.** In-run: asymmetric pairs and the γ₁ side band, sharing the structure (δ/2 or 1 %
     transfer, ±5 % category norm). Also a 441 keV run.
- Results:
  - **all pairs with 2 % structure:** big plastics 1.2 → 26 d, as built 16 d → 1500 d;
  - **|y| < 0.3 + in-run controls:** big plastics 1.1 d, as built ~20 d.
- **Deck** (`lnl/deck/syst_slides.py`, slides 17–20: ATOMKI bump, Symmetric pairs, Systematics, Controls).
  - The cover, reach, budget, scatter-stack, record and closing slides were reworded to the robust numbers.
  - Record: R₃σ(30 d) = 3/Z₃₀ × R_ATOMKI.
  - The deck is rebuilt and **deployed**: notes/lnl-x17-feasibility.html, plus a new "Is the significance
    real?" section in facilities/lnl.html and the facilities index verdict. Site commit 217ee59 is on
    `master`.
  - Local checkouts of both repos need `git pull --ff-only`. The work was done in worktrees.

**Next steps:**
1. **L2 IPC ×20** on lxplus (M1/E1 18.15 and 17.64, as built and bigP). As built has only 12 M1
   events in 130–160° at |y| < 0.3, so the as-built robust number is indicative.
2. An event-mixing acceptance check in the Geant4 tables (target ≲ 2 % in θ).
3. A Zhang–Miller IPC as an alternative template: its difference from Born measures δ.
4. Put |y| < 0.3 in `lnl_geant.py`'s reference selection and in `viz/lnl_run_animation.html`. The
   animation still shows the statistics-only all-pairs days (15.4 / 1.18 d).

**Gotchas:**
- Priors on a polynomial or on the scales never cap Z, because the signal-free bins pin them. Only
  peak-scale structure (the GP) gives a floor. ℓ = 5° is the dangerous "edge-like" case for all pairs.
- `lnl_syst.py` imports `lnl_geant` and needs `lnl/sim/sel` (`sim/fetch_sel.sh`).
- The dylan-Yoga site checkout may still hold the uncommitted "Configs" / "One week" deck edits. This
  rebuild of `lnl-x17-feasibility` does not contain them. Merge by hand if they are wanted.

**Key files:** `lnl/sim/lnl_syst.py`, `lnl/out/syst/`, `lnl/deck/syst_slides.py`, `lnl/FEASIBILITY_SIM.md` §12.

## ILL §14: ³He(n,γ) background + single-arm trigger — 2026-10-08 (dylan-MS-7C84)

**Goal:** the two loose ends of §13. Why G (³He(n,γ) fakes) was 143/cycle in the CFRP fit and 0 in the
tube fits. And what a single-arm trigger would cost and record (Dylan's open question: the unbiased
0–180° spectrum).

**Done** (write-up `ill/FEASIBILITY_SIM.md` §14; README "read this first" updated):
- **G resolved:** it is one C1g MC event, at a 40° chord with Esum 13.07, outside the 60–180° window.
  It passes the segment + collinearity cuts in 9 % of rng draws. The draws depend on the variant
  because one rng is shared across tables. Effect ≤ 1 %. Two-arm ³He(n,γ) < ~1000/cycle at 1.9e10
  (90 % CL, before segments). `sim/lxplus/gdiag.py`.
- **Single-arm trigger** (`sim/lxplus/single_arm.py`, condor 4406828; outputs in
  `sim/analysis_v3/single_arm/sa_*.csv`):
  - The trigger is a leg plus E_arm > T, ORed with the two-arm trigger.
  - At T = 10 MeV it costs ≤ 1 % on the reach at 6e10 with the tube (2 % for CFRP).
  - At T = 0 the rate is 57–230 kHz, so a bare leg trigger is impossible. At T = 8 it costs ×1.07 (tube)
    or ×1.6 (CFRP).
  - Same-arm IPC is ~10× the two-arm IPC (M1 8.5e5 / E0 8e4 per cycle at T = 10), all below 60°.
    X17 ≈ 0 in one arm.
- **³He(n,γ) same-arm fakes** (`sim/lxplus/he3ng_samearm.py` on the C1g HitTree, condor 4406831; parts
  in `$E/analysis/he3ng_samearm/`):
  - Two tracks ≥ 5 mm apart: 9.0e5 (T = 10) and 3.4e5 (T = 13) per cycle, about 1:1 with the
    same-arm IPC.
  - About 45 % are conversions or Compton electrons in the Al end cap. C1g uses the as-is geometry.
- **`conservative.py --ipc-known`** (fixes M1/E0 in the Fisher fit; condor 4406830 →
  `cons/walls_ipck_*_e14.csv`): **13–17 % better reach** at most. Tube + mylar 5.3e-3 → 4.6e-3
  (×3.2 → ×2.8 from ⁸Be).
- `ill/single_arm_trigger.py` → `ill/out/single_arm/{trigger_vs_T,theta_spectra,samearm_fakes}.png`
  plus `live.csv` and `yields.csv`.

**Not done:**
- Deck slides for §14; the deck and site are unchanged.
- Nothing is committed.

**Next steps:**
1. Rerun C1g with the CFRP cap + tube + Be 0.25, or run `--gamma-lines 20.578:1 --target cell` on the
   `lnl` branch (≥ 1e7 γ), to get the design's fake/IPC ratio. The as-is Al end cap dominates
   today's fakes.
2. A two-track vertex study: the fakes against the S1 same-arm IPC.
3. (ask) Can the n_TOF trigger form a per-arm analogue energy sum (SiPM + plastic + LS) at ~10 MeV?
4. If Dylan wants it, one deck slide "Single-arm trigger" after "Window & flight tube", then republish.

**Gotchas:**
- `single_arm.py`'s "two-arm" reference has no MM segment, occupancy or live-time cuts. Compare it
  only with the same-arm numbers from the same script, not with the fit's IPC counts.
- The neutron single-arm rates at T ≥ 10 rest on a few biased C1w events; "0" means < 1 MC event.
- The same-arm "two tracks" cut is truth-based: first gap hits of the two leptons (IPC), or of the two
  most energetic tracks (γ), ≥ 5 mm apart. It is not a reconstruction.
## LNL animated run page — updated 2026-10-10 (dylan-Yoga)

**Resume:** the animation is live at facilities/lnl-run-animation.html; pull both local checkouts, commit the pending deck edits.

**Goal:** (Dylan) try an animated page for the LNL study (beam, target, reactions, e⁺e⁻ through the arms), and put it on the site.

**Done:**
- `lnl/viz/lnl_run_animation.html`: standalone page with three linked canvases.
  - Beam line: a schematic, not to scale.
  - Event display: a 2D toy. Its acceptance is not the Geant4 one.
  - Opening-angle histogram: real data, Poisson-sampled from `out/geant/figures/geant_theta.csv`.
  - 3σ day from S/√B in the best window: 15.4 d as built and 1.18 d with big plastics (`summary.json`: 15.5 / 1.2).
- **Live:** `dylan-neff.web.cern.ch/facilities/lnl-run-animation.html`, linked from `facilities/lnl.html` (a new board-cta).
  - Deployed by rsyncing those two files only.
  - Site commit 9212f60 is merged into dylan-cern-site `master` and pushed.
- Also a private claude.ai artifact (same page): https://claude.ai/artifact/Dm1CXzANyeRnYjrQsfUX25

**Next steps:**
1. On dylan-Yoga, `git pull --ff-only` in both `x17_facility_search` and `dylan-cern-site`. The worktree session could not touch those checkouts.
2. Commit the pending site deck edits (see Gotchas), then run a normal `deploy-eos.sh`.
3. Optional: animate the energy sum, or add the 0.8 / 1.225 MeV off-resonance settings.

**Gotchas:**
- The dylan-Yoga site checkout had uncommitted, newer deck edits: the `lnl-x17-feasibility` note, with "Configs" and "One week" slides, plus `mx17-detector-paper-status`.
  - A full `deploy-eos.sh` from a clean clone would have overwritten them, so only the two files were pushed.
  - Commit those edits before the next full deploy.
- The θ spectra are inlined in the page. Re-export them by hand if `geant_theta.csv` changes.

**Key files:** `lnl/viz/lnl_run_animation.html`; site `pages/facilities/lnl-run-animation.html`, `pages/facilities/lnl.html`.
## LNL deck: slide 13 to one placement, slide 16 to one week with the significance spelled out — 2026-10-09 (dylan-Yoga)

**Resume:** read `lnl/FEASIBILITY_SIM.md` §11.

**Goal:** (Dylan)
- Slide 13: drop the no-SiPM-wall and closer placements. Show only the plastics where the bars are
  now, with a line at the optimum.
- Slide 16: three days did not look convincing with that smearing. How is the significance
  computed? Redo it per week so the smeared bump shows.

**Done:**
- Slide 13 ("Plastic size"): only R = 41 cm, with the SiPM wall kept for the TOF. The optimum line
  is at 77.5 cm (1.19 d); the curve is within 10 % of it from ~65 cm. Other placements are dropped
  from the slide; their rows stay in `days_vs_size.csv`.
- `lnl/sim/lnl_week.py` → `out/scatter/week.csv`, `week_z.csv`, `figures/scatter_week.png`.
  - One week of pseudo-data at 1 µA, measured angle, plus the excess over the IPC.
  - Z against time for three reach methods, and with an IPC shape systematic.
- Slide 16 ("One week") replaces the per-day stacked plots. The answer to "how":
  - The 1.2 d is Asimov counting, S/√B, with the IPC known exactly.
  - The template fit with one IPC norm free: 1.6 d. With M1/E1/γ₁ free: 3.7 d.
  - **S/B ≈ 7 %, so ε = 2 % on the IPC shape caps Z at 3.5σ.**
- `FEASIBILITY_SIM.md` §11, §8 item 9; README read-first and file map. Deck rebuilt and republished.
- Follow-up (Dylan): a new slide 13 ("Configs") draws n_TOF as built (2× 20×30 cm bars) against the
  77.5 cm plates. It is to scale, from the SimConfig constants: a view along the beam and one arm
  face-on. Every later slide moved up by one: plastic size is now 14, scattering 16, one week 17.
  Confirmed with Dylan that the SiPM wall stays (it gives the TOF) and the big plates replace the
  bars at ~41 cm.

**Next steps:**
1. Quantify the IPC shape systematic: what the sidebands, E_sum slices and off-resonance points
   constrain. Also the M1–E1 interference generator (§8 item 4).
2. The look-elsewhere effect for a mass scan (not in any number yet).

**Gotchas:**
- Headless Chrome screenshots of the deck come out blank via `#anchor`. Copy the HTML with
  `.frame:not(:has(#<id>)){display:none}` injected, then screenshot that copy.

**Key files:** `lnl/sim/lnl_week.py`, `lnl/deck/plastics_scatter.py`, `lnl/out/scatter/week*.csv`.

## LNL pitch: why big plastics win, plastic size, chamber scattering — 2026-10-09 (dylan-Yoga)

**Resume:** read `lnl/FEASIBILITY_SIM.md` §9–10. The deck has 4 new slides (12 "Why big", 13 "Plastic size",
15 "Scattering", 16 "Scattering 2").

**Goal:** (Dylan) make the pitch solid. (1) Show where the big-plastic speed-up comes from, plus days against the
size of a square plastic, with the footprint and the distance taken into account. (2) Estimate the scattering in
the carbon chamber, and draw the peak widening against no scattering, as for the n_TOF capsule.

**Done:**
- `lnl/plastic_size.py` (≈3 min; `--figs` rebuilds the figure only) → `lnl/out/plastics/`.
  - A geometric toy calibrated on the Geant4 pair-tags. Analytic stand-in.
  - Gain ×15 in S and ×14 in B, so it is acceptance.
  - It saturates at ~65–70 cm at R 41 cm and ~55–60 cm at R 35 cm. The footprint never binds first.
  - The SiPM wall now cuts ~10 % per lepton.
  - Robustness: a 3 MeV threshold or less scattering moves the relative days by < 7 %.
- `lnl/sim/lnl_scatter.py` → `lnl/out/scatter/`. Geant4 truth vs reco on the same events.
  - CFRP σ68 4.6°; the wall costs ~11 % in time.
  - Al 1 mm: 1.60 d against 1.20 d.
  - Layer budget: the chamber wall is the dominant term; the MM window/cathode cost nothing (lever).
- Deck slides via `lnl/deck/plastics_scatter.py`, hooked in `build_deck.py`. Merged into `main`.
- **Published:** the deck is live at notes/lnl-x17-feasibility.html (dylan-cern-site 9bacb91, deployed 2026-10-09).
  - The dylan-Yoga site checkout was ~40 commits behind; it is now synced with `master`.
  - Its never-committed `dream-pedestal-check-2026-10-05` note was committed (ec0f132) and indexed.
- Documented in `FEASIBILITY_SIM.md` §0 items 5–6, §8 items 6–8, §9–10; README read-first + file map.

**In progress / where it stopped:** nothing running. `/facilities/lnl.html` is unchanged; the headline numbers did
not change.

**Next steps:**
1. A Geant4 oversized-plate run at R ≈ 35 cm, to replace the toy curve (`--big-plastic` was made for this).
2. A Geant4 run with no chamber wall (or CFRP 0.2 mm), to replace the 3.5° model floor.
3. Ask: can a plastic-only leg (no SiPM wall) give the TOF? It would gain ~1.4× more X17.

**Gotchas:**
- The toy's absolute IPC pair-tag is ~40 % low. Use it for ratios only.
- Background-job sessions isolated in a worktree cannot run git in other repos; clone them into the job tmp.

**Key files:** `lnl/plastic_size.py`, `lnl/sim/lnl_scatter.py`, `lnl/deck/plastics_scatter.py`, `lnl/out/plastics/`,
`lnl/out/scatter/`.

## LNL ⁸Be Geant4 feasibility — updated 2026-10-08 (dylan-MS-7C84)

**Resume:** read `lnl/FEASIBILITY_SIM.md` §0. The LNL Geant4 feasibility is done. What is open are
the questions for the collaboration (SiPM-wall timing, LS readout), the emails, and the IPC shape.

**Goal:** Dylan (going to bed): follow through the LNL feasibility on lxplus overnight (condor only, outputs
on EOS), chase threads of interest, republish when the numbers change.

**Done:**
- **Runs** (all finished, `/eos/experiment/ntof/data/x17/lnl/`, 2.0 TB raw ROOT):
  - L1/L2 as built, then the same with big plastics (`_bigP`: `--big-plastic 75 75 5 --no-ls
    --sipm-readout 20 0`) and with 20 SiPM bars (`_sipm20`);
  - L3 γ lines: 8Be (+`_x20` 2×10⁸ γ; `_bigP_x10`), 19F, 7Li, `gam_Al28` (new line set);
  - L4 cosmics, one live day, as built and big plastics;
  - L5 chamber/backing scan; L6 E0 6.05.
- **MX17_Full_Geant `lnl`:** merged `trigger_plastics` (a424eed), frozen binary
  `bin/mx17_full_sim_lnl_a424eed`, `gam_Al28` added to `submit_lnl.py`. Pushed.
- **Pipeline** `lnl/sim/lxplus/`:
  - `lnl_reduce.py` = `ill_pairs` reduce + `seg_reduce`;
  - `lnl_time.py` = per-arm scintillator times;
  - `lnl_merge.py` → `$E/sel/<run>_<sample>_sel.npz`;
  - `lnl_pipe.sh reduce|time|remerge|merge|status`, idempotent.
  - lxplus copy: `/afs/cern.ch/work/d/dneff/git/x17_lnl/analysis/`.
- **Analysis** `lnl/sim/lnl_geant.py` (`--figs` rebuilds the figures only) → `lnl/out/geant/`.
  `lnl/sim/fetch_sel.sh` copies the tables to `lnl/sim/sel/` (gitignored, ~100 MB).
- **Result:** 3σ at R(ATOMKI), Li₂O 300 at 1.10 MeV, 1 µA:
  - as built: 15–24 d (counting – template fit);
  - big plastics: 1.2–1.6 d.
- **Findings:**
  - pair-tag is 3.3 % as built (EPS_REST was really 0.084), 23 % with big plastics;
  - E_sum removes γ₁ (with LS, or with big plastics);
  - **cosmics need an upper E_sum edge plus 3° segments or a ≤ 0.4 ns TOF**, because 15° segments fail;
  - EPC, accidentals and DAQ are negligible;
  - CFRP chamber (an Al wall doubles σ_θ);
  - the E0 6.05 line is invisible to the trigger.
- **Written up:**
  - `lnl/FEASIBILITY_SIM.md` (new);
  - `lnl/README.md` read-first block;
  - pointers in `ESTIMATES.md`, `GEANT_PREP.md` §0 and `lnl_rates.py`.
- **Published:**
  - the deck was rebuilt with 8 new or replaced slides and is live at notes/lnl-x17-feasibility.html;
  - `/facilities/lnl.html` was updated and deployed (dylan-cern-site 1977ee7).
- **Basics appendix** (2026-10-08, Dylan is new to the channel): deck slides 15–33, built by
  `lnl/deck/appendix.py` from `lnl/appendix_calc.py` → `lnl/out/appendix/*.csv`. It covers the Van de Graaff,
  energy/time structure, p vs n, the rate chain, thin vs stopping targets (main slide 6), why γ₀ is the
  unit, the chamber + Highland model fitted to L5 (**analytic stand-in** for walls not simulated), level
  schemes, E* bookkeeping (C1a–c: Q + ⅞E_p, any E_p vs resonances, X17 leverage E*−m), M1/E1/E0, the
  bump, boost (β 0.006 → 0.3°), edge vs E_p, off-resonance (a test, not more yield), glossary. Republished.

**Next steps:**
1. Ask the collaboration:
   - the SiPM-wall time resolution (TOF needs ≲ 0.4 ns);
   - whether the LS can be read at LNL. Without them: 19 d, and no cosmic E_sum edge.
2. Emails (Dylan's): LNL (Selva/pacbeams), T. Marchi.
3. The IPC shape: the fit with M1/E1 free is ×2.3–3 slower. Add Zhang–Miller M1–E1 interference, or plan
   0.8 MeV E1-shape runs.
4. Optional: rerun cosmics for `_sipm20` (it uses the as-built cosmics now); ¹¹B and beam-halo sims.
5. Optional: a Geant4 L5-type run of the improved chamber options (CFRP 0.2 mm, wider tube, Be) to
   replace the appendix's Highland stand-in, and see whether ~4° shortens the days.
6. **EOS:** the 2 TB of raw ROOT in `…/x17/lnl/L*/` can go once the tables are final. Only the `sel/` and
   `parts_*` are needed. Ask Dylan before deleting.

**Gotchas:**
- `condor_submit` from an EOS cwd hangs or fails. `lnl_pipe.sh` now `cd`s to the AFS job dir.
- The background templates are KDE-smoothed (5°). Without it, empty IPC bins faked a ×50 Fisher gain.
- The pointing cut D is calibrated to 90 % of X17 segments (135 mm at 15°, 57 mm at 3°), not from the
  nominal resolution.
- `pkill -f <pattern>` matches your own shell command. Use `pgrep` with a bracket trick, or a PID.
- dylan-cern-site still has the earlier session's uncommitted `x17/analysis.html`, `pages/x17/analysis.html`
  and `sw.js` (not mine; left alone). `ill/sim/lxplus/gdiag.py` and two `walls_CFRP_*.csv` here belong to
  the ILL session (uncommitted, left alone).

**Key files:** `lnl/FEASIBILITY_SIM.md`, `lnl/sim/lnl_geant.py`, `lnl/sim/lxplus/lnl_pipe.sh`,
`lnl/out/geant/reach_geant.csv`, `lnl/deck/build_deck.py` (+ `appendix.py`; run `lnl/appendix_calc.py` first
from `lnl/` with the nTof_x17 venv python, then `deck/build_deck.py`, then `add-note.py … --force --deploy`).

## ILL rate walls, He flight tube, entrance window — updated 2026-10-07 (dylan-MS-7C84)

**Resume:** condor sims (G1_tube{Be,Be25,My}) were running; finish the reduce → merge → fits chain, then write §13 + 2 slides.

**Goal:** Dylan's question after the §12 verdict: is the reach pure statistics, can more beam / pressure /
target size buy it back, or do pile-up and accidentals cap it irreducibly? And before calling it impossible,
chase the engineering levers: a He flight tube (../he4_bag) and a better or thinner entrance window than 0.5 mm Be.

**Done (answers so far, from a surrogate, not yet the real fit):**
- **Pressure buys nothing.** G1 is already opaque at 1 bar (99.5 % absorbed), and the yields per absorbed n
  don't depend on pressure. Pressure only shortens the source (≤ 13 % via the vertex).
- **There is plenty of beam.** R_MAX 1.9e10 is just the Ø2 cm spot (`out/beam_spot.csv`): Ø4 cm gives 7.5e10,
  Ø5 cm 1.2e11. S1s says a 25 mm spot radius costs < 5 % acceptance and +0.3°.
- **Three rate walls.** `ill/sim/rate_surrogate.py` is a counting stand-in for the Fisher fit, calibrated on
  the §11 oracle rows; it reproduces as-is to 1.5 %.
  1. **Accidentals ∝ R²·2τ.** As is, with infinite beam, a perfect MM and no dead time, the reach never goes
     below 1.1e-2 (no panel, Esum > 13) or 7.7e-3 (panel, > 14). The ceiling ∝ √(2τ·singles²).
  2. **MM occupancy, exp(−2·occ).** occ 0.22/arm at 1.9e10 caps the useful rate at ~3.3e10 (+7 %). From the
     X17 shifts in the budget rows, the occupancy split is: Al frames ~35 %, Cu ~24 %, air ~15 %,
     PCB/Kapton ~10 %, Be ~7 %. So it comes from stray neutrons captured in the detector.
  3. **DREAM, 298 µs/trigger** (trigger ≈ 7.9e-9/n·R + 2.8e-19·R²). With 1 and 2 fixed: optimum 1.1e11,
     live 0.44, floor 3.7e-3.
  - Only with all three gone is it pure 1/√R: ⁸Be's 1.6e-3 needs ~3e11 n/s (15× today).
- **Window options** (`ill/window_options.py`, analytic). The 0.5 mm Be was sized for 2 bar (G3–G6); G1 at
  1 bar with He behind it has no Δp. **25 µm mylar has no line above 4.95 MeV (C; H gives 2.2).** Any pair
  with a window capture then needs an ≥ 8 MeV partner, and once the air is gone only ³He(n,γ) remains.
  It scatters ~1 % of the beam (bound H, my estimate) against 0.3 % for Be. Kapton contains N (10.83): avoid.
  Be 0.25 mm halves the singles. Al is worse.
- **Geant: `--flight-tube He[:r]`, `--tube-wall Mat:mm` (default Al:1), `--tube-window Mat:mm` (default
  Mylar:0.025)** on MX17 `ill_ring` (commit 2c10ca1, pushed). A He tube runs from the gun plane + 1 mm to the
  cell's upstream face. Overlap-checked. Binary: lxplus `MX17_Full_Geant/bin/mx17_full_sim_tube`; the source
  was copied into the lxplus clone (it was identical to `ill_ring` HEAD beforehand).
- `conservative.py`:
  - `--rate-walls` (+ `--rmax`, default 2e12) writes every rate-grid point for 4 scenarios (as is,
    no Be+air, no ACC, IPC only) × 4 knob settings (MM occ + DREAM / MM ÷10 + 10 µs DAQ / no MM loss /
    no MM loss + no dead time).
  - `best_reach` gained `rates`, `daq_tau`, `occ_scale`, `curve`.
  - `acc_sources.volume` gained a "flight tube wall + window" class.

**In progress / where it stopped:**
- Condor sims submitted 2026-10-07 ~21:10, 10×1e7 each:
  - runs: `$E/C1/G1_tube{Be,Be25,My}` and `$E/C1w/G1_tube{Be,Be25,My}`, all G1 + CFRP ring/cap + He tube;
  - windows: Be 0.5 / Be 0.25 / Mylar 0.025;
  - C1w uses `--bias-wall 300 --bias-thick 20 --bias-air 100`;
  - none were finished at wrap-up.
- `walls` fits on the existing CFRP data (`$E/analysis/cons/walls_CFRP_e13.csv`, `walls_CFRP_e14.csv`) were
  running; the CSVs are written incrementally, so they are complete only once the log ends with `wrote`
  (`/afs/cern.ch/user/d/dneff/condor/ill/cons/walls/logs/*.out`).
- The local driver `ill/sim/lxplus/tube_chain.sh` (sims → submit_reduce_ill + seg_submit → merge_submit →
  cons_submit "tube" with bo_/e14_/walls_ jobs per variant) **died with the session**. Re-run it, or do its
  steps by hand. Careful: rerunning resubmits the reduce if the sims are done; seg_submit skips existing
  outputs, but submit_reduce_ill may not, so check `parts/` first and start from the right step.

**Next steps:**
1. Check the sims: `grep -l 'Run Summary' $E/C1*/G1_tube*/*_job*.log | wc -l` (60 = done). Then the reduce,
   merge and fits as in `tube_chain.sh`.
2. Compare the real fit with the surrogate on `walls_CFRP_*`.
3. For each variant, from the `bo_`/`e14_` budget and `walls_*`:
   - ACC (Be window, air, tube wall);
   - MM occupancy, from the X17 at fixed R;
   - trigger rate;
   - the best reach as is and per knob.

   Key question: does the tube + mylar make accidentals negligible, so the walls become MM occupancy and the
   DAQ? Check that the mylar's extra scattering doesn't add detector singles. G4_MYLAR uses free-gas H
   (S(α,β) only for Be/Al/C/Fe here), so Geant probably underestimates the H scattering by ~2×.
4. Write `FEASIBILITY_SIM.md` §13 "Rate walls and the window". Add slides "Rate walls" (reach vs R curves)
   and "Window & flight tube" after "blocking" in `ill/deck/build_deck.py`. Update "verdict"/"next" if it
   changes. Rebuild with the nTof_x17 venv python and republish (see the section below).
5. **Open design question (Dylan):** every number assumes a two-arm trigger: a per-arm SiPM×plastic
   coincidence in two *different* arms, and a 60–180° fit window. That hides the small-angle part of the
   opening-angle spectrum (both legs in one arm). Dylan would like the unbiased 0–180° spectrum. Study what
   a single-arm (or same-arm two-track) trigger costs: per-arm singles rate → DREAM dead time, and
   accidentals. The per-arm rates are already in `trigger_rates()`. This ties straight into wall 3.

**Gotchas / decisions:**
- The window class in `acc_sources` is still labelled "Be entrance window" even when the window is mylar.
  The label is kept so the scenario names, old CSVs and the deck still match.
- The occupancy model (any foreign MM hit in the 1 µs window kills the event) is pessimistic. A segment fit
  could likely tolerate an unrelated track, so wall 2 is partly a modelling choice.
- The tube wall is 1 mm Al (scattered neutrons → 7.7 MeV). If it shows up in the accidentals, try
  `--tube-wall CFRP:1` or a ⁶LiF lining.

**Key files & commands:**
- `ill/sim/rate_surrogate.py` — surrogate rate scan (reads `sim/analysis_v3/cons/{bo_ringCFRP,e14}.csv`).
- `ill/window_options.py` — window materials: captures/n by line, scattering.
- `ill/sim/lxplus/conservative.py --rate-walls` — the real rate scan (on lxplus via `cons_submit.sh`).
- `ill/sim/lxplus/tube_chain.sh` — the pipeline driver for the three tube variants.
- Copy results locally: `scp lxplus:$E/analysis/cons/{walls_*,bo_tube*,e14_tube*}.csv ill/sim/analysis_v3/cons/`.

## ILL conservative reach — wrapped up 2026-10-07 (dylan-MS-7C84)

**Status: done.** Write-up `ill/FEASIBILITY_SIM.md` §10–12; deck `ill/deck/build_deck.py` → live at
https://dylan-neff.web.cern.ch/notes/ill-x17-feasibility.html (slide 4 “Verdict”). No condor jobs pending.

**Result:** n_TOF hardware + ≤3° MM segments + 20° collinearity veto (no panel) + CFRP end cap → 1.2e-2
(3σ, 50 d). Accidentals left = Be window + air only; IPC floor 6.2e-3. In ⁸Be units: ×7.5 as is, ×3.8 with
zero background, ×2.7 for the 200 ps floor. Unpolarised, one cycle cannot reach ⁸Be's level.

**Follow-ups (none started):**
1. Theory: ask Viviani et al. for X17/γ at E_n ≈ 25 meV (hindered thermal M1 decides above/below ⁸Be).
2. Polarised ³He at PF1B (Tyrex-type cell + polarised beam): E0 suppression and J^π. Cell compatibility,
   polarisation, lifetime in beam.
3. Simulate the levers in `ill/sim/lxplus/conservative.py --budget`: an E0-removed oracle (floor ÷ ~1.6
   estimate) and an efficiency/containment scan (×4 containment → ÷ ~2 estimate).

**Gotchas:** local `python3` has no pandas; build the deck with
`~/PycharmProjects/nTof_x17/.venv/bin/python ill/deck/build_deck.py`. Publish with
`python3 ~/PycharmProjects/dylan-cern-site/scripts/add-note.py ill/out/feasibility_deck.html --slug ill-x17-feasibility --force --deploy`.
Heavy work only as condor jobs; C1w jobs need ~14 GB. Scripts run from `/afs/cern.ch/work/d/dneff/git/x17_ill/analysis/`.

## trigger_scint — big-slab backgrounds at the ILL — updated 2026-10-02 (dylan-MS-7C84)

**Goal:** decide whether a large, thick (H-rich) trigger slab drowns the ILL
pair search in background, compared with the detector as built (P2 70×70×2,
P5 75×75×5, P5L/P5B = P5 + 2 mm ⁶LiF/B₄C wrap). The answer goes in
`trigger_scint/BACKGROUNDS.md`. Full run log: `trigger_scint/STATUS.md`
("Session 2" and "Session 2 restart").

**Done:**
- All TB Geant4 runs finished. Analysis done for asbuilt (air ×1, ×0.1) and P2.
  JSONs are in `trigger_scint/sim/bkg/`, and `bkg_figs.py` has been run on them.
- P2 result: no better than as built at Esum > 13 MeV (timing reach 1.6e-2 vs
  8.4e-3). That is expected: a 2 cm slab has as-built signal acceptance.
- Restart at 18:30: released the held P5_C1w reductions at 40 GB, and dropped
  4 truncated raw files (merged partially with `merge_partial.sh`).

**In progress / where it stopped (on lxplus926, nohup):**
- `x17_trig/pipeline_tb.sh`: P5L/P5B C1w reductions running (condor 4354874,
  4354876, 42 GB). P5_C1w reduction (4354038) has left the queue and should
  merge on the next pass.
- `x17_trig/analysis/run_bkg.sh P5 P5L P5B`: each geometry starts once its
  `.merged` markers exist and takes ~40 min. Output:
  `/eos/experiment/ntof/data/x17/ill/TB/analysis/{P5,P5L,P5B}[_air0.1].json`
  and `.log`.
- Expected done ~20:30–21:00 on 2026-10-02.

**Next steps:**
1. Check that the outputs exist. If the drivers died, restart them (commands
   in STATUS.md) and check `condor_q dneff -hold`.
2. `scp lxplus:/eos/experiment/ntof/data/x17/ill/TB/analysis/P5*.json trigger_scint/sim/bkg/`,
   then run `python trigger_scint/bkg_figs.py`.
3. Compare P2/P5/P5L/P5B with as built: reach vs gate G, trigger rates, MM
   occupancy, budget.
4. Write `trigger_scint/BACKGROUNDS.md`. Include the unsimulated hall-γ
   caveat (STATUS.md). Update README and the TRIGGER_OPTIONS recommendation,
   then log it on the x17 board.

**Gotchas / decisions:**
- C1w reductions need ~36 GB. The pipeline now asks 40 GB.
- The truncated raw files (P5_C1 job008, P5_K1 jobs 003/024/032) were not
  rerun. The merge normalises by summed N.sim, so they cost statistics only.
  `pipeline_tb.sh` keeps looping on those two directories, which is harmless.
- `lxplus989` and `lxplus926` can't be reached by name (host key); use `ssh lxplus` and work from AFS.

**Key files & commands:**
- `trigger_scint/bkg_reach.py` — reach model with pile-up (runs on lxplus).
- `trigger_scint/bkg_figs.py` — figures and tables from `sim/bkg/*.json`.
- `trigger_scint/sim/lxplus/{submit_tb,pipeline_tb,merge_partial,run_bkg}.sh` — copies of the lxplus drivers.

## ILL rate vs DREAM dead time — updated 2026-10-02 (dylan-MS-7C84)

**Goal:** check whether the DREAM DAQ, which reads full Micromegas waveforms for the
TPC tracking, limits the usable ILL absorbed rate. Dylan feared it would change
the reach by orders of magnitude.

**Done (analysis only; no change to the feasibility code yet):**
- **DREAM limits**, from `~/PycharmProjects/nTof_x17_DAQ/docs/REPORT_2026-07-28_pulser_daq_characterization.md`,
  `DAQ_OPTIMIZATION_SUMMARY_2026-07-23.md`, `CLOCK_RATE_SCAN_2026-07-23.md`,
  `CLOCK_WINDOW_RESULT_2026-07-24.md` and `METHOD_readout_window_optimization.md`:
  - The ceiling is ~83 MB/s **per FEU**, wire-limited. It is not set by IPD, host, network or disk.
  - RAW production point (20 samples × 60 ns = 1.2 µs, Hwm 1): **3.35 kHz max, τ ≈ 298 µs** per event.
    Readout is non-paralysable, one event at a time, so live = 1/(1 + f·τ).
  - τ scales linearly with the number of samples.
  - ZS reached 10.8 kHz at 32 samples on the pulser. ZS at real occupancy is unmeasured, and the
    `PedSub` double-subtraction question is still open.
  - The 20-sample window holds 95 % of the drift charge at 700 V drift.
- **Trigger rate per 10¹⁰ absorbed n/s**, G5 tables, from `ill/sim/trig_ladder.py`:

  | trigger | rate | X17 kept |
  |---|---|---|
  | bare SiPM 0.5 MIP, both arms | 5.6 kHz | 100 % |
  | + ≥ 1 plastic (n_TOF-like menu) | ~1.1 kHz | 99 % |
  | + plastic in both arms | ~110 Hz | 66 % |
  | arm energy > 1 MeV, each arm | 1.2 kHz | 95 % |
  | arm energy > 2 MeV, each arm | ~120 Hz | 91 % |
  | sum of the two arms > 8 MeV | ≲ 110 Hz | 100 % |

- **Live fraction** (cosmics ~16 Hz added):
  - 2 MeV per-arm threshold: 0.97 at 0.9e10 n/s, 0.93 at 1.9e10, with the 1.2 µs window.
  - Same threshold, 4.8 µs window: 0.87 and 0.78.
  - Bare SiPM trigger, 1.2 µs window: 0.40 and 0.24.
  - The n_TOF-like menu: ~0.78 at 0.9e10.
  - All fitted components scale with live time, so reach ∝ 1/√live.
- **Conclusion:** DREAM costs an O(1) factor, not orders of magnitude, as long as the hardware
  trigger cuts on arm energy at ~2 MeV.
  - With that cut: ~2 % in reach (1.2 µs window), ~7 % (4.8 µs).
  - Worst case, a bare trigger at 1.2 µs: ~×1.6 in reach.

**In progress / where it stopped:** answered in chat; not yet written into `ill/FEASIBILITY_SIM.md`.
That file and `ill/README.md` have uncommitted edits from another session, so they were left untouched.
Open question to Dylan: what drift window the ILL TPC needs (the study only went to 4.8 µs).

**Next steps:**
1. Add a DREAM live-time factor to `ill/sim_feasibility.py` `model()`: τ = 298 µs × n_samples/20,
   trigger rate per absorbed n from the menu. Then re-optimise the rate and redo `scan_v1`.
2. Run a larger **unbiased** C1 sample on lxplus to measure the trigger rate above 2 MeV per arm.
   It currently rests on one unit-weight Monte Carlo row.
3. In `ill/ill_rates.py`, set `DREAM_MAX_HZ` from 1e3 to the measured 3.35 kHz (RAW, 20 samples),
   scaled by n_samples.
4. Write it up as a new §10 in `FEASIBILITY_SIM.md`, plus a slide in the deck (`ill/deck/build_deck.py`).

**Gotchas / decisions:**
- The 5.5 kHz in FEASIBILITY_SIM §2 is the SiPM-only menu. It is not a realistic ILL trigger.
- A plastic-in-both-arms trigger loses 34 % of X17, because the leptons often miss the plastic.
  Use arm energy (sum of the arm's scintillators) or a two-arm sum instead.
- The ILL hall's ambient γ and fast-neutron rate is unknown (`ill/FACILITY.md`). It could raise the
  low-threshold singles above the Monte Carlo.

**Key files & commands:**
- `cd ill && PYTHONPATH=. python sim/trig_ladder.py` — the trigger ladder (uses local
  `sim/contracts/C1_G5` and `sim/s1test/G5_X17`)
- `ill/sim_feasibility.py` — reach model (no DAQ live time yet)
- `ill/beam_spot.py` — beam rate vs spot diameter (Ø2 cm ≈ 1.9e10 n/s)

## he4_bag — ³He cell skin choice (Al foil) — updated 2026-10-02 (dylan-MS-7C84)

**Goal:** choose a 1 bar ³He cell skin that stops ³He permeation without adding neutron-capture
background or lepton scattering. Dylan's questions: alternatives to Al, the thinnest foil, what the
scattering "base" is, and whether 1 bar needs any strength.

**Done (analytic; published):**
- `he4_bag/he4_bag.py` §6 (metals, foil_gauge, chord_budget, hoop) → `he4_bag/out/{metals,foil_gauge,chord_budget,chord_ladder,hoop}.csv`.
- Slides 11–15 added to the note, republished at https://dylan-neff.web.cern.ch/notes/ill-he4-bag-3he-leak.html.
- `he4_bag/README.md` §6; pointers in `ill/FEASIBILITY_SIM.md` §5 and §9, `ill/README.md`, and the `vessel_design/mylar_wrap_vessel.py` docstring.
- Results:
  - The skin is already outside the beam (R 40 mm vs r99 12.9 mm) and adds ~1e-8 captures/n.
  - The Al that matters is the 8 mm end caps: upstream cap + ring are in 63 % of G1 accidentals.
  - Al is the right metal (only Be is better, and it can't be wrapped).
  - Skin: 12 µm PET + 6–7 µm converter foil, no PE sealant.
  - Scattering base: Micromegas 9 µm Cu 39 %, air 33 %, skin 8 %.
  - ±50 mbar is fine with the PET as the load layer. The cell can't be pumped out to fill it.

**Next steps:**
1. Geant4 (ILL branch of MX17_Full_Geant, lxplus): run C1 on G1 with the laminate skin. This needs a
   two-layer `--skin`; `Al:0.007` alone gives a bound.
2. Geant4: run G1 with the upstream Al cap lined with ⁶LiF, or trimmed, then rerun `ill/sim/lxplus/acc_sources.py`.
3. Check that the 9 µm Cu in the Micromegas entrance is the drift cathode, and whether it can be aluminised.
4. Bench-leak-test a short PET/Al prototype with a He leak detector.

**Gotchas / decisions:**
- Pinhole densities, thinnest foils and yields are catalogue-level (order of magnitude). The barrel
  crossing rate (1e-4/n) is analytic.
- Neither run is set up yet.

**Key files & commands:**
- `python3 he4_bag/he4_bag.py && python3 he4_bag/make_he4_bag_deck.py`
- `python3 ~/PycharmProjects/dylan-cern-site/scripts/add-note.py he4_bag/out/he4_bag_deck.html --slug ill-he4-bag-3he-leak --force --deploy`
