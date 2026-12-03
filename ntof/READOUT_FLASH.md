# A Micromegas readout that survives the n_TOF gamma flash

**Status:** spitball, 2026-12-03. Nothing is designed yet. This note records the question, what the July 2026 data
already tell us, and what to check before anyone designs a board.

## 1. The question (2026-12-03)

Pierfrancesco suggested building a new board to read out the Micromegas TPCs, for a possible return to n_TOF for a
high-energy measurement. The board would have to survive the gamma flash, which DREAM does not. Dylan asked whether
we could design an ASIC and a board ourselves that record waveforms the way DREAM does.

## 2. Why DREAM dies after the flash

The sources are two studies in the sibling repos:
- `~/PycharmProjects/nTof_x17/ntof_july_analysis/flash_charge/HANDOFF_FLASH_CHARGE_2026-08-09.md` (the flash charge);
- `~/PycharmProjects/nTof_x17_DAQ/docs/flash_recovery_run57_HV_map_2026-07-20.md` (the dead time against resist HV).

The resistive-layer HV supply carries the avalanche ion current. Its readback gives the charge that one beam pulse
delivers to each chamber. At the production working point (run_158) this charge is 142 nC for chamber A and 99 nC
for chamber C. Averaged over the 1024 channels of a chamber, this is about 100–140 pC per channel. The DREAM
charge preamplifier has a full scale of 600 fC at most, so one channel sees 160–230 times its full scale. The beam
spot is worse than this average.

The DREAM preamplifier is then pinned against its rail. It stays there until the charge drains through its
feedback, which carries only about 9–90 nA. The drain time is therefore
140 pC / 90 nA ≈ 1.5 ms up to 140 pC / 9 nA ≈ 15 ms.
This agrees with the measured dead time. In run_57 the recovery time is 0.5–25 ms, depending on the resist HV, and
it grows with the charge as t ∝ Q^1.2, with chambers A, B and C on one curve.

So the problem is not that DREAM samples too slowly, or that it records waveforms. The problem is that its input
cannot get rid of ~100 pC quickly.

**Caveat on this estimate.** The 142 nC is the charge integrated over the whole beam cycle, not only the prompt
flash. The handoff warns about this in its comparison with the 930 pC measured on one electrode into 50 Ω over about
1 µs (run 224302). The drain-time argument assumes that most of the charge arrives early. The agreement with the
measured dead time suggests that it does, but this is not shown.

## 3. The requirement for a new front end

The run was at EAR2, about 20 m from the spallation target. There, neutrons of 1–20 MeV arrive about 0.3–1.5 µs
after the flash. At EAR1 (about 185 m) they arrive about 3–13 µs after the flash. A high-energy measurement at
EAR2 therefore needs the front end to be live within about 1 µs of the flash.

Draining ~100 pC in about 1 µs needs a current of about 100 µA. This is roughly 1000 times what DREAM's feedback
carries. A fast reset switch or a clamp at the input of each channel can do this. **Design target: ~100 pC per
channel (more in the beam spot), recovery under 1 µs.** These numbers are first estimates and should be revisited
once the prompt charge per channel is known (§5).

## 4. The options

1. **Our own ASIC: not realistic.** A new mixed-signal ASIC takes several multi-project-wafer submissions, each
   costing tens of k€. It also needs commercial design-tool licences, an experienced analog designer and test
   setups. We estimate 3–5 years, and that is for a group that does this full time. CEA Irfu took years to make AGET
   and DREAM. This does not fit the timescale of a second campaign.
2. **An existing ASIC with better overload behaviour.**
   - VMM3a (ATLAS NSW, available as a ready system through RD51/DRD1). VMM3a gives a time and an amplitude for each
     strip, not a waveform. However, TPC-mode tracking uses the per-strip time, so this may be enough.
   - SAMPA (ALICE TPC) samples waveforms continuously, but chips are hard to get.
   We do not know that either chip survives 100 pC per channel. They would have to be tested at the flash.
3. **A discrete board: plausible.** Each strip gets a charge preamplifier with a fast reset. A multichannel
   commercial ADC digitises it, and an FPGA reads it out. Ultrasound front-end chips (32 channels, ~50 MS/s) are a
   good fit, because they are designed to recover within µs from very large transmit pulses. The difficulty is the
   channel count: 1024 channels per chamber, so about 4096 in total. We estimate this as a 1–2 year job for an
   electronics engineer. This is the realistic version of Pierfrancesco's idea.
4. **Cheap stopgaps.** We could add input clamps in front of DREAM, or ask CEA whether a DREAM setting helps. These
   would shorten the dead time, but probably not to µs.

Cost and time figures in this section are rough estimates, not quotes.

## 5. The open question: is the chamber itself alive after the flash?

About 0.1 nC/cm² per pulse of real avalanche charge reaches the resistive layer and the gas. This charge may lower
the gain of the chamber for some time after the flash, through the voltage drop on the resistive layer and the
space charge in the gas. That would happen whatever electronics read the strips. If the chamber needs 100 µs to
recover, a fast board does not help. We have no measurement of this yet.

We can check this before anyone designs anything:
1. Some Micromegas electrode signal was recorded into 50 Ω on the fast n_TOF digitisers (1 GS/s). These are the
   930 pC (run 224302, MMB) and 278 pC (run 224327, MMA) measurements cited in §2. If those waveforms extend past
   the flash, they may show whether real hits appear a few µs later. Dylan started a better analysis of the n_TOF
   data in another session (2026-12-03) to answer this.
2. If those waveforms don't settle it, read a few strips on the n_TOF digitisers the next time we have beam.
3. Measure the prompt charge per strip in the beam spot. This sets the real design target in §3.

## 6. Recommendation (2026-12-03)

- Do not design an ASIC.
- If a board is built, build it from existing chips or discrete parts. The design target is ~100 pC per channel
  and recovery under 1 µs.
- Before designing it, confirm that the chamber itself is live a few µs after the flash (§5).
