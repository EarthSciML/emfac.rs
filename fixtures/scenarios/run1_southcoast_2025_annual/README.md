# Scenario 1 — South Coast Air Basin, 2025 Annual (default emissions)

Canonical output of a baseline EMFAC2025 emissions-inventory run, for use as a
validation snapshot for the Rust port.

## Provenance

| Item | Value |
| --- | --- |
| EMFAC version | 2.1.0 (March 2026 build) |
| Source binary | `EMFAC.exe` from `EMFAC2025-v2.1.0.zip` (542 MB, SHA-256 unverified) |
| Default DB version | 1312 (latest entry in bundled `DB_UPDATES.csv`) |
| MySQL backend | 8.4.9 Community (Windows ZIP), `innodb_buffer_pool_size=2G` |
| OS | Windows 11 Pro 26200 |
| Run mode | Emissions Inventory, run_type = "Default" |
| Run date | 2026-05-27 |

## Run specification

See [`input/Run1_SouthCoast_2025_Annual_ers.toml`](input/Run1_SouthCoast_2025_Annual_ers.toml).

Key settings:

- Geography: Air Basin = South Coast (sub-area aggregation: per-county, e.g. `Los Angeles (SC)`, `Orange (SC)`, …)
- Calendar year: 2025
- Season: Annual
- Vehicle classes: All (EMFAC202Y class definitions, by-class aggregation)
- Fuel: All (by-fuel aggregation)
- Pollutants: All
- Speed: Aggregated (no speed-bin breakout)
- Output type: CSV, by-process

## Outputs

Six CSVs are emitted; the EMFAC-generated filenames have been stripped of their
run timestamp so the fixtures are stable in version control.

| File | Rows | Columns |
| --- | ---: | --- |
| [`output/emission.csv`](output/emission.csv) | 11 859 | calendar_year, season_month, sub_area, vehicle_class, fuel, process, pollutant, emission (tons/day) |
| [`output/ghg.csv`](output/ghg.csv) | — | GHG-specific emissions (CO2, CH4, N2O, CO2e) by process |
| [`output/vmt.csv`](output/vmt.csv) | — | VMT by sub_area / class / fuel |
| [`output/energy_cons.csv`](output/energy_cons.csv) | — | Fuel / energy consumption |
| [`output/population.csv`](output/population.csv) | — | Vehicle population counts |
| [`output/trips.csv`](output/trips.csv) | — | Trip counts |

## Validation totals (`emission.csv`, sum over all sub-areas / classes / fuels / processes)

Computed from this snapshot:

| Pollutant | tons/day |
| --- | ---: |
| CO | 1320.095 |
| NOx | 95.159 |
| TOG | 93.265 |
| HC | 86.952 |
| ROG | 83.258 |
| NH3 | 17.593 |
| PM | 11.242 |
| PM10 | 11.102 |
| PM2_5 | 4.467 |
| SOx | 0.708 |

Top NOx contributors by vehicle class (tons/day):

| vehicle_class | NOx tons/day |
| --- | ---: |
| LDA | 15.675 |
| LDT2 | 12.147 |
| MDV | 12.051 |
| LHD1 Other | 7.843 |
| T7 NNOOS Class 8 | 7.233 |
| T7 CAIRP Class 8 | 6.361 |
| LDT1 | 4.787 |
| T7 Tractor Class 8 | 4.176 |

These aggregates are reasonable bounds for tolerance-checked tests during
port validation; expected re-run reproducibility is bit-exact for the same
DB version + MySQL version, modulo floating-point summation order.

## Reproducing this fixture

1. Install MySQL Community Server 8.0+ (8.4.9 used here).
2. Launch `EMFAC.exe`; on the *Configure MySQL* tab, point it at your server
   and click **Import EMFAC Default Database** to load all bundled tables
   from `_internal/emfac/db/*.sql.zip` into `<dbprefix>_default`.
3. In the GUI, `File → Open` `input/Run1_SouthCoast_2025_Annual_ers.toml`,
   then click **Run**.
4. The output CSVs will land in EMFAC's `output/` folder with timestamped
   names; strip the `_<14-digit-timestamp>` suffix to compare against the
   fixtures here.

## Known caveat

EMFAC2025 v2.1.0's `-c` (command-line) mode is currently broken on Windows:
every CLI invocation raises `AttributeError: 'Namespace' object has no
attribute 'db_version'` at `emfac/__main__.py:99`, so this fixture must be
generated through the GUI. CLI replay should be revisited if/when CARB
releases a fix.
