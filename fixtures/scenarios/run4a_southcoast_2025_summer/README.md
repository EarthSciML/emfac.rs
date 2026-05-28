# Scenario 4a — South Coast Air Basin, 2025 Summer (default emissions)

Canonical output of an EMFAC2025 emissions-inventory run identical to
[Scenario 1](../run1_southcoast_2025_annual/) except for
`season_month_value = "Summer"`. Paired with Scenario 4b
(`Winter`, opened separately) for the seasonal-sensitivity demo view.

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
+ season_month_value = "Summer"
```

## Run specification

See [`input/Run4a_SouthCoast_2025_Summer_ers.toml`](input/Run4a_SouthCoast_2025_Summer_ers.toml).

## Outputs

| File | Bytes | Rows |
| --- | ---: | ---: |
| [`output/emission.csv`](output/emission.csv) | 933 042 | 11 859 |
| [`output/ghg.csv`](output/ghg.csv) | 356 519 | — |
| [`output/vmt.csv`](output/vmt.csv) | 40 413 | — |
| [`output/energy_cons.csv`](output/energy_cons.csv) | 25 878 | — |
| [`output/population.csv`](output/population.csv) | 29 136 | — |
| [`output/trips.csv`](output/trips.csv) | 29 078 | — |

Filename timestamps stripped for stable diffs.

## Summer vs Annual — South Coast 2025, tons/day

Sum of `emission` over all sub-areas / classes / fuels / processes.

| Pollutant |   Annual |   Summer |    Δ   |
| --- | ---: | ---: | ---: |
| CO    | 1320.095 | 1502.411 | **+13.8 %** |
| NOx   |   95.159 |   87.210 | **−8.4 %** |
| TOG   |   93.265 |   95.762 |  +2.7 % |
| HC    |   86.952 |   89.166 |  +2.5 % |
| ROG   |   83.258 |   85.837 |  +3.1 % |
| NH3   |   17.593 |   17.593 |   0.0 % |
| PM2_5 |    4.467 |    4.467 |   0.0 % |
| PM10  |   11.102 |   11.101 |   0.0 % |
| SOx   |    0.708 |    0.733 |  +3.5 % |

### Summer ROG by process — the evap signature

| Process | tons/day | Description |
| --- | ---: | --- |
| DIURN   | 27.714 | Diurnal evaporative (tank breathing as ambient temp rises) |
| RUNLOSS | 16.000 | Running evaporative |
| STREX   | 15.925 | Start exhaust |
| RUNEX   | 14.608 | Running exhaust |
| HOTSOAK | 10.661 | Hot-soak evaporative (post-trip) |
| IDLEX   |  0.929 | Idle exhaust |

Evap-related processes (DIURN + RUNLOSS + HOTSOAK = **54.4 tons/day**)
dominate ROG in summer — the classic high-RVP-gasoline + warm-temperature
signature.

### What the seasonal diff should look like for a correct port

- **NOx −8 %** in summer: California's summer reformulated gasoline + lower
  combustion-air density at higher ambient temps.
- **ROG +3 %**, with evap processes (DIURN/RUNLOSS/HOTSOAK) > exhaust:
  vapor pressure of summer-grade fuel + warmer tanks.
- **PM2.5, PM10, NH3 unchanged** to 3 decimals: these are temperature-
  independent in EMFAC's model (brake/tire wear and catalyst-byproduct
  NH3 don't carry a seasonal factor).
- **CO +14 %** in summer is **not** the usual cold-start story (that's a
  winter signal); here it's driven by the running-exhaust regime under
  hot ambient conditions for this fleet/year. Pair with Scenario 4b to
  confirm winter shows the cold-start CO uplift instead.

## Reproducing this fixture

See [Scenario 1 README](../run1_southcoast_2025_annual/README.md) for the
end-to-end setup. To reproduce just this run:

1. Open [`input/Run4a_SouthCoast_2025_Summer_ers.toml`](input/Run4a_SouthCoast_2025_Summer_ers.toml)
   in EMFAC's GUI (`File → Open`), click **Run** — ~3 minutes.
2. Strip the `_<14-digit-timestamp>` suffix from the resulting CSV
   filenames to compare against the fixtures here.
