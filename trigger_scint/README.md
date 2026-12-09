# trigger_scint — fixing the trigger-scintillator acceptance

**Update 2026-12-09 (`SCINT_OPTIONS.md`): the scintillator behind the wall as a series of options, performance against cost.** Scaling estimate on the Geant4 T1 depth profiles (no new run). Depth is what matters: below ~4 cm of LAB or plastic the beam days double, from 5 cm they are flat. Then coverage of the wall's shadow, then a thin front window (10 mm acrylic costs +40 %, 3–4 mm is right). Energy resolution (4–100 pe/MeV), bars against one cell, a plate behind the liquid and a veto layer each change the days by < 10 % in a counting analysis. Thickness removes the through-going cosmics by energy, as at ATOMKI. At LNL the γ rates are harmless if the calorimeter stays out of the PAIR trigger. Recommended: one LAB cell per arm (58 × 58 × 8 cm for two arms, ~€5k, 54 L; × 5 cm for four arms from the 70 L, ~€9k), 3–4 mm ribbed window, the 8 borrowed tubes; fallback 5–6 cm PVT plates (+€2–10k for two arms, set by the pending raw-plate quote). Figure: `out/figures/scint_options.png`.

**Update 2026-12-09 (`TRIGGER_OPTIONS.md` §8.8):** a 70 × 60 × 2 cm plate wants 2 PMTs (one per end; 4 doubles the light but not the uniformity, ~€87k vs ~€40k for four arms with fast 2"). A 2 cm plate is no calorimeter and cannot separate cosmics by energy; 6–8 cm moves the cosmic E_sum to 30–40 MeV (ATOMKI's 8 cm blocks give their 32 MeV peak, arXiv:2612.11335). Arm stack: MM → SiPM wall (trigger, timing) → 6–8 cm calorimeter directly behind; no thin liquid layer in between (it would stop the median lepton). LAB bars need a thin (3–5 mm) front wall.

**Update 2026-11-19: σ_t is measured.** n_TOF beam-off cosmics through arms A and C give **0.52–0.64 ns per arm** for the as-built SiPM walls (0.95 ns for the plastics) with the n_TOF readout (nTof_x17 `ntof_cosmics/results/ac_tof/report.html`; `sipm_wall/measured_timing.py` is what the code reads). The older "n_TOF 5 ns" was the pulse fit under beam, not the detector. The `base` scenario of `bkg_reach.py` now uses it (was 0.5 ns); its outputs are not yet re-run.

Started 2026-10-02. Facility-independent: what it takes to make the MX17
trigger scintillators cover the Micromegas acceptance, for any of the
facilities in this repo. Options compared:
- the n_TOF as-built stack;
- getting the liquid scintillators working;
- large 2 cm plastics;
- 4–10 cm plastics that also do the calorimetry.

The SiPM walls are kept and fully read out in every option.

**Update 2026-10-20 (`TRIGGER_OPTIONS.md` §8):**
- **Build the big plates in-house:** raw cast plates, our own polishing and wrapping, bought custom guides,
  and the 8 borrowed PMTs. Four 78 × 80 × 5 cm plates cost ~€30k (14–68k) instead of ~€82k.
  **2026-11-04 (§8.7):** central stays Pierfrancesco's ~€2k a plate (raw slabs, our own prep): ~€22k, range 14–94k (worst case
  CERN's €0.5/cm³; ~€47k at TNE's milled EJ-200 price, €0.26/cm³). Quotes in
  `budget/quotes/infn_torino_scint_quotes.md`.
- Thickness keeps the response uniform (4–5 % across, ~1.5 % in depth) but costs light per MeV.
  Polystyrene's ~1 m attenuation length is the bigger uniformity risk.
- γ sensitivity:
  - a 5 cm plate fires ×2.4–2.8 as often per γ as a 2 cm one;
  - a 2.5 MeV leg threshold (−6 % signal) removes H-capture and natural γ.
- At the ILL, the B₄C-wrapped 5 cm plate is ×2 better in reach than as built (Geant4).
- Splitting each plate in two halves the singles and the pile-up per channel, for ~€11k.
- **Open: the per-facility γ/neutron follow-up (§8.6).**

**Read `TRIGGER_OPTIONS.md` first.** Headline: the as-built trigger accepts
2.3 % of X17 pairs. Four ~70–80 cm plastics give ~14 % (×6) for ~€80k. At 4–5
cm thick they also give ×7.7 on the ILL Esum > 13 MeV analysis, for ~€90k
(polystyrene) to ~€140k (PVT). The LS route is not worth pursuing. The SiPM
wall, not the Micromegas, sets the cap.

| file | what it is |
|---|---|
| `SCINT_OPTIONS.md`, `scint_options.py` | 2026-12-09: options for the scintillator behind the wall (liquid, plates, stacks), relative beam days, cosmics, γ rates and cost; outputs `out/scint_options*.csv` |
| `STATUS.md` | Run log and handoff: code/branch, lxplus paths, the T0/T1 runs, validation, open items for the next session |
| `TRIGGER_OPTIONS.md` | The write-up: acceptance vs size, thickness and calorimetry, optics/PMT, DAQ, costs, recommendation |
| `analyze.py` | Builds `out/options.csv` and the figures from the acceptance tables, the optics toy and the cost model |
| `costs.py` | Budgetary price model (EUR, low/central/high) with its public reference points |
| `optics_toy.py` | Photon ray-trace: light yield, uniformity and timing vs slab size and PMT readout -> `out/optics.csv`; `--refresh` (thickness, PS/PVT, DIY edges, split bars, depth) -> `out/optics_refresh.csv` |
| `gamma_toy.py` | Compton/pair toy: γ singles per plate vs E_γ, thickness and threshold -> `out/gamma_toy.csv`, `out/gamma_rates.csv` (analytic stand-in) |
| `sim/trig_threshold.py` | Leg-threshold scan and seam fractions for split plates, from the T1 parts -> `sim/accept/thr_*.csv`, `seams.csv` |
| `sim/trig_reduce.py` | Per ROOT file -> per-lepton table (MM entry, 20 SiPM bars, plastic W × L × T grid or as-built plastics + LS) |
| `sim/trig_accept.py` | Acceptance × efficiency for every option and the W × L × T scan -> `sim/accept/` |
| `sim/accept/` | The small outputs copied from EOS (`summary.json`, `scan_{X17,M1}.csv`) |
| `sim/lxplus/` | The condor reduction (`reduce.{sh,sub}`) and the first post-processing driver (`run_accept.sh`; see `STATUS.md`) |

```bash
python trigger_scint/optics_toy.py     # ~3 min -> out/optics.csv
python trigger_scint/analyze.py        # -> out/options.csv, out/figures/*.png (+ .csv)
python trigger_scint/costs.py          # price table
```

Simulation (lxplus):
- **code:** `MX17_Full_Geant`, branch `trigger_plastics` (from `ill`), which
  adds `--big-plastic U V T`, `--no-ls` and `--sipm-readout N SHIFT`;
- **clone:** `/afs/cern.ch/work/d/dneff/git/x17_trig/`;
- **runs:** `submit_ill.py --run T0|T1 --config G1 --mode pairs`, 10 × 100k
  per channel;
- **outputs:** `/eos/experiment/ntof/data/x17/ill/{T0,T1}/G1_{X17,M1}/`,
  reduced parts and acceptance in `/eos/experiment/ntof/data/x17/ill/trig/`.

Figures use the house style vendored in `../ill/figstyle.py`.
