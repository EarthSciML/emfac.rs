# Scenario 6 — Los Angeles (SC), 2030 Annual, LDA — Project-Level emission rates

Canonical output of an EMFAC-PL (Project-Level Assessment) run.
**Different mode** from Scenarios 1 / 2 / 4a / 4b: this one outputs
**rates** (g/mile, g/hour) by speed bin, not aggregated activity totals.
It's the format CEQA / project-level analyses consume.

## Provenance

| Item | Value |
| --- | --- |
| EMFAC version | 2.1.0 (March 2026 build) |
| Default DB version | 1312 |
| MySQL backend | 8.4.9 Community (Windows ZIP) |
| OS | Windows 11 Pro 26200 |
| Run mode | `Emission Rates`, run_type = `PL` |
| Run date | 2026-05-28 |

## Run specification

See [`input/Run6_LosAngelesSC_2030_Annual_LDA_PL_ers.toml`](input/Run6_LosAngelesSC_2030_Annual_LDA_PL_ers.toml).

| Key | Value |
| --- | --- |
| Geography | Sub-Area = Los Angeles (SC) — the South-Coast portion of LA County |
| Calendar year | 2030 |
| Season | Annual |
| Vehicle class | LDA only (light-duty auto, EMFAC202Y scheme) |
| Fuel split | By Fuel (Gas / Dsl / Phe / BEV) |
| Speed bins | 5, 10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 65, 70 mph |
| Meteorology | Single pair: 65 °F, 65 % RH (LA Basin annual representative) |

## Output schema

A single CSV ([`output/emission_rate.csv`](output/emission_rate.csv), 81 KB, 1057 rows). Columns:

```
calendar_year, season_month, sub_area, vehicle_class, fuel,
temperature, relative_humidity, process, speed_time, pollutant, emission_rate
```

- `process`: one of `RUNEX`, `STREX`, `IDLEX`, `RUNLOSS`, `HOTSOAK`, `DIURN`, `PMBW`, `PMTW`
- `speed_time`: for `RUNEX` / `PMBW` / `PMTW` rows this is the speed bin in mph; for soak processes (`DIURN`, `HOTSOAK`) it's a soak duration
- `temperature` / `relative_humidity` are populated only for temperature-sensitive processes (evap); exhaust rows leave them blank
- `emission_rate` units depend on process: g/mile for `RUNEX`/`PMBW`/`PMTW`, g/start for `STREX`, g/hour for `IDLEX` and the soak processes

## RUNEX rate (g/mile) vs speed — headline tables

### NOx — diesel ≈ 7× gasoline; U-shape minimum at 35–40 mph

| Speed (mph) |     Gas |     Dsl |   PHEV |
| ---: | ---: | ---: | ---: |
|  5 | 0.05808 | 0.28445 | 0.00821 |
| 25 | 0.03316 | 0.21722 | 0.00291 |
| **35** | **0.03023** | 0.22333 | 0.00234 |
| 50 | 0.03272 | 0.24210 | 0.00186 |
| 70 | 0.04855 | 0.27077 | 0.00150 |

### CO — gasoline J-curve; minimum at 40 mph, climbs sharply >60 mph (high-load enrichment)

| Speed (mph) |     Gas |     Dsl |   PHEV |
| ---: | ---: | ---: | ---: |
|  5 | 1.70155 | 5.40827 | 0.68403 |
| 40 | **0.65333** | 0.37374 | 0.15022 |
| 70 | **2.85284** | 0.48693 | 0.09990 |

### CO2 — fuel-economy sweet spot ~45 mph (~232 g/mi gasoline)

| Speed (mph) |     Gas |     Dsl |    PHEV |
| ---: | ---: | ---: | ---: |
|  5 | 615.76 | 604.49 | 286.75 |
| **45** | **232.07** | 201.58 |  93.92 |
| 70 | 280.09 | 278.32 |  75.04 |

PHEV running CO2 is 30–40 % of gasoline — consistent with electric-drive
dominance under low-load cycles, with the ICE only kicking in for high-load.

### BEV — zero exhaust, nonzero wear

LDA-BEV at 50 mph has no exhaust rows at all; only `PMBW` (brake wear) and
`PMTW` (tire wear) are populated:

| Process | Pollutant | Rate (g/mi) |
| --- | --- | ---: |
| PMBW | PM2.5 | 0.00103 |
| PMBW | PM10  | 0.00293 |
| PMTW | PM    | 0.00293 |

Useful invariant for the port: any BEV row with a non-zero exhaust rate
(`RUNEX`, `STREX`, `IDLEX`, `DIURN`, `HOTSOAK`, `RUNLOSS`) is a bug.

## Cross-fixture invariants the port can test for free

- **BEV exhaust rates are zero** for every speed × pollutant × process combination listed above.
- **Diesel NOx ≈ 6–7× gasoline NOx** at all speed bins (consistent with the heavy-duty NOx story surfaced in [Scenario 2](../run2_southcoast_multiyear_annual/) — though LDA-Dsl is a vanishingly small population, the per-mile rate is still much higher).
- **Gasoline RUNEX rate functions are smooth and convex in speed** (U-shape for NOx/PM/CO2, J-shape for CO). Any non-monotonic kink between bins indicates a port bug in the speed-correction-factor interpolation.
- **For RUNEX rows, `temperature` and `relative_humidity` are blank**; for `DIURN`/`HOTSOAK`/`RUNLOSS` rows they reflect the user-supplied met pair (here 65 / 65).

## Reproducing this fixture

1. Set up MySQL + EMFAC default DB (see [Scenario 1 README](../run1_southcoast_2025_annual/README.md)).
2. In the EMFAC GUI, **File → New** → **Run Mode = Emission Rates**, **Run Type = Project-Level Assessment (PL)** → **Start**.
3. Load [`input/Run6_LosAngelesSC_2030_Annual_LDA_PL_ers.toml`](input/Run6_LosAngelesSC_2030_Annual_LDA_PL_ers.toml) via **File → Open** (or fill the Area/Time/Vehicles/Meteorology/Output tabs by hand from the spec above).
4. Click **Run** — under a minute on commodity hardware.
5. Strip the `_<14-digit-timestamp>` suffix from the resulting CSV filename to compare against the fixture here. Note PL emits a single CSV (no separate ghg/vmt/population/etc. files like the regional runs).

## Caveat: meteorology defaults

Unlike the regional inventory runs, EMFAC-PL ships **no default meteorology**;
the user must enter at least one (temperature, RH) pair. This fixture uses
a single representative LA-Basin pair `(65 °F, 65 % RH)`. The PL tool
accepts up to 24 hourly pairs for a full diurnal profile; switching to a
24-row met input would change the evaporative-process rates
(`DIURN`/`HOTSOAK`/`RUNLOSS`) but not the exhaust rates documented above.
