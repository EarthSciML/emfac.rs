# Scenario 2 — South Coast Air Basin, Multi-Year Trend (2025/30/35/40/45, Annual)

Canonical output of an EMFAC2025 emissions-inventory run over five calendar
years on the South Coast Air Basin, holding all other parameters at the
defaults from [Scenario 1](../run1_southcoast_2025_annual/).

This single fixture covers three of the planned validation views:

| Demo view | How |
| --- | --- |
| Multi-year trend | groupby `calendar_year`, sum `emission` per pollutant |
| Vehicle-category breakdown | groupby `vehicle_class` within any year |
| Fuel-technology share | groupby `fuel` within any year |

So `output/emission.csv` here is the source of record for runs 2, 3, and 5
of the demo plan.

## Provenance

| Item | Value |
| --- | --- |
| EMFAC version | 2.1.0 (March 2026 build) |
| Default DB version | 1312 |
| MySQL backend | 8.4.9 Community (Windows ZIP) |
| OS | Windows 11 Pro 26200 |
| Run mode | Emissions Inventory, `run_type = "Default"` |
| Run date | 2026-05-28 |

The only differences from [Scenario 1](../run1_southcoast_2025_annual/)
are `cal_year_list = [2025, 2030, 2035, 2040, 2045]` and the resulting
output volume.

## Run specification

See [`input/Run2_SouthCoast_MultiYear_Annual_ers.toml`](input/Run2_SouthCoast_MultiYear_Annual_ers.toml).

## Outputs

| File | Bytes | Rows |
| --- | ---: | ---: |
| [`output/emission.csv`](output/emission.csv) | 4 717 508 | 59 770 |
| [`output/ghg.csv`](output/ghg.csv) | 1 421 235 | — |
| [`output/vmt.csv`](output/vmt.csv) | 224 825 | — |
| [`output/energy_cons.csv`](output/energy_cons.csv) | 146 892 | — |
| [`output/population.csv`](output/population.csv) | 161 854 | — |
| [`output/trips.csv`](output/trips.csv) | 161 632 | — |

Filename timestamps stripped from the EMFAC-generated outputs for stable diffs.

## Validation totals — South Coast Air Basin, Annual, tons/day

Sum of `emission` over all sub-areas / vehicle classes / fuels / processes,
by pollutant and calendar year:

| Pollutant |    2025 |    2030 |    2035 |    2040 |    2045 | Δ 2025→2045 |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| CO    | 1320.095 | 1068.420 |  896.198 |  761.084 |  656.247 | −50 % |
| NOx   |   95.159 |   57.690 |   41.255 |   32.860 |   28.971 | **−70 %** |
| ROG   |   83.258 |   67.324 |   56.226 |   48.224 |   41.541 | −50 % |
| PM2_5 |    4.467 |    4.148 |    4.058 |    4.014 |    4.039 |  −10 % |
| NH3   |   17.593 |   17.863 |   17.946 |   17.732 |   17.633 |   0 % |
| SOx   |    0.708 |    0.628 |    0.566 |    0.530 |    0.493 |  −32 % |

### What the trend should look like for a correct port

- **NOx** falls fastest (-70 %): ACT/ACC II fleet turnover, especially heavy-duty diesel + light-duty gasoline → ZEVs.
- **PM2.5** is sticky (-10 %): tailpipe PM disappears, but brake/tire wear (process `PMBW`) is powertrain-independent and becomes dominant by 2040.
- **NH3** is flat: catalytic-converter byproduct; scales with remaining ICE fleet.
- The 2025 column should match [Scenario 1](../run1_southcoast_2025_annual/output/emission.csv) bit-for-bit (modulo summation order).

### 2035 NOx by fuel (tons/day)

| Fuel | NOx |
| --- | ---: |
| Gasoline | 20.804 |
| Diesel | 19.483 |
| Natural Gas | 0.607 |
| PHEV | 0.359 |
| BEV | 0.000 |

Diesel ≈ gasoline in NOx mass despite a much smaller fleet — the heavy-duty signature.

## Reproducing this fixture

1. Boot a MySQL Community Server 8.0+ instance and import the EMFAC2025 v2.1.0
   bundled tables (see [Scenario 1 README](../run1_southcoast_2025_annual/README.md)
   for the step-by-step).
2. In the EMFAC GUI, `File → Open` [`input/Run2_SouthCoast_MultiYear_Annual_ers.toml`](input/Run2_SouthCoast_MultiYear_Annual_ers.toml),
   then click **Run**. Five years × all sub-areas × all classes ≈ 10–20 minutes.
3. Strip the `_<14-digit-timestamp>` suffix from the resulting CSV filenames
   to compare against the fixtures here.

## Note on file sizes

`output/emission.csv` is 4.7 MB. Across the planned six scenarios this would
trend toward ~30 MB committed; still well under any sensible LFS threshold,
but if more scenarios accumulate the long-term plan might be to keep only
`emission.csv` as the snapshot of record and treat the other five output
CSVs as derived (regeneratable from the same run).
