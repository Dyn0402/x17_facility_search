# P2 (MESA, Mainz) request: a ~1 MeV neutron source at "10^11" (2026-12-09)

The P2 experiment asked whether we know a neutron facility at ~1 MeV and 10^11. The units were not given.
Dylan emailed them the ranked list below on 2026-12-09. No follow-up is pending on our side.

## How we read the request

"1 MeV" with a bare 10^11 is most likely a radiation-damage fluence, 10^11 n_eq/cm² (1 MeV neutron equivalent).
That fluence is small, and an irradiation position at a TRIGA reactor reaches it in seconds to minutes.
If they mean a real flux of 10^11 n/cm²/s at ~1 MeV, only Birmingham delivers it, with the sample ~5 cm from the
Li target (4.8e12 n/s/sr at 0°, `birmingham/FACILITY.md`). We asked P2 which reading they mean.

## The list as sent

```
1. Birmingham High Flux Neutron Facility (UK): 0.1-1.1 MeV neutrons, >3e13 n/s, ~2e11 n/cm2/s at 5 cm from the target. Best match, user facility.
2. JSI TRIGA, Ljubljana (SI): standard site for 1 MeV-equivalent damage tests. Reaches 1e11 n_eq/cm2 in seconds to minutes.
3. TRIGA Mainz (DE): on site at Mainz. Should reach 1e11 n_eq/cm2 quickly in an in-core position.
4. FRM II MEDAPP, Garching (DE): fission spectrum, 3e8 n/cm2/s. Reactor off since 2020.
5. D-D neutron generators (Phoenix class, US): 3e11 n/s at 2.45 MeV. No user programme, purchase only.
6. AMANDE, Cadarache (FR): clean 1 MeV mono-energetic beam. Only ~6e8 n/s, so suited to calibration.
7. FRANZ, Frankfurt (DE): ~7e10 n/s design, but keV neutrons and not yet running at full energy.
8. SARAF LiLiT (IL): ~3e10 n/s, keV neutrons.
9. GELINA, Geel (BE): 1e12-1e13 n/s, but a pulsed white spectrum with little near 1 MeV.
10. CSNS Back-n (CN): spectrum peaks near 1 MeV, but only ~3e7 n/cm2/s.
11. GANIL NFS (FR): white spectrum, little flux near 1 MeV.
12. LANSCE WNR (US): ~5e6 n/cm2/s, mostly above 1.5 MeV.
```

## Sources

- Items 1 and 4-12 come from `facilities.csv` and the facility studies in this repo.
- The Ljubljana and Mainz in-core numbers (items 2, 3) are from memory. Our survey only looked at TRIGA beam ports,
  so these two are **not verified**.
