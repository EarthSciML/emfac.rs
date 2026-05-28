# Scenario 4b — South Coast Air Basin, 2025 Winter (default emissions)

Canonical output of an EMFAC2025 emissions-inventory run identical to
[Scenario 1](../run1_southcoast_2025_annual/) except
`season_month_value = "Winter"`. Pair with
[Scenario 4a](../run4a_southcoast_2025_summer/) for the
seasonal-sensitivity validation view.

## Provenance

| Item | Value |
| --- | --- |
| EMFAC version | 2.1.0 (March 2026 build) |
| Default DB version | 1312 |
| MySQL backend | 8.4.9 Community (Windows ZIP) |
| OS | Windows 11 Pro 26200 |
| Run mode | Emissions Inventory, `run_type = "Default"` |
| Run date | 2026-05-28 |

The run spec is byte-identical to Scenario 1's other than the season field:

```diff
- season_month_value = "Annual"
+ season_month_value = "Winter"
```

## Run specification

See [`input/Run4b_SouthCoast_2025_Winter_ers.toml`](input/Run4b_SouthCoast_2025_Winter_ers.toml).

## Outputs

| File | Bytes | Rows |
| --- | ---: | ---: |
| [`output/emission.csv`](output/emission.csv) | 933 070 | 11 859 |
| [`output/ghg.csv`](output/ghg.csv) | 356 422 | — |
| [`output/vmt.csv`](output/vmt.csv) | 40 413 | — |
| [`output/energy_cons.csv`](output/energy_cons.csv) | 25 878 | — |
| [`output/population.csv`](output/population.csv) | 29 136 | — |
| [`output/trips.csv`](output/trips.csv) | 29 078 | — |

Filename timestamps stripped for stable diffs.

## Annual vs Summer vs Winter — tons/day, South Coast 2025

Sum of `emission` over all sub-areas / classes / fuels / processes.

| Pollutant |   Annual |   Summer |   Winter | Winter − Summer |
| --- | ---: | ---: | ---: | ---: |
| CO    | 1320.095 | 1502.411 | 1264.394 | **−238.017** |
| NOx   |   95.159 |   87.210 |   94.393 |    +7.182 |
| TOG   |   93.265 |   95.762 |   94.411 |    −1.351 |
| HC    |   86.952 |   89.166 |   88.041 |    −1.125 |
| ROG   |   83.258 |   85.837 |   84.405 |    −1.432 |
| NH3   |   17.593 |   17.593 |   17.593 |     0.000 |
| PM2_5 |    4.467 |    4.467 |    4.468 |    +0.001 |
| PM10  |   11.102 |   11.101 |   11.102 |    +0.001 |
| SOx   |    0.708 |    0.733 |    0.700 |    −0.032 |

### CO by process — the cold-start signature

| Process | Summer | Winter | W − S |
| --- | ---: | ---: | ---: |
| **STREX** (cold start) |  154.15 |  **183.74** | **+29.59** |
| RUNEX (running exhaust) | 1335.00 | 1066.70 | −268.30 |
| IDLEX (idle exhaust)    |   13.26 |   13.96 |   +0.70 |

Cold-start CO is **+19 % in winter** as the canonical seasonal story
predicts, but it's swamped at the inventory total by a **−20 % drop in
running-exhaust CO** (winter operating-temperature regime). Total winter CO
ends up lower than summer despite the cold-start uplift — a useful
illustration that the seasonal signature lives in the process breakdown,
not in the bottom-line total.

### ROG by process

| Process | Summer | Winter | W − S |
| --- | ---: | ---: | ---: |
| DIURN   | 27.714 | 24.237 | −3.477 |
| RUNLOSS | 16.000 | 16.374 | +0.374 |
| STREX   | 15.925 | 18.201 | +2.276 |
| RUNEX   | 14.608 | 14.543 | −0.065 |
| HOTSOAK | 10.661 | 10.212 | −0.449 |
| IDLEX   |  0.929 |  0.837 | −0.092 |

Evap-related processes (DIURN + RUNLOSS + HOTSOAK) drop from 54.4 → 50.8
tons/day summer → winter — colder tanks vent less vapor. The cold-start
ROG (STREX) goes up in winter, mirroring the CO story.

### What the seasonal pair should look like for a correct port

- **Cold-start uplift in winter for STREX** (CO and ROG): present at the
  process level even when total CO is lower than summer.
- **NOx flips Summer < Annual < Winter** (87 / 95 / 94): summer
  reformulated gasoline knocks down combustion NOx.
- **Evap (DIURN + RUNLOSS + HOTSOAK) is summer-skewed**: 54.4 vs 50.8
  tons/day. Most of the seasonal ROG diff lives here.
- **PM2.5, PM10, NH3 invariant** to 3 decimal places across all three
  season settings — these processes carry no seasonal factor in EMFAC.

## Reproducing this fixture

1. Set up MySQL + EMFAC default DB (see
   [Scenario 1 README](../run1_southcoast_2025_annual/README.md)).
2. In the EMFAC GUI, `File → Open`
   [`input/Run4b_SouthCoast_2025_Winter_ers.toml`](input/Run4b_SouthCoast_2025_Winter_ers.toml),
   then click **Run** — ~3 minutes.
3. Strip the `_<14-digit-timestamp>` suffix from the resulting CSV
   filenames to compare against the fixtures here.
