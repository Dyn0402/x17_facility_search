# The scintillator behind the SiPM wall: options, performance and cost

2026-12-09, at Dylan's request: "creative ways to do our scintillation for as affordable as possible while also optimal
for the experiment", with a series of options, the 70 L of JUNO liquid, and three things to check. The scintillator
must stop the X17 pairs, it must separate cosmic muons as ATOMKI does (if this is necessary), and it must not be
overwhelmed by the γ background.

**Status of the numbers.** Nothing here is a new Geant4 run. The lepton response re-uses Geant4 depth profiles from
run T1, the cosmic muons are straight lines, the γ rates come from the toy of §8.5 of `TRIGGER_OPTIONS.md`, and the
"relative beam days" are a counting estimate with statistics only. Section 11 lists the limits. The kinematics are those
of LNL (18.15 MeV pairs, the γ₁ pairs at 15.1 MeV). Code: `scint_options.py`. Outputs: `out/scint_options*.csv` and
`out/figures/scint_options.png`.

**Update 11 Dec 2026: Geant4 (run R12) replaces the estimate, and the conclusion on LAB against PVT changes.** The
run simulated four arms with three calorimeters: a LAB cell with a 4 mm window on 5 ribs, a LAB cell with a 2 mm window
on 14 ribs, and a bare PVT plate, each read at 5 and 8 cm (`lnl_x17/liquid/CELL_DESIGN.md` §11). The beam days to 3σ at
1 µA, four arms, are 19 for a 5 cm or 8 cm PVT plate, 27.5 to 31 for an 8 cm LAB cell, and about 37 for a 5 cm LAB
cell. The PVT plate therefore needs ×1.4 to ×2 fewer days than the LAB cells. The estimate below said "within 7 %"
because it took the energy lost in the window at normal incidence. In Geant4 the window and ribs take about 2.7 MeV of
the pair's energy, three times more, since the leptons cross the window at an angle. Point 5 of the summary and
the recommendation are superseded. **The baseline (Dylan, 11 Dec) is one 58 × 58 × 5 cm calorimeter per arm: either a
LAB cell from the 70 L (about €9k for four arms) or a PVT plate (about €15k, €28k at TNE's raw-plate price).** The TNE
quote decides, and we prefer the PVT plate unless that quote is near the top of its range. The rest of this note
(depth, coverage, cosmics, γ background, costs) still stands.

**Update 13 Dec 2026: run R12n, at the n_TOF distance.** R12 placed the calorimeter 2.5 cm behind the SiPM container,
about 4 cm closer than the n_TOF plastics. R12n repeats it at the n_TOF distance with a 64 × 58 cm face
(`lnl_x17/liquid/CELL_DESIGN.md` §11d). The beam days to 3σ at 1 µA, four arms, are 22.5 for the 5 cm PVT plate, 20.8
for the 8 cm PVT plate, 32.3 for the 8 cm LAB cell and 47.9 for the 4.5 cm LAB cell, the deepest that the 70 L allow
with this face. The thin LAB cell keeps many cosmic muons in the E_sum window. The baseline is now a 64 × 58 × 4.5 cm
LAB cell (about €9k for four arms) or a 64 × 58 × 5 cm PVT plate (about €16k, €30k at TNE's raw-plate price, scaled
from the 58 × 58 cm plate). The PVT plate saves about 25 beam days.

**Update 13 Dec 2026: the PVT plate's size, light and PMTs** (`lnl_x17/thick_plastics/PLATE_SIZE.md`). Growing the
64 × 58 × 5 cm plate gains at most ~14 % in beam days, most of it by 70 × 64 cm (a toy; the Geant4 size scan R12z runs
on lxplus). A ray tracer gives no light fall-off from one end to the other and ~140 photoelectrons per MeV with one
2-inch tube on a fish-tail at each end (65 in a pessimistic setting), with ~10 % spread across the face. The PMTs go on
the upstream and downstream ends: on the ends facing the neighbouring arms the light guides collide. The fish-tails are
flat 5 cm UVT acrylic, simple to make in-house or to order glued from the vendor (ask TNE).

## 0. Summary

1. **The scintillator behind the wall has one job that changes the reach: measuring the energy sum.** The PAIR trigger
   and the timing come from the SiPM walls (decided 4 Dec). The energy sum separates the 18.15 MeV pairs from the
   15.1 MeV pairs, which are about three times more numerous in the signal region, and from the cosmic muons.
2. **Four things set the performance, in this order.**
   - *Depth.* Below about 4 cm of LAB (or 4 cm of plastic) the energy sum cannot separate the two lines, and the
     experiment needs twice the beam days. From 5 cm of LAB upward nothing more is gained (§4.1).
   - *Coverage.* The face must cover the shadow of the SiPM wall. A face that covers 14 % fewer pairs costs 20 % more
     days (§4.3). With a fixed volume of liquid, a wide and 5 cm deep layer is therefore better than a narrow and deep one.
   - *The front window.* A 10 mm acrylic window costs 40 % more days than a 3 mm window (§4.2).
   - *Everything else changes the days by less than 10 %:* the energy resolution between 4 and 100 photoelectrons per MeV,
     one cell or two bars, a plastic plate behind the liquid, three plates read separately, a veto layer.
3. **Cosmic muons are removed by thickness.** A muon that crosses both arms leaves more than 25 MeV in two 7 cm layers
   of LAB, and the signal window ends near 18 MeV. With 8 cm of LAB the straight-line model finds about 20 to 50 muons
   per day in the window before any pointing cut, against 3 × 10⁴ to 4 × 10⁵ for a 2 cm layer. A veto layer behind
   the calorimeter adds nothing in this model (§5).
4. **At LNL the γ background does not overwhelm a thick calorimeter, as long as the calorimeter stays out of the PAIR
   trigger.** The 478 keV line gives 0.3 to 0.5 MHz of pulses per arm, all below 0.31 MeV. The ⁸Be photons give
   about 100 Hz per arm above 1 MeV (§6).
5. *(Superseded 11 Dec by Geant4, see the update above: the PVT plate needs ×1.4–2 fewer days.)* **The liquid is worth the plastic that it replaces.** Any option with ≥ 5 cm of LAB or of PVT gives the same beam
   days within 7 %. A LAB cell costs €2k to €10k less than a PVT plate for two arms, and €6k to €22k less for four arms.
   The range comes from the price of the raw plates, which is not yet quoted (§7).
6. **The 70 L are enough for four arms at 5 cm, or for two arms at 8 cm** (§9).

**The options.** Table 1 lists them. "Days" are the beam days to 3σ relative to the 8 cm LAB cell, for the horizontal
pair (in brackets for the vertical pair, where the cosmics are 8 times more numerous). The cost is the stack behind
the walls: container or plate, wrapping, housing, light guides, liquid handling, and the PMTs and channels beyond the 8
borrowed tubes. Figure 1 shows the same table.

*Table 1. The options. Cost: central value (range), k€; in square brackets the central value if raw PVT plates cost
TNE's €0.26/cm³ instead of Pierfrancesco's €0.064/cm³.*

| option (per arm) | PMTs per arm | days | cost, 2 arms | cost, 4 arms |
|---|---|---|---|---|
| 4 small plastics 20 × 30 × 2 cm (the budgeted baseline) | 4 | 3.8 (7.8) | 0 (borrowed) | only 8 plastics exist |
| one PVT plate 70 × 60 × 2 cm | 2 | 2.0 (3.6) | 8 (4–24) [11] | 16 (8–48) [23] |
| LAB cell, 2 cm deep | 2 | 2.0 (3.6) | 5 (2–12) | 9 (4–21) |
| LAB 8 cm, **10 mm** window, 2 bars (plan of 4 Dec as written) | 4 | 1.4 | 6 (3–13) | 28 (8–55), 8 PMTs bought |
| LAB in 7 square acrylic tubes | 7 | 1.15 | 17 (4–32), 6 PMTs bought | 50 (10–91), 20 PMTs bought |
| LAB 8 cm, 3 mm window, 2 bars | 4 | 1.01 | 6 (3–13) | 28 (8–55), 8 PMTs bought |
| **LAB 8 cm, 3 mm window, one cell** | 2 | **1.00** | **5 (2–12)** | 10 (4–25), ~46 L of LAB bought |
| **LAB 5 cm, 3 mm window, one cell** | 2 | **0.98 (1.06)** | 5 (2–12) | **9 (4–21)** |
| LAB 5 or 8 cm + a 2 cm PVT plate behind | 4 | 0.99–1.00 | 13 (6–36) | 41–42 (14–100), 8 PMTs bought |
| three 2 cm PVT plates, read separately | 6 | 0.93 | 27 (10–71), 4 PMTs bought | 69 (23–168), 16 PMTs bought |
| PVT plate 58 × 58 × 5 cm | 2 | 0.93 (0.98) | 8 (4–29) [14] | 15 (9–58) [28] |
| PVT plate 58 × 58 × 8 cm | 2 | 0.93 | 9 (6–39) [20] | 18 (11–79) [39] |

![options](out/figures/scint_options.png)

*Figure 1. One row per option. Left: the relative beam days to 3σ (filled circle: horizontal pair, open circle:
vertical pair). Centre and right: the cost of the stack for two and for four arms (square: central value, line: range,
vertical tick: the central value with raw plates at the TNE price). Blue is liquid, orange is plastic, grey is the
budgeted baseline.*

**Recommendation** *(of 9 Dec, superseded on 11 Dec by the update at the top: the baseline is a 5 cm LAB cell or a 5 cm PVT plate per arm, decided by the TNE quote).*
1. **Slot 1 (two arms): one LAB cell per arm, about 58 × 58 × 8 cm, with a 3 to 4 mm window held by ribs, and the 8
   borrowed 2" tubes (two per end).** This costs about €5k and uses 54 L. It needs about 3.8 times fewer beam days
   than the four small plastics per arm that the budget now assumes. It replaces the "2 bars per arm" of the plan of 4
   Dec: same liquid and same PMTs, fewer walls and joints.
2. **In slot 1, record some runs with one tube per end switched off.** The counting estimate says that one tube per end
   is enough. If the data agree, the same 8 borrowed tubes can read four arms.
3. **Slot 2 (four arms): four cells 58 × 58 × 5 cm from the same 70 L** (about €9k), or 8 cm cells with about 46 L of
   bought LAB (about €10k). With 5 cm the vertical arms rely on the pointing cut against cosmics. With 8 cm the
   energy alone removes nearly all of them.
4. **The fallback is PVT plates 58 × 58 × 5 to 6 cm**, one per arm with a tube at each end. They need no window, no
   filling and no leak protection, and they work in any orientation. They cost €2k to €10k more for two arms.
   60 cm is a standard width of cast sheet, so one 60 × 203 × 5 cm sheet gives three plates.
5. **Do not build:** a thin liquid layer, a 10 mm window, square tubes, a plate behind the liquid, a stack of thin
   plates, or plastic-scintillator walls for the liquid (§8).
6. **Before buying anything:** the prototype cell with a thin window (bench test, also the leak and stress test), the
   raw-plate quote that Gervino asked TNE for, and one Geant4 run that replaces this estimate (§10).

## 1. What the scintillator must do

Each arm has a Micromegas chamber, then a SiPM wall of 3 mm bars, then the scintillator discussed here. We call this
last part the calorimeter. A lepton of an X17 pair reaches an arm with a median kinetic energy of 8.6 MeV.

The calorimeter has three possible jobs. We repeat the earlier conclusions, since they define what "optimal" means.

- **The trigger.** The PAIR trigger uses the SiPM walls alone (`daq_trigger/PLAN.md` §3.4, 4 Dec). Geant4 run R11
  showed that a liquid in the trigger leg adds more background than signal (`lnl_x17/slot1_feasibility/LIQUID_CELLS.md`
  §4.1). The calorimeter only enters the prescaled SINGLE trigger.
- **The timing.** The walls give 0.52 to 0.64 ns per arm, measured. Better timing does not change the reach
  (`lnl_x17/liquid/LIQUID_PLAN.md` §3).
- **The energy sum.** We call E_sum the sum of the energies measured in the two arms. An X17 pair and an internal pair
  of the 18.15 MeV transition both carry 17.1 MeV of kinetic energy. A pair of the 15.1 MeV transition (γ₁) carries
  14.1 MeV. A cosmic muon that crosses both arms leaves about 2 MeV per cm of plastic in each arm. E_sum therefore
  rejects the γ₁ pairs and the cosmics, and it cannot reject the 18.15 MeV internal pairs. Only the opening angle
  separates those from X17.

The rates show why the γ₁ pairs matter. In the Geant4 two-arm study (`lnl_x17/sim2arm/TWO_ARM_STUDY.md` §2,
horizontal pair, pointing cut, 125–160°, before any E_sum cut) one day gives 22 X17 pairs at the ATOMKI strength,
about 700 pairs at 18.15 MeV, about 1970 pairs at 15.1 MeV and about 105 cosmic coincidences. Here we counted 14 % of
the external conversions with the 18.15 MeV pairs and 86 % with the 15.1 MeV pairs, which reproduces their measured
fraction in the E_sum window.

## 2. How the options were compared

**Leptons.** Run T1 (`TRIGGER_OPTIONS.md` §1) simulated 1M X17 pairs with a 78 × 120 × 10 cm PVT slab behind each SiPM
wall. For every lepton it recorded the energy deposited inside each centred sub-slab and each depth. This gives, for
each lepton, the deposited energy as a function of depth, with scattering, bremsstrahlung and backscatter from Geant4.
We cut a stack out of this profile in PVT-equivalent depth: a dead front window, an active layer, a dead gap, and a
second active layer. One cm of LAB counts as 0.87 cm of PVT, and one cm of acrylic as 1.16 cm (electron densities).

T1 is the ³He case (20.6 MeV). For LNL, each lepton of an LNL Geant4 pair (`sel_v3`, opposite arms) takes the depth
profile of a T1 lepton of the same kinetic energy. We checked this against the LNL Geant4 run with 5 cm plates. The
median E_sum of X17 pairs is 15.0 MeV in our construction and 14.95 MeV in the LNL Geant4. The 16th percentile is
12.5 MeV against 13.0 MeV. The construction is therefore slightly pessimistic about the low tail.

**Trigger and response.** A pair is counted if both leptons cross the Micromegas active areas and both walls are above
0.35 MeV. The measured arm energy is the wall plus the active layers, smeared by 0.20 √E ⊕ 5 % (the "calibrated"
response of `lnl/sim/lnl_calo.py`).

**Cosmic muons.** Muons are straight lines with a cos² zenith distribution through two opposite arms. Each muon
leaves 2.0 MeV per cm of PVT-equivalent path, with a 12 % spread. For 5 cm plates the model gives a median E_sum of
22.6 MeV, and the Geant4 run L4 gives 22.6 MeV for opposite arms. The Geant4 distribution has a longer high tail (84th
percentile 27.1 MeV against 25.2 MeV). The model has no showers, no stopping muons and no knock-on electrons.

**Relative beam days.** For each option we choose the E_sum window that minimises B/S², where S is the number of X17
pairs in the window and B is the number of background pairs (18.15 MeV pairs, 15.1 MeV pairs and cosmics, with the
rates of §1). The beam days to 3σ are proportional to B/S². We quote them relative to the 8 cm LAB cell. This is a
counting estimate. The reach fits of the two-arm study use the shapes in angle and energy and would give different
absolute numbers.

**The face.** T1 has the long ILL cell as its source, so its sub-slabs need to be larger than at LNL to cover the same
pairs. We use the 70 × 70 cm sub-slab as the stand-in for "the face covers the shadow of the SiPM wall". For the
point-like LNL source the planned 58 × 58 cm face does this (`LIQUID_CELLS.md` §3).

## 3. The options

Table 1 and Figure 1 (in the summary) give the result. Table 2 gives the quantities behind it for the main options.

*Table 2. "Pairs kept" is the fraction of X17 pairs, among those with both leptons in the Micromegas, that fire both
walls and fall in the E_sum window. "15.1 MeV kept" is the same fraction for the γ₁ pairs. "Muons in window" is the
fraction of the cosmic coincidences that pass an ideal 15° pointing cut and fall in the window.*

| option | E_sum peak [MeV] | window [MeV] | pairs kept | 15.1 MeV kept | muons in window | days |
|---|---|---|---|---|---|---|
| 4 small plastics | 9.9 | 7.0–19.0 | 25 % | 21 % | 49 % | 3.8 |
| PVT plate 2 cm | 9.8 | 6.0–20.0 | 55 % | 52 % | 100 % | 2.0 |
| LAB 2 cm | 8.6 | 6.0–17.0 | 54 % | 48 % | 100 % | 2.0 |
| LAB 8 cm, 10 mm window, 2 bars | 8.7 | 8.5–14.5 | 32 % | 5.9 % | 0.2 % | 1.4 |
| LAB 8 cm, 3 mm window, one cell | 12.7 | 12.2–17.8 | 35 % | 2.5 % | 0.2 % | 1.00 |
| LAB 5 cm, 3 mm window, one cell | 12.5 | 12.2–16.8 | 33 % | 1.9 % | 1.6 % | 0.98 |
| PVT plate 5 cm | 14.4 | 14.0–18.5 | 34 % | 1.9 % | 0.8 % | 0.93 |
| PVT plate 8 cm | 14.5 | 14.0–19.5 | 35 % | 2.4 % | 0.2 % | 0.93 |

Table 2 shows three things.
- **A thin layer keeps more pairs but cannot reject the γ₁ pairs.** With 2 cm the best window is the whole spectrum.
  It keeps 55 % of the X17 pairs, 52 % of the γ₁ pairs and all the muons.
- **A thick layer keeps 33 to 35 % of the X17 pairs and 2 to 2.5 % of the γ₁ pairs.** The window starts just below the
  X17 peak. The low tail of the X17 pairs is lost with the γ₁ pairs. This tail comes from the energy lost before the
  calorimeter (target holder, Micromegas, wall) and from leptons that miss the face.
- **The four small plastics lose in coverage.** Only 27 % of the pairs put both leptons in the plastics.

## 4. Stopping the pairs

### 4.1 Depth

Table 3 shows the relative days as a function of the depth, for a face that covers the wall.

*Table 3. Relative beam days as a function of depth.*

| depth [cm] | 2 | 3 | 4 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|
| LAB behind a 3 mm window | 1.98 | 1.96 | 1.14 | 0.99 | 1.01 | 1.00 | 1.01 |
| PVT plate | 1.97 | 1.92 | 1.04 | 0.92 | 0.93 | 0.93 | – |

The days fall by a factor of two between 3 and 4 cm, and they are flat from 5 cm. The reason is the separation of the
two lines. The 18.15 MeV and 15.1 MeV pairs differ by 3 MeV. A 3 cm layer holds about 6 MeV per lepton, so both lines
saturate at the same E_sum. A 5 cm layer of LAB holds the median lepton. The CSDA range of a 10 MeV electron is 4.95 cm
in PVT (NIST ESTAR), which is 5.7 cm of LAB.

This agrees with the earlier studies: "5 cm is a calorimeter and 2 cm is not" (`lnl/FEASIBILITY_SIM.md` §9), and the
Geant4 two-arm study, where the working liquid cells are worth a factor of 1.7 to 2.5. The pair toy of `LIQUID_PLAN`
§4 gave a larger factor (4.4) because it fits the pair mass. This estimate only counts.

**Depth beyond 5 cm buys cosmic rejection, not signal** (§5).

### 4.2 The front window

The window is dead material in front of the liquid. Table 4 shows what it costs.

*Table 4. Relative beam days as a function of the acrylic window thickness, 8 cm of LAB.*

| window [mm] | 0 | 2 | 3 | 4 | 5 | 6 | 8 | 10 |
|---|---|---|---|---|---|---|---|---|
| relative days | 0.93 | 0.96 | 1.01 | 1.04 | 1.10 | 1.14 | 1.29 | 1.40 |

- A 10 mm window takes about 2.3 MeV from each lepton, and the E_sum peak moves from 12.7 to 8.7 MeV. The mean loss can
  be corrected. The spread of the loss cannot, and it mixes the two lines.
- **The window should be 3 to 4 mm.** Each further mm costs 4 to 6 %.
- **Dylan's idea of plastic-scintillator walls (`LIQUID_PLAN` §9c) can gain at most 7 %.** This is the difference
  between a 3 mm window (1.00) and no window at all (0.93). No test of PVT or polystyrene in LAB was found in the
  literature, and the suppliers advise protecting PVT from organic solvents. We therefore do not pursue it.

A 3 mm acrylic window cannot span 58 cm by itself. For a cell standing upright the pressure at the bottom is about
5 kPa. Daya Bay limited the long-term stress of acrylic in contact with scintillator to 5 MPa (arXiv:1202.2000). Our
rough plate estimate gives about 6 MPa for a 3 mm window supported every 15 cm, and about 3.4 MPa for 4 mm. **The
window therefore needs ribs every 12 to 15 cm, or 4 mm.** These are textbook plate formulae, to be checked by whoever
builds the cell. For a top or bottom arm the liquid is only 8 cm high and the load is 7 times smaller.

### 4.3 Coverage

*Table 5. Relative beam days as a function of the T1 sub-slab (see §2 for what the sub-slab stands for).*

| T1 sub-slab | 50 × 50 | 60 × 60 | 70 × 70 | 78 × 80 |
|---|---|---|---|---|
| X17 acceptance of the sub-slab (T1, `TRIGGER_OPTIONS` §2) | 7.6 % | 12.0 % | 14.0 % | 14.4 % |
| relative days, LAB 8 cm | 2.03 | 1.20 | 0.99 | 0.97 |
| relative days, LAB 5 cm | 2.12 | 1.17 | 0.98 | 0.95 |

The days follow the acceptance. A face that loses 14 % of the pairs costs 20 % more days, and a deeper layer does not
give this back. **With a fixed volume of liquid, the face comes first and the depth second, down to 5 cm.** For LNL
the face that covers the wall is the planned 58 × 58 cm. A larger face gains 2 to 3 %.

### 4.4 Light and the number of PMTs

*Table 6. Relative beam days as a function of the energy response, 8 cm of LAB.*

| response (stochastic term as light yield, constant term) | relative days |
|---|---|
| 100 pe/MeV, 3 % | 1.00 |
| 25 pe/MeV, 5 % (used everywhere else) | 1.00 |
| 10 pe/MeV, 5 % | 1.00 |
| 8 pe/MeV, 15 % | 1.01 |
| 4 pe/MeV, 20 % | 1.01 |

In a counting analysis the energy resolution does not matter in this range. The spread of E_sum is set by the energy
lost before the calorimeter (about 3 MeV between the 16th and 84th percentiles), not by the light.

We do not take this as final. The pair-mass toy of `LIQUID_PLAN` §4 found 0.71 times the days between 10 and 20
pe/MeV, because the mass uses the energy asymmetry. The Geant4 reach fit must decide. The consequence for the design
is still clear:

- **Every design here should reach 10 to 20 pe/MeV with two tubes per arm.** The Geant4 light study
  (`nTof_x17/ntof_liquid_study/FINDINGS.md` item 10) gives 340 pe/MeV at nominal scale for an 18 cm wide, 8 cm deep
  bar with a 2" tube at each end. A 58 cm wide cell with one 2" tube per end has about a third of that coverage, so
  about 100 pe/MeV at nominal scale (our estimate, not simulated). Published bars read at both ends give 76 to 420
  pe/MeV (KARMEN, an EJ-299 bar; references in §7.3).
- **PMTs are therefore the place to save money.** Two tubes per arm instead of four changes nothing in Table 6. Four
  arms then need 8 tubes, which is the number that can be borrowed.
- The response across a 58 cm wide cell with one tube per end is not uniform. The Micromegas give the hit position, so
  a cosmic map can correct it, as for the plates (`TRIGGER_OPTIONS` §8.4). Slot 1 can measure this (recommendation 2).

## 5. Cosmic muons

ATOMKI separates cosmics by energy. Their E detectors are EJ-200 blocks of 82 × 86 × 80 mm. Above 25 MeV of E_sum
they see only cosmics, and they use this region to normalise a beam-off spectrum that they subtract (arXiv:1910.10459,
2104.10075). A veto of 12 paddles above the set-up removes half of the cosmics. The Hanoi set-up has no veto and
places its two telescopes below the horizontal.

Table 7 shows the same method for our stack.

*Table 7. Cosmic coincidences per day in the E_sum window of each option (straight-line model, both Micromegas and
both walls crossed). "Pointing" is an ideal 15° cut.*

| option | horizontal pair, no pointing | vertical pair, no pointing | fraction left after pointing |
|---|---|---|---|
| all coincidences (no E_sum cut) | 2.95 × 10⁴ | 4.2 × 10⁵ | 29 % / 18 % of the row |
| PVT plate 2 cm or LAB 2 cm | 2.95 × 10⁴ | 4.2 × 10⁵ | 100 % in the window |
| LAB 5 cm | 890 | 10,500 | 1.6 % |
| PVT plate 5 cm | 400 | 3,800 | 0.8 % |
| PVT plate 6 cm | 46 | 320 | 0.2 % |
| LAB 8 cm | 24 | 52 | 0.2 % |
| LAB 5 cm + 2 cm PVT behind, energies added | 0 | 28 | < 0.01 % |
| the same, with the back plate as a veto | 0 | 0 | 0 |

- **Each cm moves the muons up by about 4 MeV of E_sum and leaves the signal where it is.** With 7 to 8 cm of LAB,
  fewer than 50 muons per day stay in the window for the horizontal pair, and 50 to 300 for the vertical pair, before
  any pointing cut. The pointing cut then removes most of these.
- **With 5 cm of LAB the window still holds 1.6 % of the pointing muons.** For the horizontal pair this is about 2
  cosmics per day against about 260 beam pairs, so it does not matter. For the vertical pair it is about 20 per day
  (+8 % in days). With 5 cm the pointing cut is therefore still needed on vertical arms.
- **A veto layer behind the calorimeter is not needed for these muons.** In the model the energy has already removed
  them. A pair almost never fires both back layers (0.0 % of the X17 pairs have more than 1 MeV in both), so a veto
  would cost no signal. We would add one only if Geant4 shows cosmic events in the window that are not through-going
  muons (showers, knock-on electrons, stopping muons). The model cannot see these.
- **Keep the whole range on scale, as ATOMKI does.** The PMT gain and the digitizer range should hold a 40 to 50 MeV
  two-arm muon. The muon peak then normalises the beam-off subtraction, and it is a calibration point at 14 to 16 MeV
  per arm. This costs nothing.
- **Is it necessary?** In the Geant4 two-arm study the cosmics are about 30 % of the selected background for the
  horizontal pair and about 80 % for the vertical pair, with the 2 cm liquid cells. So yes for any vertical arm, and
  it comes for free with the depth that the γ₁ pairs already require.

## 6. The γ background

A thicker calorimeter sees more photons. Table 8 gives the rate per arm for 10⁶ photons per second emitted by the
target, for photons that come from the target.

*Table 8. Pulses per second in one arm's calorimeter per 10⁶ photons per second emitted (58 × 58 cm face at 37 cm,
12 % of 4π; γ toy, walls ignored).*

| option | 478 keV, > 0.1 MeV | 478 keV, > 0.5 MeV | 17.6 MeV, > 1 MeV | 17.6 MeV, > 2.5 MeV |
|---|---|---|---|---|
| PVT plate 2 cm (70 × 60) | 18,600 | 0 | 3,900 | 2,300 |
| LAB 5 cm | 30,800 | 0 | 7,500 | 6,200 |
| PVT plate 5 cm | 34,900 | 0 | 8,700 | 7,400 |
| LAB 8 cm | 46,100 | 0 | 12,100 | 10,700 |
| PVT plate 8 cm | 51,300 | 0 | 14,000 | 12,600 |

**At LNL** the target emits about 1.0 × 10⁷ photons per second of 478 keV at 1.10 MeV and 1 µA
(`lnl_x17/slot1_feasibility/GAMMA_478_ESTIMATE.md`), and of the order of 10⁴ photons per second from ⁸Be.

- **478 keV:** 0.3 MHz per arm for 5 cm of LAB and 0.46 MHz for 8 cm. Every pulse is below the Compton edge at
  0.311 MeV. In a 200 ns gate there are 0.06 to 0.09 such pulses, which adds about 60 keV rms to an arm energy of
  7 MeV. This is negligible. At 4 µA the rates are four times higher and the conclusion holds. The condition is that
  any threshold on the calorimeter sits above 0.5 MeV. The SINGLE trigger (wall AND calorimeter) should use 1 MeV or
  more.
- **⁸Be photons:** about 75 to 120 Hz per arm above 1 MeV. A photon almost never fires the 3 mm wall, so these pulses
  do not trigger. Their chance to fall in the gate of a real pair is about 10⁻⁵.
- **The danger is a calorimeter in the PAIR trigger**, as run R11 showed (γ₁ pairs × 7). The walls alone make the
  trigger, and the thick layer only measures.
- A liquid cell and a plastic plate of the same depth differ by 15 % (the density). The liquid's slower light does not
  matter at these rates.

**At a facility with many high-energy photons** the picture changes. Each 10⁶ photons per second of 15 to 18 MeV give
7 to 14 kHz per arm above 1 MeV. The Birmingham target would give of the order of 10⁸ Hz per arm, which no single cell
can take. There the calorimeter would have to be split into bars matched to the wall bars, shielded, or thinned. We
have not studied this here; it belongs to the facility study (`TRIGGER_OPTIONS` §8.6).

## 7. Cost

### 7.1 Where the money goes

*Table 9. Cost model (EUR, low / central / high, no labour, no VAT). `scint_options.py` `cost()`.*

| item | value | basis |
|---|---|---|
| glued cast-acrylic cell, one per arm | 300 / 800 / 2,000 | material ~€60–160 (cast sheet 3 mm €55/m², 5 mm €83/m², 10 mm €161/m², acrylglas-shop.com, Dec 2026); the rest is workshop time; lnl_x17 budgets €625 per bar, no quote |
| wrap | 60 / 150 / 300 per m² | `costs.py` |
| light-tight housing | 300 / 800 / 2,000 per arm | `costs.py` |
| liquid handling (grease, nitrogen, filling, storage) | 700 / 1,400 / 2,300 once; tray 100–300 per arm | lnl_x17 `test_items.py` |
| LAB beyond the 70 L | 3 / 15 / 100 per litre | bulk LAB ~€2/L (Intratec 2026, snippet); reagent grade ~€100/L; no small-lot quote |
| raw PVT plate | 0.064 / 0.064 / 0.50 per cm³ | `costs.py` (central = Pierfrancesco's plan); TNE milled EJ-200 €0.26/cm³ shown separately |
| plate finishing, guides, housing | as `costs.py` `piece_cost_diy` | |
| PMT beyond the 8 borrowed | 300 / 600 / 1,200 + channel 0 / 1,400 / 2,200 | `costs.py` economy 2" tube; HV and digitizer share |

- **A liquid cell costs about the same whatever its depth.** The container, the housing and the handling make the
  price, not the litres.
- **A plate's cost is the raw scintillator.** A 58 × 58 × 5 cm plate is 16.8 L: about €1.1k at Pierfrancesco's price,
  €4.4k at TNE's and €8.4k at CERN's. Published Eljen prices for finished pieces are $170 to $530 per litre (2014–2017
  quotes), which supports the TNE level rather than the low one.
- **Every option that needs more than 8 tubes pays about €2k per extra tube with its channel.** This is why the
  two-bar design costs €28k for four arms and the one-cell design €10k.
- The lnl_x17 budget prices its two-bar liquid set-up at about €7k above the small plastics (critical items €22.3k
  against €15.2k). Our €5k to €6k for the same hardware leaves out the holders and the prototype.
- **The largest saving against the present plan is in the PMTs of the four-arm case.** `lnl_x17/planning/reach_cost.py`
  (8 Dec) prices the four-arm liquid at +€51k for 5 cm (three bars per arm, 24 tubes; +€16k if 16 tubes are lent) and
  at +€124k for 8 cm with 32 new 3" tubes. One cell per arm with one tube per end is about +€9k to +€10k, with the 8
  borrowed tubes. Whether one tube per end is enough is the open point of §4.4.
- The same table gives the liquid 5.4 times fewer days than the four small plastics for two arms (216 against 40 days,
  a toy scaling). This estimate gives 3.8 times.

### 7.2 What the liquid is worth

The 70 L replace 67 L of plastic in four arms. At the three plate prices this is €4k, €18k or €34k of raw
scintillator. Against this stand the cells (about €3k for four), the liquid handling (about €2k) and the risk of a
leak over the target.

In the cost model the liquid is cheaper at every plate price. At Pierfrancesco's price the difference is about €1.1k
per arm, and it comes from the two fishtail light guides of a plate (€1.2k), which a cell with tubes on its end
windows does not need. A 5 cm plate could also take a 2" tube directly on its edge. In that case the plate and the
cell cost the same at Pierfrancesco's price. At TNE's price the liquid saves about €4.5k per arm, and at CERN's price
about €8k. **The liquid is therefore a clear asset only if the raw plates cost well above €0.1/cm³.** The pending TNE
quote decides this.

The liquid has its fluors (co-proponents' replies of 8 Dec, `lnl_x17/README.md`), so nothing has to be added. For
bought LAB the fluors are cheap: 2.5 g/L of PPO costs €2 to €8 per litre (Thermo €90 per 100 g; TCI €302 per 100 g),
and 5 g of bis-MSB (€75 to €145) is enough for more than 1,000 L.

### 7.3 Cheaper photodetectors

- **Borrow first.** The 8 tubes of the small plastics can be borrowed again (Pierfrancesco).
- **(ask) INFN KM3NeT groups** for spare 3" Hamamatsu R12199 tubes. INFN bought 15,000 of them at €147 each in 2013
  (TED notice 027597-2014). We found no public statement on spares.
- **Used tubes.** Asking prices on the surplus market: a 3" R6233 at $120, a 2" R6231 kit at $245, a 3" XP5312 with
  divider at C$316 (search snippets, Dec 2026). New 2" assemblies were quoted at $600 to $1,050 in 2013–2015
  (Hamamatsu R13435, R9779; Rutgers MUSE quotes).
- **SiPMs do not help here.** Large SiPMs cost $70 to $600 per cm² (Broadcom, onsemi, Hamamatsu list prices), and a 2"
  photocathode is 16 cm². They would only pay with wavelength-shifting light collectors, which is a development of its
  own (§8, R5).
- Light yields of bars read at both ends: 141 pe/MeV bare and 421 pe/MeV wrapped for a 5.5 × 5.5 × 50 cm EJ-299 bar
  (arXiv:2405.19573); at least 76 pe/MeV for the 18 × 18 × 350 cm KARMEN liquid modules (hep-ex/9706023); 850 pe/MeV
  for the PROSPECT liquid segments (arXiv:1805.09245).

## 8. The ideas, kept and dropped

**Kept.**

- K1. **One cell per arm instead of bars.** A cell needs fewer walls, fewer joints and fewer tubes. The seam of the
  two-bar design costs only 1 %, so the gain is in cost and in work.
- K2. **A 3 to 4 mm window on ribs** (§4.2).
- K3. **5 cm on four arms from the 70 L** (§9).
- K4. **One tube per end, tested in slot 1**, so that 8 tubes can read four arms (§4.4).
- K5. **The cosmic peak kept on scale** for the calibration and the beam-off normalisation (§5).
- K6. **Cast acrylic only, annealed joints, PTFE or Viton seals.** SNO+ found no change of stressed cast acrylic after
  11 years in LAB (arXiv:2104.11687). Eljen lists extruded acrylic as unsafe for its liquids. The glue joints are the
  known weak point: most of the STEREO acrylic walls lost tightness at the joint (arXiv:1804.09052). The reflector
  stays outside an air gap. Tyvek was dropped by one group for compatibility with the liquid, which does not concern
  a wrap outside the acrylic.

**Dropped.**

- R1. **A thin, wide liquid layer (2 cm).** Twice the days (Table 3).
- R2. **Liquid in front and a plastic plate behind** (the ΔE–E order, or its reverse of 9 Dec). The plate changes the
  days by 1 % and adds €8k for two arms and €32k for four. The SiPM wall is already the thin layer.
- R3. **Liquid in off-the-shelf square acrylic tubes.** Clear square tubes of 60 mm or more are not stocked in Europe
  (one German extruder makes 90 to 170 mm to order). They are extruded, the 6 seams per arm cost 14 % in days, and
  each tube needs its own PMT.
- R4. **Three thin plates read separately** (a range stack). Same days as one thick plate, three times the PMTs.
- R5. **Wavelength-shifting fibres or tubes with SiPMs in the liquid.** It works: a white PVC box with fibres and 4
  PMTs gave about 9 pe/MeV (arXiv:2605.15739), the LiquidO prototype 48 pe/MeV (arXiv:2610.18849), and the SHiP veto
  reads 120 × 80 × 25 cm LAB cells with two wavelength-shifting tubes (arXiv:2311.07340). For two to four arms with
  borrowed PMTs it saves nothing and costs development time. It would matter for a much larger system.
- R6. **Plastic-scintillator walls for the liquid.** At most 7 % (§4.2), with unknown chemistry.
- R7. **A white-lined or PTFE-lined metal tank with PMTs on the back.** A PTFE liner gives good light in a deep cell
  (SHiP, arXiv:2503.10250), but a metal front is no thinner than 3 mm of acrylic, and PMTs on the back face give a
  40 to 60 % non-uniform response (`TRIGGER_OPTIONS` §4).
- R8. **A veto layer behind or a paddle roof above**, until Geant4 shows that something is left (§5). If one is ever
  needed, extruded polystyrene bars with a fibre are the cheap way: $10 to $30 per kg, and more than 100
  photoelectrons per muon in the 5 × 2 cm Mu2e bars (arXiv:1709.06587).
- R9. **More light (3" tubes, more tubes)** before the Geant4 reach fit says that the resolution matters (§4.4).

## 9. How to use the 70 L

| use | litres | comment |
|---|---|---|
| slot 1: two cells 58 × 58 × 8 cm | 54 | leaves 16 L for the prototype, the risers and losses |
| slot 2: four cells 58 × 58 × 5 cm | 67 | no reserve; 55 × 55 × 5 cm needs 61 L |
| slot 2: four cells 58 × 58 × 8 cm | 108 | about 46 L to buy or to ask for |

- **Slot 1 at 8 cm, slot 2 at 5 cm, is consistent.** The slot 1 cells can be drained, and the liquid refilled into
  5 cm cells. Alternatively the slot 1 cells are built 5 cm deep from the start (34 L) and the other two are added
  later. Table 3 gives the same days for 5 and 8 cm. The 8 cm depth buys the cosmic margin of Table 7, which only the
  vertical arms need.
- **A mixed set is possible for four arms:** 8 cm on the two vertical arms and 5 cm on the two horizontal arms needs
  88 L, so about 25 L more.
- **More LAB is cheap in bulk (about €2 per litre) and we have no small-lot price.** The natural sources are the
  German group that gave the 70 L and the INFN JUNO groups (**ask** Pierfrancesco). The fluors are in §7.2.
- Two questions of `LIQUID_PLAN` §1 stay open: where the liquid is, and how it was stored.

## 10. Next steps

1. **Prototype cell** (already planned for mid-February as a bar): build it with a 3 to 4 mm ribbed window. Measure
   the photoelectrons per MeV with two tubes and with one tube per end, the position response, and the tightness under
   the full liquid height for some weeks.
2. **The TNE raw-plate quote** (Gervino). It decides between the liquid and the plates for slot 2 (§7.2).
3. *(Done 11 Dec: run R12, `lnl_x17/liquid/CELL_DESIGN.md` §11.)* **One Geant4 run** to replace this estimate (MX17_Full_Geant, lxplus): the LNL two-arm geometry with (a) a 58 × 58 ×
   8 cm LAB cell behind a 3 mm acrylic window, (b) the same at 5 cm, (c) a 5 cm PVT plate; X17, the 18.15 and 15.1 MeV
   pairs, the ⁸Be photons and the L15 cosmics; wall-only PAIR trigger. It answers what this note cannot: the cosmic
   events that are not through-going muons, the value of the resolution in the reach fit, and the absolute days.
4. If the liquid is chosen for slot 1: update `lnl_x17/planning/test_items.py` (one cell per arm in place of two bars),
   and the budget baseline, which now prices the small plastics.

## 11. Limits

- The relative days are a counting estimate in one window, with statistics only. The reach fits use shapes and will
  move the absolute numbers. The ranking of thin against thick is supported by Geant4 (the working liquid cells, the
  5 cm plates); the flatness above 5 cm is not yet.
- The depth profiles are those of PVT, cut in PVT-equivalent depth. A dead window is treated as plastic that is not
  read. The front material is that of the ILL cell, not of the LNL target.
- The 15.1 MeV line is simulated as a sharp line. The real γ₁ line is broad, so the real rejection is weaker than in
  Table 2 for every option.
- The seam losses are a straight-line estimate without scattering.
- The cosmic model has through-going muons only. Its pointing cut is ideal; Geant4 gives a stronger rejection for the
  horizontal pair.
- The cosmic normalisation (105 per day, × 1.5 for a wall-only trigger, × 8.4 for the vertical pair) is taken from
  the as-built Geant4 trigger and scaled.
- The γ toy ignores the walls and treats LAB as thinner PVT. The ⁸Be photon rate is an order of magnitude.
- The costs have no quote for the cells, the housing, the LAB or the plates. The window stress numbers are our own
  plate estimates.
- The prices and the literature values of §7 and §8 come from a web search on 9 Dec 2026. Several are search snippets
  and are marked as such in the text.

## 12. Files

| file | what |
|---|---|
| `scint_options.py` | the whole study; `--quick` for a fast pass, `--post` for the cost table and the figure only (1 min) |
| `out/scint_options.csv` | one row per option: acceptance, E_sum peak, window, efficiencies, cosmics, relative days |
| `out/scint_options_scan.csv` | depth, window and coverage scans (Tables 3–5) |
| `out/scint_options_resolution.csv` | the response scan (Table 6) |
| `out/scint_options_gamma.csv` | γ rates per option and line (Table 8) |
| `out/scint_options_cost.csv`, `out/figures/scint_options.png` (+ `.csv`) | costs and Figure 1 |

Inputs, on the work disk (`$WORK_DATA/x17_facility_search/`): `trig_T1/G1_X17/` (48 MB, from
`lxplus:/eos/experiment/ntof/data/x17/ill/trig/T1/G1_X17/parts/`), `sel_v3/` and `lnl_sel_v3/` (`lnl/sim/fetch_sel.sh`).
Run with `~/PycharmProjects/nTof_x17/.venv/bin/python trigger_scint/scint_options.py`.
