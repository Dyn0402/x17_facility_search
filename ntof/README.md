# ntof/: a return to CERN n_TOF

This directory holds studies for a second n_TOF campaign with the MX17 apparatus, for example a high-energy
measurement. The 2026 data analysis itself lives in `~/PycharmProjects/nTof_x17`.

## Read this first (2026-12-03)

- `READOUT_FLASH.md`: can we build a Micromegas readout that survives the gamma flash, unlike DREAM?
  DREAM's preamplifier is saturated by ~100 pC per channel from the flash and drains it at 9–90 nA, so it is dead
  for 1–25 ms. A new front end must drain that charge in about 1 µs. Our own ASIC is not realistic. A board built
  from existing chips or discrete parts is plausible. The open question is whether the chamber itself is live
  µs after the flash. That is being checked in the n_TOF data.
