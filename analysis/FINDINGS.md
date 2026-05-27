# EMFAC2025 v2.1.0 — empirical findings

Information gathered while authoring `PORT_PLAN.md` that is not derivable
from `SOURCE_MAP.md` (auto-generated) or `db_schema.md` (auto-generated).
Hand-written; re-derive from the disassembled bundle or from
`smoke-test/` artifacts on demand.

## 1. `DB_UPDATES.csv` / `DB_UPDATES_PREPROCESSED.csv` are version journals, not ALTER streams

Sources: `common/utils.pyc::get_db_version_from_csv`,
`common/utils.pyc::get_updated_tables_from_csv`,
`ui/import_db.pyc::ThreadedTaskImportDB.import_tables`.

- Format: `version,table,comment,committer,date`; the **top row** is
  the bundle's current version (newest first).
- `get_db_version_from_csv(preprocessed)` reads the top row's version
  column and returns it; that is *the bundle version*.
- `get_db_version_from_db(mySQL, preprocessed)` queries the
  `{default|db_preprocessed}.db_version` table in the running MySQL/
  MariaDB. Returns `-1` if the table doesn't exist (i.e., fresh DB).
- `import_db_func` compares the two:
  - bundle >= db: "DB is up to date" → no-op.
  - db > bundle: refuses ("Updating to an older version is not
    supported").
  - bundle > db (incl. db == -1 / fresh): walks DB_UPDATES.csv
    top-down via `get_updated_tables_from_csv`, building
    `(updated_tables, deleted_tables)`; a `!`-prefixed table name is
    a deletion. Then iterates `_internal/emfac/db/*.sql.zip` and
    imports only the updated subset (or all of them if fresh).
- `create_db_version_table(mySQL, preprocessed)` writes the bundle
  version into the `db_version` table after import.

Consequence: **no runtime schema ALTERs are derived from
DB_UPDATES.csv.** The `.sql.zip` dumps already contain the at-version
schema. The `ResolvedDefaultDb` overlay machinery in PORT_PLAN.md §2
needs only data overlays (for `set_correct_temp_rhum`,
`set_preprocess_co2_accf_adjustment`, the `db_version` row), not
`(schema, frame)` pairs.

`DB_UPDATES_PREPROCESSED.csv` is identical in shape but governs the
separate `db_preprocessed` schema and covers only the 8 preprocessed
evaporative tables (`evap_ber_*_annual_preprocessed`).

### Side-channel finding: MySQL → MariaDB compatibility is baked into CARB code

`import_one_sql_zip_file` performs two text substitutions per dump on
the way into the DB:

- `ENGINE=MyISAM` → `ENGINE=InnoDB`
- `utf8mb4_0900_ai_ci` → `utf8mb4_unicode_ci`

These exist because CARB ships dumps written by MySQL 8 but supports
running against MariaDB. The MariaDB-vs-MySQL semantic risk in
PORT_PLAN.md §8 is therefore narrower than it appears: CARB already
ships the compatibility translation.

## 2. Linux bundle-import smoke test results

Captured executable form: `analysis/smoke-test/`
(`emfac.def`, `import_smoke.py`, `sitecustomize.py`, `winreg.py`).
Built against `python:3.12-slim-bookworm` with PyPI-installed Linux
wheels at the recovered versions (§3 below).

### 30/30 in-scope EMFAC modules import cleanly on Linux

```
OK   emfac.common.config         OK   emfac.calc_ber_cf
OK   emfac.common.utils          OK   emfac.calc_exhaust_bers
OK   emfac.common.db             OK   emfac.calc_emissions
OK   emfac.scenario_classes      OK   emfac.calc_rates
OK   emfac.runspec               OK   emfac.calc_phev
OK   emfac.parallel              OK   emfac.calc_ubus
OK   emfac.burden_func           OK   emfac.evaporative.liquid_leaks
OK   emfac.emfac2013_hd_run      OK   emfac.evaporative.permeation
OK   emfac.emrate_ldv            OK   emfac.evaporative.tank_vapor_venting
OK   emfac.emrate_hd             OK   emfac.ghg.ghg_diesel_fleet
OK   emfac.emrate_er_aggregation OK   emfac.ghg.ghg_gasoline_fleet
OK   emfac.ac_compressor_on_fractions
OK   emfac.acc_er_module         OK   emfac.ui.cli
OK   emfac.calc_ammonia          OK   emfac.ui.run
                                 OK   emfac.ui.import_db
                                 OK   emfac.ui.emission_output_management
                                 OK   emfac.report
```

### Verified CLI surface

`python /opt/emfac/__main__.pyc -h` on Linux prints:

```
usage: emfac [-h] [-c] [-C] [-m MYSQL_CONFIG_TOML] [-i INPUT_FOLDER]
             [-o OUTPUT_FOLDER] [-l LOGFILE] [-s] [-r] [-t] [-X]

Command Line Interface for EMFAC2025 v2.1.0
```

Flag set: `-h -c -C -m -i -o -l -s -r -t -X`. The `-t` flag (test
MySQL and input) is not mentioned in the User's Guide pp. 28–29.

### Non-obvious Linux-port gotchas

1. **`__main__.pyc` is not cleanly headless**: line 37 imports
   `emfac.ui.gui` unconditionally before argparse dispatches between
   CLI and GUI mode. The SIF needs `apt install tk libtk8.6 libtcl8.6`
   (or a `tkinter` no-op stub) even for purely CLI runs.

2. **`winreg` stub must return an empty handle, not raise**: CPython
   3.12 `mimetypes.MimeTypes()` (called transitively from `openpyxl`
   import) does `winreg.OpenKey(HKEY_CLASSES_ROOT, '')` outside any
   try/except. A raising stub crashes the import chain. The working
   stub is in `smoke-test/winreg.py`.

3. **Install order matters**: the `winreg.py` stub must land on
   `sys.path` *after* pip completes. If pip sees the stub during the
   setuptools-download subprocess, pip itself crashes because pip
   uses winreg internally for Windows certificate-store probing.

4. **PyInstaller-bundled `_internal/` is Windows-only**: every native
   extension is a `.cp312-win_amd64.pyd` file that cannot load on
   Linux. The SIF must install fresh Linux wheels and only copy the
   pure-Python `_internal/emfac/` data tree (db ZIPs, evaporative
   inputs, resources), not the broader `_internal/`.

5. **Three pip dependencies the original plan missed**: `click`,
   `rich`, `xlrd3`. Surfaced by transitive imports during the smoke
   test. `scipy` is *not* in the bundle and should be removed from
   any requirements file.

## 3. Bundled-native-dep versions (recovered from PYZ tree)

Source: disassembling `<pkg>/_version.pyc`, `<pkg>/version.pyc`, or
`<pkg>/_version_meson.pyc` files under
`EMFAC.exe_extracted/PYZ-00.pyz_extracted/` via `xdis.load.load_module`.
`_internal/*.dist-info/METADATA` is *not* a recovery source — only 3
dist-info dirs survive in the bundle (`attrs`, `importlib_metadata`,
and a vendored `wheel`).

| Package | Version | Recovery source |
|---|---|---|
| numpy | 2.2.2 | `numpy/version.pyc` |
| pandas | 2.2.3 | `pandas/_version_meson.pyc` |
| SQLAlchemy | 2.0.37 | `sqlalchemy/__init__.pyc` |
| tomlkit | 0.13.2 | `tomlkit/__init__.pyc` |
| autologging | 1.3.2 | `autologging.pyc` |
| joblib | 1.4.2 | `joblib/__init__.pyc` |
| Pillow | 11.1.0 | `PIL/_version.pyc` |
| python-dateutil | 2.9.0.post0 | `dateutil/_version.pyc` |
| psutil | 6.1.1 | `psutil/__init__.pyc` |
| pytz | 2024.1 | `pytz/__init__.pyc` |
| tornado | 6.4.2 | `tornado/__init__.pyc` |
| xlsxwriter | 3.2.0 | `xlsxwriter/__init__.pyc` |
| xlrd3 | 1.1.0 | `xlrd3/info.pyc` |
| click | 8.1.8 | `click/__init__.pyc` |
| greenlet | 3.1.1 | `greenlet/__init__.pyc` |
| packaging | 24.2 | `packaging/__init__.pyc` |
| attrs | 25.3.0 | `_internal/attrs-25.3.0.dist-info/` |
| importlib_metadata | 8.6.1 | `_internal/importlib_metadata-8.6.1.dist-info/` |
| IPython | 8.31.x | `IPython/core/release.pyc` ints (8, 31, '.dev') |
| MySQLdb (mysqlclient) | 2.0 (literal) | `MySQLdb/__init__.pyc` — low fidelity; pin `mysqlclient` from PyPI by build-date proximity |
| openpyxl | runtime importlib_metadata lookup — no PYZ literal; pin-by-date |
| sh | runtime importlib_metadata lookup — no PYZ literal; pin-by-date |
| rich | not in PYZ literals; pin-by-date |

## 4. Future-dated rows in `DB_UPDATES.csv`

The top several rows are dated in 2026 (e.g. 1312 on 2/20/2026), but
the `EMFAC.exe` mtime is 2025-03-03 09:15. These dates are almost
certainly typos for 2025; the CSV is otherwise consistent (versions
monotonically descend, comments are about past changes). Worth a
one-line clarification request to CARB on the next release if it
persists.

## 5. Total .sql.zip files vs total tables

`db_schema.md` reports 197 tables across 196 `.sql.zip` files. The
missing table is `db_version`: it is created at runtime by
`common/utils.pyc::create_db_version_table` (one row, one column:
`SMALLINT version`) and exists in both `default` and `db_preprocessed`
schemas. There is no shipped dump for it.

## 6. Two top-level Burden entry points active in EMFAC2025

`ui/run.ThreadedTaskRunEmfac._run_emission_modules` dispatches Burden
runs to *both* `burden_func.burden` (LD pollutants + shared logic) and
`emfac2013_hd_run.burden_hd_run` (HD pollutants — the EMFAC2013-vintage
HD chain, still active in EMFAC2025). The `EmfacEngine` in
`PORT_PLAN.md` §4 has corresponding `run_burden` and `run_hd_legacy`
entry points.
