# emfac.rs — Rust port plan

A sibling-to-moves.rs Rust implementation of CARB's EMFAC2025 on-road
emissions inventory model, validated end-to-end against canonical outputs
captured on a Windows machine running the unmodified EMFAC v2.1.0
binary. An Apptainer SIF re-executes the same `.pyc` bundle on Linux as
a CI-friendly intermediate reference; emfac.rs is gated against the SIF,
and the SIF is gated against the Windows canonical. Both gates together
make Linux-interpretation drift detectable.

Two hard constraints shape the plan:

1. **No input data files are modified on disk.** EMFAC's runtime mutations of
   its default database (`set_correct_temp_rhum`,
   `preprocess_co2_accf_adjustment`, `DB_UPDATES.csv` ALTERs, the `db_version`
   row) are reproduced as in-memory derivations on top of an immutable
   Parquet tree (Rust side) or as fresh-imports-per-run with mutations
   confined to a working schema (Python SIF side).
2. **Windows canonical is the external ground truth.** Canonical outputs
   are produced on a Windows host running the unmodified `EMFAC.exe` against
   committed `.ers` fixtures and committed table-by-table as immutable
   Parquet (§5 Tier 0). The Apptainer SIF must reproduce the Windows
   canonical within a calibrated relative-with-floor tolerance — this is
   the **Linux-interpretation gate**. emfac.rs in turn must reproduce the
   SIF within tolerance. The Windows runs are CARB's binary running on
   CARB's reference platform; agreement with them is what "faithful
   reproduction" means.

---

## 0. Decisions (locked-in by user)

| Decision | Choice | Consequence |
|---|---|---|
| Data plane | Polars LazyFrames | Every CREATE TABLE … SELECT in EMFAC re-derived as Polars expressions; no DB server at runtime; embeddable/wasm-able like moves.rs |
| Scope | Burden + Emission Rates (PL) + Scenario Generator (SG) | All three run-modes in scope; SG is its own pipeline so lowest-priority but planned for |
| Validation reference (Tier 0, external) | Windows host running the unmodified `EMFAC.exe` v2.1.0 against committed `.ers` fixtures, with output tables captured table-by-table to Parquet (lossless Float64 via pyodbc/SQLAlchemy + pyarrow; no `mysqldump --tab` round-trip). Windows host SHA / OS build / EMFAC.exe SHA256 pinned in `validation-reference.toml`. | This is the only way to verify that the Linux SIF re-execution faithfully reproduces what the CARB-shipped Windows binary does. Without it, the project can only claim self-consistency with its own Linux re-execution; with it, Linux-interpretation drift is a CI failure rather than an undetectable risk. |
| Validation reference (Tier 1–6, intra-Linux) | Apptainer SIF with Python 3.12 + MariaDB + EMFAC's extracted `.pyc` bundle. The bundle's own headless CLI (`EMFAC.exe -c -i <input> -o <output>`, dispatched from `__main__.pyc`'s `argparse` setup → `emfac_cl` function) is used directly | Pure-Linux CI; mirror moves.rs's `characterization/apptainer/` exactly. **No custom `run_headless.py` driver is needed** — the User's Guide (pp. 28–29) documents the CLI, and the bytecode in `EMFAC.exe_extracted/__main__.pyc` confirms it dispatches via `argparse` between `emfac_gui` and `emfac_cl`. The SIF invokes `python /opt/emfac/__main__.py -c -i input -o output` after stubbing the PyInstaller `_MEIPASS` / `frozen` checks. **Plan B if the bundle won't import on Linux:** the canonical pipeline falls back to "Windows-only canonical" (skip the SIF entirely; gate emfac.rs directly against Windows outputs, accepting reduced CI velocity). See §8 row on `__main__.pyc` CLI fragility. |
| Reproducibility anchor | **Windows canonical outputs are the external ground truth.** The SIF must reproduce the Windows canonical within tolerance (Tier 0 gate, §5). emfac.rs must reproduce the SIF within tolerance (Tier 5/6 gate). The CARB-published 2025-edition AB 32 GHG Inventory and workshop slides remain in `characterization/canonical-published/` for **informational** sanity only — they were generated with a draft pre-v2.0.0 EMFAC + a post-EMFAC sub-sector translation step (see §5 Tier 0 §"Why CARB-published inventory is not gating"). | The defensible claim becomes "emfac.rs reproduces, within calibrated tolerance, the same outputs CARB's Windows-shipped EMFAC v2.1.0 binary produces on the same fixtures." That is faithfulness in the auditable sense. |
| Reference determinism | `PARALLEL_MODE = serial` (single worker), `random.seed(0)` **and** `numpy.random.seed(0)` **and** `numpy.random.default_rng(0)`, fresh `reset_run_schema` + `drop_child_schemas` + filesystem-artifact cleanup (Excel output dirs, log dirs) before every reference run, no use of `EmissionOutputManagement` cache. Applied to both Windows canonical capture and SIF capture so the two are comparable. | EMFAC's multiprocessing dispatcher has non-deterministic queue arrival order; canonical capture must serialize. `random.seed` alone does not seed numpy, and pandas operations route through numpy. The EmissionOutputManagement cache may key on filesystem artifacts beyond the schema lookup. |
| Concurrency control (Rust side) | Single cap `--max-parallel-chunks N` (mirrors the moves.rs convention; default 1). Under the default `ChunkStrategy::OneYearOneArea` each chunk is one `(gai, year)`, so a chunk's scratch footprint is one county's worth — capping chunks caps memory. Polars-internal parallelism (rayon worker pool) is left to the platform default or `RAYON_NUM_THREADS`. | EMFAC's per-GAI scratch tables for statewide multi-year runs can reach GB-scale individually; running many in parallel multiplies memory. Default 1 makes out-of-the-box statewide runs memory-safe on a 64 GB workstation; an operator with headroom raises it explicitly. |
| Input-file immutability | The 196 `.sql.zip` files in `_internal/emfac/db/` are **never** modified on disk. EMFAC's runtime mutations of the default schema (`set_correct_temp_rhum`, `set_preprocess_co2_accf_adjustment`, `DB_UPDATES.csv` ALTERs, `db_version` row) are reproduced as **in-memory derived tables** inside the resolve phase of both the SIF reference (fresh `import_db_func` + apply derivations each run) and emfac.rs (Polars derivations on top of the immutable Parquet tree) | Default-DB Parquet tree is content-hashed and never rewritten; CARB patch updates land as new releases of the converted tree |
| Out of scope (initial) | GUI (`ui/gui.py`, `Pmw*`), Excel scenario template I/O, the run orchestrator's threaded UI plumbing | Report generation is **in** scope at the table level (see §5) because CARB's published outputs are the report CSVs, not raw `output_*` MariaDB tables |

**Goal**: a workspace whose architecture is recognizable to anyone who
knows moves.rs, that produces emission outputs matching Windows EMFAC
(Tier 0 gate) and the SIF re-execution (Tier 5/6 gate) within an
empirically calibrated relative-with-floor tolerance for a committed
fixture corpus. The full reproducibility contract is **Windows host
SHA / OS build / EMFAC.exe SHA256 + SIF Apptainer image SHA + MariaDB
image digest + CPython patch + pip-requirements.lock + bundled-native-
dep version manifest + default-DB ZIP SHA + DB_UPDATES.csv version +
host kernel + glibc version + CPU SIMD baseline + random seed (0) +
numpy seed (0) + fixture .ers bytes + tolerance.toml + committed
snapshots (Windows canonical + SIF baseline)**. The CARB-published
2025-edition AB 32 GHG Inventory and workshop slides are captured in
`canonical-published/` for informational comparison only; they are not
direct EMFAC v2.1.0 outputs (see §5 Tier 0 §"Why CARB-published
inventory is not gating").

---

## 1. Repo layout

Sibling repo at `github.com/EarthSciML/emfac.rs`. Workspace Cargo.toml,
Rust 2021, MSRV 1.78 (match moves.rs). Same `crates/` directory convention.
License: Apache-2.0.

```
emfac.rs/
├── Cargo.toml            # workspace
├── deny.toml
├── CONTRIBUTING.md
├── crates/
│   ├── emfac-data/                   # definitional pure-data types
│   ├── emfac-default-db-convert/     # *.sql.zip → partitioned Parquet
│   ├── emfac-data-default/           # lazy Parquet reader over default DB
│   ├── emfac-framework/              # Calculator/Generator, registry, MasterLoop, OutputProcessor
│   ├── emfac-runspec/                # serde model for EMFAC .ers TOML files
│   ├── emfac-calculator-graph/       # hand-curated execution DAG (no CalculatorInfo.txt analog exists)
│   ├── emfac-calculators/            # the ported calc_* modules
│   ├── emfac-evap/                   # evaporative model, MOVES-vintage-pinned (vendored independently, see §7)
│   ├── (emfac-snapshot)               # NOT a local crate; vendored from moves-snapshot at pinned commit (see §7)
│   ├── emfac-fixture-capture/        # drives reference Python EMFAC, dumps MariaDB → snapshots
│   ├── emfac-cli/                    # `emfac run` binary (clap)
│   └── emfac-wasm/                   # cdylib + rlib (mirror moves-wasm)
├── characterization/
│   ├── apptainer/                    # SIF definition for reference Python EMFAC + MariaDB
│   │   ├── emfac-reference.def       # Apptainer definition, pinned base image + locked pip deps
│   │   ├── pip-requirements.lock     # hashed pip lockfile; versions reconstructed from bundle .dist-info (§6 Phase 0.3)
│   │   ├── pyinstaller_stub.py       # `sitecustomize`-style shim: sets _MEIPASS, sys.frozen=True, monkey-patches PyInstaller bootstrap detection so __main__.pyc believes it's running from EMFAC.exe
│   │   ├── seed_and_reset.py         # called before each run: random.seed(0) + numpy.random.seed(0) + np.random.default_rng(0), drop_child_schemas, reset_run_schema, fresh import_db_func, filesystem artifact cleanup
│   │   └── run-fixture.sh            # orchestrator: starts MariaDB, then `python __main__.py -c -i <input> -o <output>`
│   ├── windows-capture/              # canonical-capture toolchain that runs on a Windows host
│   │   ├── README.md                 # operator runbook: install EMFAC.exe, run capture, sign and upload artifacts
│   │   ├── run-fixture.ps1           # invokes EMFAC.exe -c against committed .ers, dumps output tables via pyodbc + pyarrow
│   │   ├── dump_output_tables.py     # MySQL → Parquet preserving Float64 bits (no mysqldump --tab)
│   │   └── host-pin.toml             # Windows OS build, EMFAC.exe SHA256, MySQL version, Python version on the Windows side
│   ├── canonical-windows/            # Tier 0 gating artifacts (output Parquet from Windows EMFAC runs)
│   │   ├── <fixture>/manifest.json   # table list + table SHA256s + EMFAC.exe SHA256 + Windows host pin
│   │   └── <fixture>/<table>.parquet
│   ├── fixtures/                     # EMFAC .ers RunSpec files (regenerated from Windows GUI per Phase 0.4)
│   ├── canonical-published/          # CARB-published reference data (informational only; not gating)
│   │   ├── README.md                 # URLs + retrieval dates + SHA256 for every file; explains why informational
│   │   ├── carb_onroad_ghg_2000_2023.csv  # 2025-edition GHG inventory (IPCC 1A3b*); NOT a direct v2.1.0 EMFAC output (see §5 Tier 0)
│   │   ├── nc-ghg_inventory_sector_all_00-23.xlsx  # source spreadsheet
│   │   └── nc-ghg_inventory_00-23_method_update_document.pdf  # methodology PDF; B.8.b + footnote 13 explain the gap
│   ├── snapshots/                    # SIF-produced canonical outputs (committed; gated against canonical-windows/)
│   ├── tolerance.toml                # per-(table, column) relative-with-floor float tolerance, empirically calibrated (§5)
│   ├── validation-reference.toml     # the full reproducibility contract: Windows host pin, SIF SHA, MariaDB digest, CPython patch, bundled-native-dep manifest, host kernel + glibc + CPU SIMD baseline, default-DB ZIP SHA, seeds
│   └── run-all-fixtures.sh
└── .github/workflows/
    ├── ci.yml
    └── fixture-suite-weekly.yml
```

### Crate dependency graph

```
emfac-data    ←  emfac-runspec
       ↑                ↑
       │                │
       ├─ emfac-framework  ←  emfac-evap
       │       ↑   ↑              ↑
       │       │   └──── emfac-data-default  ←  emfac-default-db-convert
       │       │                                       (build-time tool)
       │       │
       │       └─ emfac-calculator-graph (build-time + runtime)
       │            ↑
       └─ emfac-calculators ─────────┐
                  ↑                   │
                  └─ emfac-cli, emfac-wasm
                         ↑
                         └─ moves-snapshot (vendored, see §7), emfac-fixture-capture
                                          ↑
                                          └─ tests/integration
```

`moves-snapshot` is **not** a local crate; it is a pinned-commit
dependency on `github.com/EarthSciML/moves.rs/crates/moves-snapshot` (verified to exist as of plan authoring) (see §7).
References to "`emfac-snapshot`" elsewhere in this document name the
vendored dependency, not a local crate.

### What's intentionally **omitted** vs moves.rs

| moves.rs crate | omitted in emfac.rs because |
|---|---|
| `moves-calculator-info` | EMFAC has no `CalculatorInfo.txt`-style runtime artifact. The DAG is hand-curated in `emfac-calculator-graph`. |
| `moves-importer*` (5 crates) | EMFAC doesn't import user CDBs; it has a single default DB and the RunSpec selects subsets. (Custom VMT/speed-fraction overrides may need a thin one later.) |
| `moves-avft`, `moves-rate-of-progress`, `moves-onroad-retrofit`, `moves-nonroad-retrofit`, `moves-control-strategy-validation` | EMFAC has no equivalent "internal control strategies" — regulatory adjustments are inline calculators. |
| `moves-sql-macros` | We're going pure-Polars; no SQL macro preprocessing needed. |
| `moves-nonroad` | Out of scope (EMFAC is on-road only). |

---

## 2. Data plane: convert and read EMFAC's static DB

EMFAC ships 196 `.sql.zip` MariaDB dumps (197 tables: `db_version` is
created in `default` *and* `db_preprocessed` at runtime by
`create_db_version_table`; it has no static dump) in
`_internal/emfac/db/` (the `default` schema's table set) plus a handful
of preprocessed dumps in `_internal/emfac/db_preprocessed/` (the
`db_preprocessed` schema). Convert both into partitioned Parquet trees;
calculators read via lazy scan with partition pruning. Mirror moves.rs's
`moves-default-db-convert` + `moves-data-default` pair exactly. Phase 1
emits two Parquet roots (`default/` and `db_preprocessed/`); the
`DefaultDb` open path takes both, manifests are content-hashed
independently.

### `emfac-default-db-convert`

Build-time CLI tool (`cargo run -p emfac-default-db-convert -- --input ./EMFAC2025-v2.1.0/_internal/emfac/db --output ./default-db.parquet/`).

- Reads each `.sql.zip`, extracts INSERT rows via `tsv` parsing (CARB dumps
  use standard `mysqldump --tab` style or inline INSERTs — handle both with the
  same path moves.rs uses).
- Type policy:
  - MySQL `INT`/`SMALLINT`/`TINYINT` → Arrow `Int32`
  - `BIGINT` → `Int64` (note: EMFAC's `vcc` is INT, but check whether any
    composite keys overflow)
  - `FLOAT`/`DOUBLE` → `Float64`
  - `DECIMAL(p, s)` → `Float64`. EMFAC has `decimal(25,20)` regression
    coefficients in `regression_coeff`, `decimal(12,2)` fuel-correction
    factors in `fuel_cf_data_*`, and `decimal(10,1)` speed-bin midpoints.
    Converting to `Float64` at import time introduces a non-zero source-side
    rounding floor (a 25-digit decimal cannot round-trip through binary64).
    We accept this floor and absorb it into the per-column relative-with-floor
    tolerance (§5) rather than pay the performance cost and incomplete-op
    coverage of Polars `Decimal(p,s)` arithmetic. The validation contract is
    SIF-relative; preserving MariaDB's bit-for-bit decimal semantics is not a
    goal.
  - `YEAR(4)` → `Int16`, with MariaDB's quirks faithfully translated:
    `'0000'` → `NULL`, two-digit values auto-extended per MariaDB's pivot
    (covered by `def_calyr` enumeration so the cases are tractable)
  - `VARCHAR`/`CHAR`/`TEXT` → `String`
  - Nullable everywhere unless the source schema has `NOT NULL`; do not
    optimistically narrow.
- Partition strategy: for tables with `gai` and/or `cal_year` columns
  (~60% of the static set), partition `gai=…/cal_year=…/part.parquet`. For
  small lookup tables (`def_*`), write single-file unpartitioned.
- Emits `manifest.json` with `{version, sha256_of_inputs, table_list}` for
  content-addressing the converted DB.
- Same byte-determinism rules as moves.rs: uncompressed Parquet, no
  dictionary encoding, statistics off, fixed `created_by`.

### `emfac-data-default`

```rust
pub struct DefaultDb { /* root path + manifest */ }
impl DefaultDb {
    pub fn open(root: impl AsRef<Path>) -> Result<Self>;
    pub fn scan(&self, table: &str, filter: &TableFilter) -> Result<LazyFrame>;
    pub fn manifest_hash(&self) -> [u8; 32];   // for runHash provenance
}
pub struct TableFilter { /* partition_eq, partition_in, projection */ }
```

The schema registry (`emfac-framework::data::schema_registry()`) maps all 197
PascalCase-named-from-MariaDB table names to `fn() -> polars::Schema` — copied
verbatim from the CREATE TABLE statements in [db_schema.md](db_schema.md).

### Runtime / output tables

The ~117 runtime-generated tables EMFAC creates (catalogued in
[db_schema_runtime.md](db_schema_runtime.md)) become the analog of moves.rs's
`scratch` namespace in `CalculatorContext`. Calculators write
`ScratchTable::HdRunexEi`-style typed handles, **but** the typed handle carries
a runtime-checked schema rather than a compile-time shape — many EMFAC scratch
tables have data-dependent column sets driven by `agg_list`
(`by_speed`, `by_cat_ncat`, `by_model_year`, `by_fuel`, `by_process`).
`activity_temp` alone has three different shapes in `burden`, `emrate_activity`,
and `emrate_activity_agg`. Encode this as:

```rust
pub struct ScratchTable<H: TableShape> {
    handle: H,                          // typed marker, e.g., ActivityTemp
    schema: Arc<polars::Schema>,        // runtime schema for the variant in use
    df:     LazyFrame,
}
pub trait TableShape: 'static + Send + Sync {
    fn name(&self) -> &str;
    fn variants(&self) -> &'static [VariantSpec]; // declares allowable column-set combinations
}
```

The framework validates at write time that the produced LazyFrame matches one
of the declared variants. ~250–400 (handle, variant) pairs is a more realistic
surface than the ~117 table names suggest; budget accordingly.

### Default-DB runtime mutations modeled as in-memory derivations

EMFAC mutates the default schema during a run (`set_correct_temp_rhum`,
`set_preprocess_co2_accf_adjustment`, the `db_version` row written by
`create_db_version_table`). The Parquet tree on disk is **never** rewritten.
Instead, these mutations are modeled as Polars derivations layered on top
of the immutable default DB at **resolve time**:

> **`DB_UPDATES.csv` is not a runtime ALTER stream** (empirically verified
> against `common/utils.pyc::get_db_version_from_csv` and
> `ui/import_db.pyc::ThreadedTaskImportDB.import_tables`). It is a
> *version journal* of which tables changed in which CARB release. At
> runtime: `get_db_version_from_csv` reads the **top row** of
> `DB_UPDATES.csv` to learn the bundle's version;
> `get_db_version_from_db` queries the `db_version` table in the running
> MySQL/MariaDB; if the DB is older than the bundle, `get_updated_tables_from_csv`
> walks the CSV to identify which `*.sql.zip` files to re-import
> (a `!` prefix marks a deletion). No schema ALTERs are derived from the
> CSV — the `.sql.zip` files themselves carry the current schema.
> `DB_UPDATES_PREPROCESSED.csv` does the same for the separate
> `db_preprocessed` schema (the eight preprocessed evap tables only).
> Consequence: the `ResolvedDefaultDb` overlay machinery does **not** need
> to carry `(schema, frame)` pairs to model schema-mutating ALTERs — pure
> data overlays suffice. The Rust `emfac-default-db-convert` simply
> re-runs against each new bundle release and emits a new
> content-hashed Parquet tree; `db_version` becomes a tag in the tree's
> manifest, not a row to write.
>
> Side note (relevant to §8 MariaDB risk): `import_one_sql_zip_file`
> already performs two text substitutions per dump on the way into the
> DB — `ENGINE=MyISAM → ENGINE=InnoDB` and
> `utf8mb4_0900_ai_ci → utf8mb4_unicode_ci`. CARB therefore *already*
> ships MySQL→MariaDB compatibility shims inside `EMFAC.exe`, which
> downgrades the "MariaDB ↔ MySQL semantic divergence" risk in §8 by
> roughly the difference between "two engines with default behaviour"
> and "one engine with explicit compatibility translation." The Rust
> side bypasses the import path entirely.

```rust
pub struct ResolvedDefaultDb<'a> {
    root:      &'a DefaultDb,                       // immutable Parquet tree
    overlays:  HashMap<&'static str, LazyFrame>,    // per-run overrides
}
impl<'a> ResolvedDefaultDb<'a> {
    pub fn scan(&self, table: &str, filter: &TableFilter) -> Result<LazyFrame> {
        if let Some(ov) = self.overlays.get(table) {
            return Ok(apply_filter(ov.clone(), filter));
        }
        self.root.scan(table, filter)
    }
}
```

The SIF reference does the same conceptually: `seed_and_reset.py` calls
`drop_child_schemas` + `reset_run_schema` + a fresh `import_db_func` before
every run, then applies whichever mutations the RunSpec triggers. The `.sql.zip`
files on disk are read-only mounted in the SIF.

For CARB patch releases, run `emfac-default-db-convert` against the new ZIP and
publish a new content-hashed Parquet tree; old trees remain valid for old
fixtures.

---

## 3. Calculator abstraction

**This is where EMFAC diverges most meaningfully from moves.rs.** MOVES
calculators are mostly pure: each calculator reads from upstream tables and
emits a new dataframe, which the framework persists. EMFAC calculators are
**imperative table operations on a shared scratch namespace** — they `INSERT`,
`UPDATE`, and `DELETE` against tables that other calculators wrote, sometimes
mutating in place (`acc_er_pre` appends to `emission_rate_exh`; `phase_i_and_ii`
multiplies an upstream BER table by a regulatory factor; `month_average` reads
twelve monthly outputs from the same table and writes a thirteenth).

The trait surface reflects that.

### Trait surface (in `emfac-framework`)

```rust
pub trait Calculator: Send + Sync + std::fmt::Debug {
    fn name(&self) -> &'static str;
    fn subscriptions(&self) -> &[CalculatorSubscription];   // (process_id, pollutant_id, granularity, priority)
    fn registrations(&self) -> &[PollutantProcessAssociation];
    fn upstream(&self) -> &[&'static str] { &[] }
    fn applicable_run_modes(&self) -> &[RunMode];           // Burden | EmissionRates | ScenarioGenerator
    fn reads(&self)  -> &[TableRead]  { &[] }               // declared input  scratch tables
    fn writes(&self) -> &[TableWrite] { &[] }               // declared output scratch tables (incl. mutations)
    fn execute(&self, ctx: &mut ScenarioContext) -> Result<(), Error>;
}

pub enum TableWrite {
    Create(&'static str),                          // CREATE TABLE … SELECT
    Append(&'static str),                          // INSERT INTO target
    UpdateWhere(&'static str, &'static str),       // UPDATE target SET … WHERE …
    DeleteWhere(&'static str, &'static str),       // DELETE FROM target WHERE …
    Replace(&'static str),                         // DROP + CREATE atomically
}
```

There is no separate `Generator` trait — EMFAC's mental model doesn't split
"compute" from "emit." Every calculator returns `()` and communicates via the
scratch namespace.

### `ScratchNamespace` — the mutable shared state

```rust
pub struct ScratchNamespace {
    tables: HashMap<&'static str, ScratchTable<dyn TableShape>>,
}
impl ScratchNamespace {
    pub fn create<H: TableShape>(&mut self, h: H, df: LazyFrame) -> Result<()>;
    pub fn append<H: TableShape>(&mut self, h: H, df: LazyFrame) -> Result<()>;
    pub fn update_where<H: TableShape>(&mut self, h: H, predicate: Expr, set: &[(&str, Expr)]) -> Result<()>;
    pub fn delete_where<H: TableShape>(&mut self, h: H, predicate: Expr) -> Result<()>;
    pub fn replace<H: TableShape>(&mut self, h: H, df: LazyFrame) -> Result<()>;
    pub fn scan<H: TableShape>(&self,    h: H) -> Result<LazyFrame>;
    pub fn drop<H: TableShape>(&mut self, h: H) -> Result<()>;
}
```

Each mutation **collects** the affected LazyFrame and produces a new one (Polars
LazyFrames are immutable; "in-place update" is a rebuild-then-replace under the
hood). For large scratch tables this is expensive; sink to a temp Parquet
between phases when the LazyFrame plan depth grows. The framework registers
every `TableWrite` against the calculator name so the registry can verify the
declared upstream graph at construction time (a calculator that `Append`s to a
table whose `Create` upstream isn't declared in `upstream()` is a wiring bug).

**Accepted performance cost.** Rebuild-then-replace semantics make every
`update_where` / `delete_where` O(table size), and for hot loops that mutate
the same scratch table many times (e.g., `acc_er_pre` appending one BER tier
at a time inside a per-(gai, cyr, month) iteration) the cost compounds. This
is a known limitation of the LazyFrame abstraction we're consciously
accepting; the alternative — building a mutable column store on top of Arrow
buffers — is more code surface than the port can absorb. Mitigations within
the chosen model:

- Sink-to-Parquet fences between calculator phases prevent plan depth from
  exploding and let the OS page-cache reuse intermediate state.
- The `OutputProcessor` rolls up *once* at end-of-chain rather than
  recomputing aggregates per-iteration where the source code does.
- Calculators that issue many small updates against the same handle should
  prefer a single `Replace` (build the full new state, swap it in) over N
  `UpdateWhere` calls; document this pattern in `CONTRIBUTING.md`.

If empirical Phase-4 measurements show statewide-multi-year scratch sizes
dominating wall time, re-evaluate; but design today around "Polars
LazyFrame is the data plane and that's that."

### `ScenarioContext` (EMFAC's analog to moves.rs's `CalculatorContext`)

```rust
pub struct ScenarioContext<'a> {
    runspec:  &'a ResolvedRunSpec,         // post-validation RunSpec, see below
    default:  Arc<ResolvedDefaultDb<'a>>,  // per-run derived default DB (overlays + Parquet)
    scratch:  ScratchNamespace,            // per-chunk intermediate tables
    pos:      IterationPosition,
}
pub struct IterationPosition {
    pub iteration: u32,
    pub pollutant_process: Option<(PollutantId, ProcessId)>,
    pub gai: Option<GaiId>,           // Geographic Area ID
    pub cal_year: Option<u16>,
    pub month: Option<u8>,            // EMFAC: season_month
    pub run_mode: RunMode,            // Burden | EmissionRates | ScenarioGenerator
}
```

### `ResolvedRunSpec` — derived state, not just IDs

EMFAC's `scenario_classes.RunScenario.__init__` computes a substantial amount
of derived state. The Rust `ResolvedRunSpec` is closer to "resolved table-name
plan" than "resolved IDs":

```rust
pub struct ResolvedRunSpec {
    pub spec:                    RunSpec,            // parsed input
    pub gai_list:                Vec<GaiId>,
    pub ld_veh_class_ids:        Vec<u16>,
    pub hd_veh_category_ids:     Vec<u16>,
    pub ld_veh_class_id_to_tdm:  HashMap<u16, String>,
    pub hd_veh_category_id_to_tdm: HashMap<u16, String>,
    pub vcc_list:                Vec<u32>,
    pub ld_vcc_list:             Vec<u32>,
    pub hd_vcc_list:             Vec<u32>,
    pub port_truck_vccs:         Vec<u32>,
    pub port_gais:               Vec<GaiId>,
    pub age45plus:               bool,
    pub phev_selected:           bool,
    pub ubus_selected:           bool,
    pub ict:                     bool,
    pub pollutant_id_list:       Vec<u16>,
    pub all_pollutants:          bool,
    pub all_vccs:                bool,
    pub all_speeds:              bool,
    pub all_model_years:         bool,
    pub agg_list:                AggList,
    pub month:                   u8,
    pub model_year_list:         Vec<u16>,
    pub output_by_model_year:    bool,
    pub by_fuel:                 bool,
    pub by_speed:                bool,
    pub by_cat_ncat:             bool,
    pub by_process:              bool,
    pub by_model_year:           bool,
    // table-name selection (driven by RunSpec options)
    pub ld_activity_table:       String,
    pub lhd_activity_table:      String,
    pub hd_activity_table:       String,
    pub ubus_activity_table:     Option<String>,
    pub epa_phase_table:         String,
    pub ex_tg_frac_fuel:         String,
    pub ev_tg_frac_fuel:         String,
    pub correct_temp_rhum:       bool,
    pub preprocess_co2_accf_adjustment: bool,
    // active option flags resolved into typed bools rather than string set
    pub options:                 ResolvedOptions,
}
```

Resolution happens once at run start (in the engine, before any calculator
runs). Calculators see this struct via `ctx.runspec()` and never query the DB
for derived state during execution.

### Why `gai` not `county/zone/link`

EMFAC's geographic granularity unit is `gai` (Geographic Area ID) — there's no
`zone` or `link` concept. From `scenario_classes.RunScenario._convert_area`:
geographic selection lowers `area_type` (county / air_basin / air_district /
MPO / sub_area) into a flat `gai_list`. So the EMFAC master loop is shallower
than MOVES's:

```
moves.rs MasterLoop: iteration → process → state → county → zone → link → year → month → day → hour
emfac.rs MasterLoop: iteration → process → gai → cal_year → month
```

We keep the same `MasterLoop`/`MasterLoopable` adapter pattern; just fewer
nested levels.

### Calculator output

Unlike moves.rs (where calculators return a fresh `CalculatorOutput` dataframe
to be persisted by the framework), EMFAC calculators communicate via the
mutable `ScratchNamespace`. `Calculator::execute` returns `Result<()>`. The
"output" of the chain is the final state of `ScratchNamespace` plus any tables
the OutputProcessor materialized to disk.

Per-calculator snapshot tests (Tier 5a) capture the scratch tables a
calculator wrote/mutated by diffing against pre-captured baselines extracted
from the SIF reference (the SIF dumps both the working schema and the output
schema after each test fixture, so per-calculator intermediate state is
available for diffing).

The aggregation/rollup plan derived from `agg_list` (`by_model_year`,
`time_agg_level`, `by_speed`, `by_process`, `by_cat_ncat` per
`scenario_classes.RunScenario._generate_agg_list`) lives in
`OutputProcessor::rollup_and_write` (see §4), not in individual calculators.

### RunSpec (in `emfac-runspec`)

EMFAC RunSpecs are TOML files with `.ers` extension. `emfac-runspec` mirrors
`moves-runspec` but with a single surface format (TOML) instead of XML+TOML.
The struct shape is dictated by `scenario_classes.EmfacScenario.reset()` and
`import_emfac_run_spec()` — concretely:

```rust
pub struct RunSpec {
    pub run_mode:         RunMode,        // Burden | EmissionRates | SG
    pub run_type:         RunType,        // standard, etc.
    pub area_type:        AreaType,       // sub_area | county | air_basin | air_district | MPO
    pub area_list:        Vec<String>,
    pub area_agg_level:   AggLevel,
    pub cal_year_list:    Vec<u16>,
    pub season_month:     Season,         // Annual | Summer | Winter
    pub time_agg_level:   AggLevel,
    pub vehclass_type:    VehClassType,   // emfac_current | emfac202x | emfac2011 | …
    pub vehclass_list:    Vec<String>,
    pub vehclass_agg_level: AggLevel,
    pub fuel_agg_level:   AggLevel,
    pub model_year_list:  Vec<u16>,
    pub model_year_agg_level: AggLevel,
    pub speed_agg_level:  AggLevel,
    pub speed_list:       Vec<u8>,        // speed-bin IDs
    pub pollutant_list:   Vec<String>,
    pub activity_list:    Vec<String>,
    pub option_list:      Vec<RunOption>, // controls_lcfs, low_nox, controls_smartway, …
    pub save_output_data: bool,
    pub split_output_file: bool,
    // …
}
```

A second `ResolvedRunSpec` (analog of EMFAC's `RunScenario`) is what
calculators see. Resolution happens once at run start and looks up
`vcc`/`gai`/`pol_id`/etc. from the default DB.

---

## 4. Calculator graph / dispatch

This is the **one place we diverge meaningfully from moves.rs**: there is no
runtime DAG artifact to reconstruct from. We hand-curate it, but only after
deriving it mechanically from disassembled bytecode.

### Approach: `emfac-calculator-graph`

A pure data crate whose `lib.rs` literally writes out the DAG as a const data
structure plus a JSON fixture for testing:

```rust
pub const CALCULATOR_DAG: &[ModuleEntry] = &[
    ModuleEntry {
        name: "ac_compressor_on_fractions",
        kind: Kind::Calculator,
        upstream: &[],
        input_tables: &["temp_rhum"],
        output_tables: &["ac_fraction"],
        subscriptions: &[],     // not directly subscribed; called by parent
        registrations: &[],
        applicable_run_modes: &[RunMode::Burden, RunMode::EmissionRates],
    },
    ModuleEntry {
        name: "calc_ber_cf",
        kind: Kind::Calculator,
        upstream: &["ac_compressor_on_fractions", "create_temp_rhum_table"],
        input_tables: &["temp_rhum", "ac_fraction", "exhaust_ber_regressions"],
        output_tables: &["ber_cf"],
        applicable_run_modes: &[RunMode::Burden, RunMode::EmissionRates],
        // …
    },
    // … one entry per top-level function in burden_func/activity_emission_calc/…
];
```

### DAG extraction (Phase 0 deliverable, not assumed)

The existing [orchestration.txt](orchestration.txt) is a flat `co_names`
attribute list — it captures *what* each function references, not the
linear call order with control flow. The DAG cannot be derived from it
directly. Phase 0 produces a real call-graph extractor:

`analysis/extract_call_graph.py` — disassembles every `.pyc` in the bundle via
xdis, walks `co_code` instruction-by-instruction (`LOAD_GLOBAL` →
`CALL_FUNCTION` / `CALL_METHOD` pairs), and emits per-function:

1. The **linear sequence** of calls (preserving order, including control-flow
   branches with annotation).
2. **Conditional gates** (`if myScen.phev_selected: cal_phev_module(...)`)
   extracted from bytecode jumps so the DAG can tag each edge with the
   RunSpec predicate that activates it.
3. The set of **read** and **write** scratch-table names (extracted from
   string constants matching `(CREATE|INSERT|UPDATE|DELETE).*\.\w+_\w+`).

Output: `analysis/call_graph.json` — machine-readable, regenerated on every
CARB release. The hand-curated `CALCULATOR_DAG` in
`emfac-calculator-graph::lib.rs` is **diffed against `call_graph.json` in
CI as a warning, not a hard gate** (see §6 Phase 0.2 — control-flow
recovery from Python 3.12 bytecode is heuristic). The reliable
graph-*completeness* check is Tier 5b (set of tables produced by the SIF
vs emfac.rs; see §5). If CARB adds a calculator and neither the warning
nor Tier 5b catches it, that's a coverage gap to escalate.

### Edge-order verification (Tier 5c)

Table-set diffing catches *missing* calculators but not *wrong-order*
execution: a DAG with the right nodes but the wrong edges produces the
right table names with the wrong contents, which then shows up as a
diffuse tolerance failure with no obvious cause. To localise wrong-order
errors, the per-calculator scratch instrumentation from Phase 0.8
emits a `(calculator_name, pre_state_hash, post_state_hash)` record for
every Calculator that runs in the SIF. emfac.rs's `EmfacEngine` emits
the same record. Tier 5c (`tests/edge_order.rs`) asserts that for every
calculator the *sequence* of pre-state hashes matches between SIF and
Rust runs. A divergence pinpoints the first calculator whose inputs
disagree — which is almost always either (a) a missing upstream edge in
`CALCULATOR_DAG` or (b) a calculator running before one of its true
upstreams. This is the only check that catches "the DAG is plausible
but wrong."

**Avoiding the "alternative valid order" trap.** Two topologically
valid orderings of the same DAG can produce different `pre_state_hash`
sequences for calculators whose true upstreams happen to all complete
before they run — neither order is wrong, but Tier 5c would still
flare. To prevent that: the SIF instrumentation also emits a
`canonical_execution_order.json` recording the *actual* observed
sequence of calculator names; the Rust `CalculatorRegistry` is
constructed to honor that explicit order (lex tie-break is replaced by
a "pin to canonical order when both calculators are in the canonical
sequence" rule). Tier 5c then becomes a pure equality check on hash
sequences across the canonical order; mismatches are *necessarily*
input-state disagreement (i.e., a real upstream-edge bug), not
ordering ambiguity.

Hash compaction: the per-state hash is over the row-major byte
representation of the sorted scratch DataFrame after the same
normalisation Tier 1 applies (sort + FLOAT_DECIMALS rounding). Computing
it is cheap relative to the calculator that produced it.

### Realistic node count

Based on the disassembly so far:

- `burden_func.burden`: ~25 top-level call sites, but several iterate
  (`for gai in gai_list: for cyr in cal_year_list: for month in months: …`)
  and call multi-step submodules. Unrolled into a flat DAG that distinguishes
  pre-loop / per-(gai, cyr, month) / post-loop, this expands to ~50–60 nodes
  for the LD Burden path alone.
- `emfac2013_hd_run.burden_hd_run` (the **HD legacy** entry point, called
  from `ui/run.ThreadedTaskRunEmfac._run_emission_modules` for HD pollutants
  alongside `burden`): ~30 nodes.
- `emrate_ldv`, `emrate_hd`, `emrate_er_aggregation`: ~40 nodes for the
  EmissionRates output path.
- `calc_phev.cal_phev_module` and its inner functions
  (`phev_activity`, `phev_time_off_frac`, `calc_phev_rates`,
  `phev_start_soak_temp_cf`, `phev_activity_emission_calc`,
  `phev_insert_results`, plus `_er` siblings): ~20 nodes that interleave with
  the Burden/EmRate chains.
- Scenario Generator (`sg_*` modules): ~20 nodes.
- Regulatory adjustments (`ghg_reg`, `hd_regs`, `controls_*`, `low_nox`,
  `acc_er_*`, `federal_multipollutant_rule_2024`, `act_rule`, `acf_*`,
  `hd_im_*`): ~25 nodes.

**Realistic total: 130–180 nodes**, not the ~70 the original plan estimated.
Plan for 180.

### Two top-level Burden entry points, not one

`ui/run.ThreadedTaskRunEmfac._run_emission_modules` dispatches to **either**
`burden_func.burden` (LD pollutants and shared logic) **or**
`emfac2013_hd_run.burden_hd_run` (HD pollutants — the EMFAC2013 legacy path,
still active in EMFAC2025). The `EmfacEngine` mirrors this with two
entry points:

```rust
impl EmfacEngine {
    pub fn run_burden(&self,    ctx: &mut ScenarioContext) -> Result<()>;
    pub fn run_hd_legacy(&self, ctx: &mut ScenarioContext) -> Result<()>;
    pub fn run_emrate(&self,    ctx: &mut ScenarioContext) -> Result<()>;
    pub fn run_sg(&self,        ctx: &mut ScenarioContext) -> Result<()>;
}
```

The dispatch logic (which entry points fire for a given RunSpec) is itself
extracted from `_run_emission_modules` bytecode in Phase 0.

### Registry + topological execution

Cribbed from `moves-framework::calculator::registry`:
- `CalculatorRegistry::new(&CALCULATOR_DAG)` validates names are unique,
  upstream references resolve, and every declared `TableWrite::Append` /
  `UpdateWhere` / `DeleteWhere` has a corresponding `TableWrite::Create`
  declared by some upstream calculator.
- `register_calculator(name, factory)` for each ported impl.
- `modules_for_runspec(&resolved)` filters to selected pollutants +
  active options + applicable run mode + transitive upstream closure.
- `topological_order(...)` Kahn ordering, lex tie-break.

### Aggregation roll-up as a post-pass

EMFAC's `area_agg_level` (sub_area / county / air_basin / air_district / MPO)
and `run_mpo` flag roll up per-`gai` results **after** the calculator chain
finishes — this happens in `_run_emissions._generate_reports` /
`report.generate_csv_emissions`. Model it as a framework concern, not a
calculator:

```rust
pub struct OutputProcessor {
    /* … */
}
impl OutputProcessor {
    pub fn rollup_and_write(&self, scratch: &ScratchNamespace, runspec: &ResolvedRunSpec) -> Result<()>;
}
```

Scope clarification:

- **In scope**: the post-calc-chain rollup that EMFAC performs in
  `_run_emissions._generate_reports` *before* report rendering — the
  `output_<calyr>_<gai_or_area>_<…>` MariaDB tables that contain
  emissions/activity *aggregated to the RunSpec's selected
  `area_agg_level`*. These are what gets validated in Tier 0 / Tier 5/6.
- **In scope, capture side**: `dump_output_tables.py` reads the raw
  per-`gai` output tables from MariaDB *and* writes a separate set of
  post-rollup tables matching what `_generate_reports` would feed into
  the CSV/Excel writer. Both layers are committed to
  `canonical-windows/`. The two layers cover (1) raw calculator-chain
  output (catches arithmetic errors that rollup might mask via SUM) and
  (2) what CARB users actually see (the aggregated output).
- **Out of scope (initial)**: CSV/Excel formatting itself (column
  ordering, sheet layout, header text); the `report/csv_writer.py` and
  `report/excel_writer.py` modules are not ported. A future
  `emfac-report` crate can layer formatting on top of the rollup tables.

### Engine

`EmfacEngine` (analog of `MOVESEngine`): parse RunSpec → resolve →
filter+topo-sort → chunk by `(gai, cal_year)` (matching EMFAC's
`PARALLEL_SPLIT_METHOD` strategies) → `BoundedExecutor` (rayon, bounded by
`--max-parallel-chunks`) → one `MasterLoop` per chunk → rollup →
`OutputProcessor.write_parquet`.

EMFAC's `EmfacParallel` offers three split strategies (`1year_1area`,
`1year_all_areas`, `all_years_1area`) — replicate as
`enum ChunkStrategy { OneYearOneArea, OneYearAllAreas, AllYearsOneArea }` with
default `OneYearOneArea`.

**Canonical-capture split strategy is pinned**, not implicit. The split
method affects MariaDB aggregation row order even when
`PARALLEL_MODE = serial` (the loop boundaries determine the order rows
are appended to the working schema). The Windows canonical capture and
the SIF capture both pin **`PARALLEL_SPLIT_METHOD = 1year_1area`** —
the smallest unit of work, which minimizes per-chunk aggregation
ordering effects. The pinned value is recorded in
`validation-reference.toml` alongside `PARALLEL_MODE`; mismatches
between the two reference captures invalidate the comparison.

### Concurrency cap

`emfac-cli` exposes `--max-parallel-chunks N` (default 1), matching the
moves.rs convention. A chunk is whatever unit `ChunkStrategy` produces;
under the default `OneYearOneArea` it is one `(gai, year)` pair, so
each in-flight chunk holds one county's worth of scratch state.

Each chunk holds a full `ScratchNamespace` populated with that chunk's
intermediate tables; on statewide multi-year runs a single GAI's
scratch can reach GB-scale (`emission_rate_exh` alone for a major basin
× all model years × all speed bins). Default 1 keeps statewide runs
safe on a 64 GB workstation; an operator raises it explicitly with
headroom.

Polars and any other rayon-using library inside calculators run on
their own worker pool (sized by `RAYON_NUM_THREADS` or the platform
default); this is independent of the chunk dispatcher and is left to
the operator's environment.

The flag is also surfaced as a `[concurrency]` key in `.ers` files so
RunSpec authors can pin the value that works on their hardware.

### Reference-run determinism contract

The Python reference, regardless of chunk strategy, can produce non-deterministic
output due to multiprocessing queue arrival order — workers append to the
parent's `output` schema in arrival order, and downstream calculators
(`month_accumulate`, rollup `SUM`s) iterate the joined table. The canonical
capture path **must**:

- set `common.config.PARALLEL_MODE = "serial"` (single worker, no manager,
  no queue),
- seed `random.seed(0)` + `numpy.random.seed(0)` +
  `numpy.random.default_rng(0)` before
  `EFMySQL.create_unique_subrun_schemas`,
- call `drop_child_schemas` + `reset_run_schema` + fresh `import_db_func`
  via `seed_and_reset.py` before every fixture,
- clean filesystem artifacts (Excel output dirs, log dirs) from prior
  runs as part of `seed_and_reset.py`,
- not use `EmissionOutputManagement.get_existing_table` (force fresh
  computation; bypass the cache lookup).

The identical determinism prescriptions apply to the Windows canonical
capture (`windows-capture/run-fixture.ps1` calls the equivalent
seed/reset operations against the Windows MySQL instance) so the two
references are directly comparable in Tier 0.

These are enforced by `run-fixture.sh` (single-MySQL config drives `parallel.EmfacParallel` into serial mode; `seed_and_reset.py` handles seeding and cache reset; the `-s` CLI flag keeps outputs in MySQL for lossless capture) and tested by a Tier-1 reproducibility
gate: run the same fixture twice in the SIF, assert byte-identical Parquet.

---

## 5. The validation harness (the core deliverable)

Eight tiers (0, 1, 2, 3, 4, 5a, 5b, 5c, 6) anchored at **Windows
canonical** as the external reproducibility gate. The SIF re-execution
is gated against Windows canonical (Tier 0); emfac.rs is gated against
the SIF (Tier 5/6). Both gates use a relative-with-floor tolerance
calibrated empirically from observed SIF↔Windows and Polars↔MariaDB
self-drift. The two gates compose: agreement at both levels is
agreement with CARB's binary running on CARB's reference platform —
the strongest claim available without source code access.

### Tier 0 — Windows canonical gate (external)

Canonical outputs are produced on a Windows host running the unmodified
`EMFAC.exe` v2.1.0 against each committed `.ers` fixture. The Windows
host's OS build, `EMFAC.exe` SHA256, MySQL version, and the capture
toolchain SHA are pinned in
`characterization/validation-reference.toml`.

#### Capture pipeline (`characterization/windows-capture/`)

1. `run-fixture.ps1` invokes `EMFAC.exe -c -i <fixture-dir> -o <out-dir> -s`
   so the run keeps output tables in MySQL (no CSV report round-trip).
2. `dump_output_tables.py` reads each `emfac_output.*` table via pyodbc +
   SQLAlchemy and writes Parquet via pyarrow with `preserve_index=False`,
   `use_dictionary=False`, no compression, and the *exact same Float64
   bits* as MySQL returns. **No `mysqldump --tab`** — its TSV encoding
   for `DOUBLE` rounds to 15 sig-figs.
3. The resulting `<table>.parquet` files plus a `manifest.json` (table
   list, per-table SHA256, EMFAC.exe SHA256, Windows host pin) are
   signed by the operator and committed to `canonical-windows/<fixture>/`.

#### Tier 0 is gating

The SIF re-execution of each fixture must match the Windows canonical
within the calibrated relative-with-floor tolerance. This is the check
that detects Linux-interpretation drift: any difference in stub
behaviour (`_MEIPASS`, `winreg`), MariaDB-vs-MySQL semantic divergence,
pinned-vs-bundled dependency drift, or PyInstaller bootloader emulation
shows up here. A Tier 0 failure blocks subsequent tiers — there is no
point validating emfac.rs against a SIF that does not faithfully
reproduce Windows EMFAC.

The same tolerance file (`tolerance.toml`) covers both Tier 0
(Windows ↔ SIF) and Tier 5/6 (SIF ↔ emfac.rs). Calibration in Phase
0.7 measures *both* drift sources: Windows-vs-SIF for the same fixture
and SIF-self-drift under permuted MariaDB row order. Per-column
tolerance is set to 5× the larger of the two observed floors.

#### Capture cadence

- Windows canonical re-captured per CARB release (EMFAC.exe SHA changes)
  and on `.ers` fixture additions or modifications.
- Between releases, `canonical-windows/` is immutable; the SIF is
  rebuilt only when its `.def` or `pip-requirements.lock` changes; the
  CI delta is the Tier 0 diff against the pinned canonical.

#### Why CARB-published inventory is not gating

The 2025-edition AB 32 GHG Inventory remains in
`canonical-published/` for **informational** cross-comparison only, for
two reasons documented in the methodology PDF
(`canonical-published/ab32_ghg_2025.pdf`):

1. **The 2025-edition GHG inventory does not use the v2.1.0 binary we are
   porting.** Footnote 13 on page 29 states the inventory's N2O numbers come
   from "an advance copy of draft data" predating EMFAC2025 v2.0.0 — a
   build CARB never publicly released.
2. **The inventory applies a post-EMFAC translation step.** Section B.8.b
   ("There is no change to the **method for using EMFAC model outputs in
   the Inventory**") confirms a translation exists. The "Not Specified"
   sub-sector (~1.4 MMT CO2 in 2023, covering motorcycles via IPCC 1A3biv
   and other reassignments) is a GHG-inventory-team bucketing, not a raw
   EMFAC output category.

The weekly Tier 6 workflow still emits a single
`canonical_comparison_<year>.csv` report per GHG-fixture year listing
the SIF totals next to CARB published totals for CO2, CH4, N2O, and the
LDV/HDV CO2 split — an informational sanity figure for anyone reading
the release. **No threshold; no failure mode.** Expect substantial
divergence on N2O (draft pre-v2.0.0 EMFAC) and on the "Not Specified"
sub-sector (translation step not modeled).

Each `canonical_comparison_<year>.csv` is published with a sibling
`canonical_comparison_<year>.README.md` explaining the gap to any
auditor opening the artifact: which CARB-published value is being
compared, why it's not gating (the two reasons above), what magnitude
of divergence is expected, and where to read the methodology PDF. This
turns a potentially-misleading CSV into a documented informational
artifact rather than a "looks like a validation failure" surprise.

The 2023 statewide totals (extracted into
`canonical-published/carb_onroad_ghg_2000_2023.csv`):

| Sub-sector | CO2 (MMT) | CH4 (MMT) | N2O (MMT) |
|---|---|---|---|
| Light-duty Vehicles | 99.219 | 0.146 | 1.161 |
| Heavy-duty Vehicles | 20.915 | 0.009 | 2.122 |
| Not Specified       |  1.411 | 0.001 | 0.001 |
| **Total**           | **121.545** | **0.156** | **3.284** |

Workshop-slide values (slide 60 jan2024 = ~20 tpd ROG and ~9 tpd NOx for
age-45+ statewide 2030; slide 84 oct2024 = EMFAC202Y/EMFAC2021 ratio
bounds) are likewise captured for informational comparison only.

### Tier 1 — Snapshot format and reproducibility

`emfac-snapshot` is structurally based on `moves-snapshot`. A snapshot is a
directory:

```
<snapshot-dir>/
  manifest.json
  tables/
    <name>.parquet              (sorted by natural key, floats as fixed-decimal strings)
    <name>.meta.json
```

Determinism rules:
- Rows sorted by natural key declared per table in `meta.json`.
- Floats rounded to `FLOAT_DECIMALS` (default 8) and serialized as fixed-decimal
  strings inside Parquet (kills cross-platform float-format drift).
- Uncompressed Parquet, no dictionary, no statistics, fixed `created_by`.
- JSON stable-key-order + trailing newline.

**Reproducibility self-check**: run the same fixture through the SIF twice;
assert byte-identical Parquet output. Catches non-determinism in the reference
(forgotten parallelism, unseeded random, cache leakage from a prior run).
This is the entry condition for capturing a canonical snapshot — never
capture from a non-reproducible run.

`emfac_snapshot::diff_snapshots(lhs, rhs, DiffOptions)` does row-level merge
join on natural key with per-(table, column) relative-with-floor float
tolerance from `characterization/tolerance.toml`.

### Tier 2 — Canonical capture via Apptainer

`characterization/apptainer/emfac-reference.def`:

```dockerfile
Bootstrap: docker
# pinned digest, NOT a sliding tag like ":10.11"
From: mariadb@sha256:<pinned-digest-here>

%files
    EMFAC2025-v2.1.0/_internal/emfac/      /opt/emfac/data/
    EMFAC2025-v2.1.0/EMFAC.exe_extracted/PYZ-00.pyz_extracted/  /opt/emfac/pylib/
    EMFAC2025-v2.1.0/EMFAC.exe_extracted/__main__.pyc           /opt/emfac/__main__.pyc
    apptainer/run-fixture.sh               /opt/emfac/run-fixture.sh
    apptainer/pyinstaller_stub.py          /opt/emfac/sitecustomize.py
    apptainer/seed_and_reset.py            /opt/emfac/seed_and_reset.py
    apptainer/pip-requirements.lock        /opt/emfac/pip-requirements.lock
    apptainer/winreg_stub.py               /opt/emfac/venv/lib/python3.12/site-packages/winreg.py

%post
    # pin CPython patch version explicitly — must match the magic number in the
    # bundle's .pyc files (extract from any .pyc: first 4 bytes are the magic).
    apt-get update && apt-get install -y \
        python3.12=<exact-version> python3.12-venv=<exact-version> libmariadb-dev \
        tk libtk8.6 libtcl8.6                 # required: __main__.pyc imports emfac.ui.gui unconditionally
    python3.12 -m venv /opt/emfac/venv
    # --require-hashes + locked requirements; no network-dependent resolution.
    # IMPORTANT: install pip dependencies BEFORE staging the winreg stub
    # (next block). If winreg.py is on sys.path during pip install, the
    # setuptools-download subprocess crashes on a transitive Windows-registry
    # probe inside pip itself.
    /opt/emfac/venv/bin/pip install --no-deps --require-hashes \
        -r /opt/emfac/pip-requirements.lock

    # PYZ-00.pyz_extracted/emfac/ is a tree of .pyc files extracted by
    # pyinstxtractor-ng; place at site-packages/emfac/ so normal
    # `import emfac.scenario_classes` works.
    cp -r /opt/emfac/pylib/emfac /opt/emfac/venv/lib/python3.12/site-packages/emfac

    # NOW (post-pip) install sitecustomize + winreg stubs.
    # sitecustomize sets sys.frozen=True and sys._MEIPASS=/opt/emfac/data so
    # __main__.pyc's PyInstaller detection
    # (`getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS')`) succeeds
    # without the PyInstaller bootloader actually running. Keep PEP 552
    # hash-based pyc invalidation disabled because we don't ship the source
    # files the hash refers to.
    cp /opt/emfac/sitecustomize.py /opt/emfac/venv/lib/python3.12/site-packages/sitecustomize.py
    # winreg stub MUST return an empty _RegHandle from OpenKey() rather than
    # raising — CPython 3.12 mimetypes (called transitively by openpyxl
    # import) calls winreg.OpenKey(HKEY_CLASSES_ROOT, '') outside any
    # try/except. A raising stub crashes the import chain.
    cp /opt/emfac/winreg_stub.py /opt/emfac/venv/lib/python3.12/site-packages/winreg.py

%environment
    export PYTHONHASHSEED=0
    export PYTHONDONTWRITEBYTECODE=1
    export PYTHONUNBUFFERED=1

%runscript
    exec /opt/emfac/run-fixture.sh "$@"
```

`pip-requirements.lock` is generated by `pip-compile --generate-hashes` from a
top-level `requirements.in` containing (versions per §6 Phase 0.3 recovery):
`mysqlclient`, `pandas==2.2.3`, `numpy==2.2.2`, `openpyxl`, `autologging==1.3.2`,
`tomlkit==0.13.2`, `joblib==1.4.2`, `SQLAlchemy==2.0.37`, `sh`, `Pillow==11.1.0`,
`IPython~=8.31`, **`click==8.1.8`**, **`rich`**, **`xlrd3==1.1.0`**,
`xlsxwriter==3.2.0`, `python-dateutil==2.9.0.post0`, `pytz==2024.1`,
`tornado==6.4.2`, `psutil==6.1.1`, `packaging==24.2`. Hash-pinned; re-resolved
only on intentional version bumps. (Note: `scipy` was previously listed but
does not appear in the EMFAC bundle's PYZ; remove. `click`, `rich`, `xlrd3`
were missing and were surfaced by the Phase 0.1 import smoke test.)

`winreg_stub.py` provides empty `OpenKey`/`QueryValueEx`/`CloseKey` /
`HKEY_LOCAL_MACHINE` constants so that any transitive Windows-only import in
the bundle (IPython, autologging, PyInstaller bootstrap code) doesn't kill
module load. A Phase 0 task: drive `import emfac.scenario_classes`,
`import emfac.burden_func`, etc. with the stub in place and confirm clean
import; widen the stub if other Windows modules surface (`win32api`,
`win32con`, `pywintypes` — provide as no-op shims).

`pyinstaller_stub.py` (loaded automatically via `sitecustomize`):

```python
import sys, os
sys.frozen = True
sys._MEIPASS = "/opt/emfac/data"   # matches the path EMFAC expects for ROOT_DIR
# Block writing of .pyc files since we treat bundled .pyc as authoritative.
sys.dont_write_bytecode = True
```

This is required because `EMFAC.exe_extracted/__main__.pyc` checks
`getattr(sys, 'frozen', False) and hasattr(sys, '_MEIPASS')` early via its
`not_run_from_exer` ("not run from exe") branch. We discovered the check by
running `strings __main__.pyc` (it surfaces `_MEIPASS`, `frozen`,
`not_run_from_exe`, `emfac\__main__.py`) and confirmed via partial
disassembly that the rest of `__main__` then sets up argparse, parses
`-h/-c/-C/-m/-i/-o/-l/-s/-r/-X`, and dispatches via `emfac_cl` (CLI mode)
or `emfac_gui` (GUI mode). The bundled CLI behavior is documented in the
User's Guide pages 28–29.

`run-fixture.sh`:

```bash
#!/usr/bin/env bash
set -euo pipefail
ERS=$1
OUTPUT_DIR=$2

# 1. Start MariaDB with a tmpfs datadir for speed + determinism.
mariadb-init --datadir=/tmp/mdb --user=mysql
mariadbd --datadir=/tmp/mdb --socket=/tmp/mdb.sock --user=mysql &
MDB_PID=$!
sleep 2

# 2. Apply CARB's default DB into a fresh schema. Read-only mount on /opt/emfac/data/db/.
#    Also seeds random.seed(0) + numpy.random.seed(0) + np.random.default_rng(0),
#    drops child schemas, resets working schemas, cleans filesystem artifacts.
/opt/emfac/venv/bin/python /opt/emfac/seed_and_reset.py /opt/emfac/data/db

# 3. Lay out input/output directories the way EMFAC's CLI expects.
mkdir -p "$OUTPUT_DIR/input" "$OUTPUT_DIR/output"
cp "$ERS" "$OUTPUT_DIR/input/"

# 4. Run EMFAC's own headless CLI. -c selects CLI mode; -i / -o set folders;
#    -s keeps final output tables in MySQL (so we can capture rows directly,
#    not via the CSV report writer which would round-trip floats through text).
#    -m points at our pinned single-MySQL config so PARALLEL_MODE stays serial.
/opt/emfac/venv/bin/python /opt/emfac/__main__.py \
    -c -s \
    -m /opt/emfac/mysql_config.toml \
    -i "$OUTPUT_DIR/input" \
    -o "$OUTPUT_DIR/output" \
    -l "$OUTPUT_DIR/emfac.log"

# 5. Capture output. DO NOT use `mysqldump --tab` — its TSV encoding for DOUBLE
#    rounds to 15 sig-figs (lossy round-trip). Instead, dump each output table
#    via pandas+pyarrow into Parquet preserving Float64 bits.
/opt/emfac/venv/bin/python /opt/emfac/dump_output_tables.py \
    --schema emfac_output --output "$OUTPUT_DIR/raw_parquet"

# 6. Hand off to the Rust capture binary for snapshot normalization.
/opt/emfac/bin/emfac-fixture-capture \
    --raw "$OUTPUT_DIR/raw_parquet" \
    --rollup-config "$OUTPUT_DIR/rollup.json" \
    --output "$OUTPUT_DIR/snapshot"

kill $MDB_PID
```

**Why we don't need a custom Tk-bypass driver:** EMFAC ships its own headless
CLI inside `EMFAC.exe`'s `__main__.pyc` PyInstaller entry-point (not in
`emfac/ui/cli.pyc` — which only houses the scenario-generator template
writer). The User's Guide pp. 28–29 documents:

```
usage: emfac [-h] [-c] [-C] [-m MYSQL_CONFIG_TOML] [-i INPUT_FOLDER] [-o OUTPUT_FOLDER]
             [-l LOGFILE] [-s] [-r] [-X]
```

`EMFAC.exe -c` runs in CLI mode reading `_ers.toml` files from the input
folder. After we extract `__main__.pyc` from the PyInstaller bundle (it's at
`EMFAC.exe_extracted/__main__.pyc`), invoking it directly with the
`pyinstaller_stub.py` `sitecustomize` shim in place gives us a fully headless
runner with **no custom Python glue**. This replaces the more invasive
"construct `ThreadedTaskRunEmfac` by hand" approach.

The CLI's `-s` flag keeps output tables in MySQL (`emfac_output` schema), which
is what we want for the lossless pandas+pyarrow capture in step 5. The default
behavior writes CSV reports to disk, which would force a float→text→float
round-trip we don't want for snapshot validation.

For `PARALLEL_MODE = serial`, the MySQL config file has exactly one `[[MySQL]]`
section with `ncore = 1`, which causes EMFAC's `parallel.EmfacParallel` to
serialize. (The CLI honors the same `common.config.PARALLEL_MODE` constant
the GUI does; we leave it at its default "serial" — confirmed via the workshop
PDFs and the source map.)

**.pyc Linux import risks** — Phase 0 enumerates the failure modes
up-front (no Windows fallback exists):

1. **PEP 552 hash mismatch**: PyInstaller hash-based .pyc files reference an
   original `.py` we don't have. Set `--check-hash-based-pycs=never` (env var
   `PYTHONDONTWRITEBYTECODE=1` plus a `sys.flags`-injecting `sitecustomize.py`
   in the venv).
2. **Magic-number mismatch**: ensure venv CPython patch matches the bundled
   one. Extract magic number from any bundled .pyc; if it doesn't match
   `importlib.util.MAGIC_NUMBER` of the venv interpreter, install the
   matching CPython patch in the SIF — pin the *exact* version.
3. **PyInstaller bootloader hooks**: `pyimod02_importers` patches
   `sys.meta_path`. We're not running the bootloader, so this hook never
   fires, which is fine — but anything that depends on `_MEIPASS` being set
   (PIL data paths, IPython config paths) needs an env-var stub:
   `_MEIPASS=/opt/emfac/data` before importing.
4. **Windows-only transitive imports**: `winreg`, `win32api`, `win32con`,
   `pywintypes`, possibly `wmi`. Pre-install no-op stubs in the venv.
5. **`autologging` at import time**: every `@traced` class decorator patches
   method dispatch at class-definition time. Install real `autologging` from
   PyPI (already in the lockfile). A bad stub would silently break method
   dispatch.
6. **`Pmw` and `tkinter` import side-effects**: the `ui/gui.pyc` module imports
   Tk; if anything non-GUI transitively imports `ui.gui`, the load fails on
   headless Linux. Mitigation: provide a `tkinter` stub or ensure no
   non-GUI module imports the `ui.gui` namespace. (Confirmed from source map:
   `ui.run` imports `report.generate_report` which imports `MySQLdb.cursors` —
   no Tk path. `ui.cli` imports `generate_sg_template` which uses
   `threading.Thread`, also clean. Other non-GUI modules are clean too.)

If Phase 0 cannot satisfy these in 4–6 weeks, the project is blocked — there
is no Windows fallback, and CARB cannot be expected to ship a Linux build.

### Tier 3 — Per-push regression (`crates/emfac-cli/tests/full_suite_regression.rs`)

Runs every fixture in `characterization/fixtures/` through `emfac-cli run`,
asserts:
- each returns `Ok` + non-empty plan,
- the set of output table names exactly matches the set in the canonical
  snapshot's `manifest.json` (catches missing or extra calculators —
  see Tier 5b),
- when env `REGRESSION_SNAPSHOTS_DIR` is set,
  `diff_snapshots(generated, canonical, tolerance)` passes.

### Tier 4 — Concurrency correctness (`tests/concurrency_correctness.rs`)

Runs every fixture at N=1, 4, NCPU; asserts the outputs match across all
three runs. Tests the **Rust** chunked executor only — the Python reference
is always serial. Catches concurrency bugs in emfac.rs, not in EMFAC.

**Byte-identity is *not* asserted across N values.** Polars' rayon-backed
groupby/sum reductions are not bit-stable across thread counts for
`Float64`: SIMD batch reductions partition into chunks whose count and
size depend on the worker pool, and floating-point summation isn't
associative. Tier 4 therefore asserts two things:

1. **Determinism at fixed N**: running the same fixture twice at the
   same `--max-parallel-chunks` value produces byte-identical Parquet.
   Tests that chunk dispatch order is itself deterministic.
2. **Cross-N agreement under the calibrated tolerance**: N=4 vs N=1 and
   N=NCPU vs N=1 must satisfy `diff_snapshots` at the same per-column
   relative-with-floor tolerance used for Tier 5/6. If a column needs a
   looser threshold than Tier 5 (because cross-N float-summation drift
   exceeds Windows↔SIF drift), that's an architectural bug — fix by
   sinking to disk between aggregation stages so the rollup runs on a
   stable chunking; do not loosen the tolerance per-column.

The post-rollup writer in `OutputProcessor` enforces a final
deterministic reduction (sort by natural key + sequential KBN sum on
aggregation columns) so the *written* output is bit-stable across N for
the aggregated columns even when intermediate Polars reductions are
not. Test (1) covers this end-to-end.

### Tier 5a — Per-calculator integration gate (`crates/emfac-calculators/tests/calculator_integration.rs`)

For each Calculator: assert it has ≥1 fixture coverage via shared
`(pollutant_id, process_id)` pairs; diff the scratch tables it writes against
the canonical baseline (captured per-calculator by extending the SIF to dump
intermediate scratch tables, not just final outputs). Runs on every PR — no
Apptainer needed because the diffs use pre-captured snapshots.

### Tier 5b — Missing-calculator detection (`tests/dag_completeness.rs`)

The canonical SIF run dumps the **set of tables** in its `run` and `output`
schemas to `manifest.json` (alongside the actual table data). The Rust
`OutputProcessor` records the analogous set on its side. Tier 5b asserts:

```
set(canonical.tables) == set(emfac_rs.tables)
```

If CARB adds a calculator and the DAG diff (§4) didn't catch it, this test
fires. Failure surfaces as "you produced these tables canonical didn't"
(extra) or "canonical produced these tables you didn't" (missing) — either
way, the registry is out of sync with the reference.

### Tier 6 — Weekly canonical-snapshot regression (`.github/workflows/fixture-suite-weekly.yml`)

On a self-hosted Linux runner pinned to a specific kernel + CPU baseline
(see reproducibility contract below) with `[self-hosted, apptainer,
fakeroot]` labels:

1. Build the SIF if not cached (cache-keyed on `emfac-reference.def`
   SHA256 + `pip-requirements.lock` SHA256).
2. **Tier 0 gate**: for every fixture with a `canonical-windows/<fixture>/`
   baseline, run the SIF and diff its output against the committed
   Windows canonical. **Fail the workflow on any divergence outside
   `tolerance.toml`.** This is the entry condition for any subsequent
   tier.
3. **Tier 1 reproducibility self-check**: run a sentinel fixture twice
   in the SIF; assert byte-identical output. Diagnostic for SIF
   non-determinism (forgotten parallelism, unseeded numpy, cache
   leakage, hash-iteration drift).
4. Run `run-all-fixtures.sh` against canonical Python EMFAC in the SIF.
5. Capture SIF snapshots.
6. **Tier 5/6 gate**: diff every produced SIF snapshot against the
   committed baseline at the current tolerance; diff against emfac.rs
   outputs at the same tolerance.
7. For the GHG-inventory fixtures, also emit the informational
   `canonical_comparison_<year>.csv` reports (Tier 0 published-inventory
   strand; recorded, not gated).
8. Upload JSON diffs, Tier 0 published-inventory comparison CSVs, and
   per-fixture pass/fail manifests as artifacts.

#### Full reproducibility contract

`characterization/validation-reference.toml` enumerates every pin:

| Layer | Pinned value |
|---|---|
| **Windows canonical** | EMFAC.exe SHA256 + Windows OS build + MySQL version + capture-toolchain SHA + dump_output_tables.py SHA |
| **SIF image** | Apptainer image SHA256 |
| **SIF deps** | MariaDB image digest, CPython 3.12 patch version (must match bundle .pyc magic), `pip-requirements.lock` hash |
| **Bundled native deps** | `bundled_deps_manifest.toml` — every `.dist-info`-recovered version from `_internal/` mapped to its PyPI-installable pin (`numpy==1.26.4`, `pandas==2.2.x`, `mysqlclient==2.x`, `scipy`, `openpyxl`, `autologging`, `Pillow`, …) |
| **Host OS** | Self-hosted runner kernel version + glibc version + CPU SIMD baseline (e.g. `x86_64-v3` = AVX2; explicitly *not* AVX-512) — pinned because numpy/Polars reduction trees vary by SIMD width |
| **Default DB** | `_internal/emfac/db/*.sql.zip` SHA256 set + `DB_UPDATES.csv` SHA256 + `DB_UPDATES_PREPROCESSED.csv` SHA256 |
| **Seeds** | `PYTHONHASHSEED=0`, `random.seed(0)`, `numpy.random.seed(0)`, `numpy.random.default_rng(0)` |
| **Fixtures** | Per-fixture `.ers` SHA256 (canonical-windows baseline tied to fixture SHA) |
| **Tolerance** | `tolerance.toml` |
| **Snapshots** | `canonical-windows/<fixture>/*.parquet` SHA256 + `snapshots/<fixture>/*.parquet` SHA256 |

Anyone with Apptainer + fakeroot + the SIF + a Windows host matching the
canonical-windows pin can re-derive everything. Informational
CARB-published numbers (`canonical-published/`) have their own SHA256
manifest but are not part of the gated contract.

### Tolerance config

Float comparisons use **relative-with-floor** tolerance, not absolute. EMFAC
outputs span ~14 orders of magnitude (ammonia per vehicle-second can be
~1e-10 g; county-wide annual CO2 can be ~1e10 tons). Absolute tolerance is
unworkable; bit-identity is unachievable because MariaDB `SUM(double)` over
`GROUP BY` is non-associative and order-dependent, and Polars' SIMD-batched
sums use different reduction trees.

```toml
# All tolerances are relative; columns are compared as
#   ok iff abs(a - b) <= max(rel * max(|a|, |b|), floor)

default_relative   = 1e-9
default_floor      = 1e-12     # below this, anything matches anything

[tables.activity_output]
"vmt"              = { relative = 1e-9,  floor = 1e-3 }
"pop"              = { relative = 1e-9,  floor = 1e-6 }
"trips"            = { relative = 1e-9,  floor = 1e-3 }

[tables.emissions_output]
"emissionQuant"    = { relative = 1e-9,  floor = 1e-12 }

[tables.emission_rates]
"emissionRate"     = { relative = 1e-9,  floor = 1e-15 }
```

The values shown above are **placeholders**. Real tolerance is calibrated
**empirically** in Phase 0.7 with two measurements:

1. **Windows ↔ SIF drift** (Tier 0 floor): run a chosen fixture on both
   the Windows host and the SIF; measure observed per-column delta. This
   captures MariaDB-vs-MySQL float behaviour, bundled-vs-pinned
   dependency drift, and `_MEIPASS`/Linux-interpretation effects.
2. **SIF self-drift** (Tier 5/6 floor): run the same fixture through the
   SIF twice with MariaDB-side row order permuted (forcing different
   `SUM(DOUBLE)` reduction orders by re-importing aggregation source
   tables in different orders).

Set per-column tolerance at 5× the *larger* of the two observed floors.
A column where Windows ↔ SIF exceeds 5× the self-drift floor flags a
real interpretation issue and must be diagnosed, not tolerated.

#### Upper-bound tripwire (anti-circularity)

Tolerance calibration is otherwise self-validating: if Windows↔SIF drift
is large, the tolerance gets calibrated to encompass it, and emfac.rs
then "validates" within a loose tolerance that absorbs the
unfaithfulness. To break that circularity, `tolerance.toml` carries an
**absolute upper bound per column class**:

```toml
# Independent of empirical calibration; if exceeded, the SIF is rejected
# as a reference and the project escalates to "Windows-only canonical."
[max_relative_tolerance]
"emissions_output.emissionQuant"  = 1e-4   # 0.01% — anything larger is not "faithful"
"activity_output.vmt"             = 1e-4
"activity_output.pop"             = 1e-4
"activity_output.trips"           = 1e-4
"emission_rates.emissionRate"     = 1e-4
default                           = 1e-3
```

If Phase 0.7 measures Windows↔SIF drift exceeding the relevant
`max_relative_tolerance` on any aggregated emission column, **the SIF
strand is rejected** and the project falls back to "Windows-only
canonical" (Plan B per §8). The calibrated `tolerance.toml` is allowed
to be tighter than `max_relative_tolerance` but never looser; CI fails
if a per-column entry would exceed the cap.

These caps are placeholders pending Phase 0.7 calibration; the goal is
"tight enough to catch a real interpretation defect, loose enough to
allow MariaDB↔MySQL float-summation noise." Tighten on a future CARB
release if observed drift consistently sits well below the cap.

Forward-error algebra (chain depth × ULP ≈ 1e-13 for EMFAC's
~1000-multiplication chains) is useful as a sanity check but is not the
calibration source; cancellation in correction-factor subtractions can
be tighter or looser than the linear bound depending on operand
magnitudes. Source-side `DECIMAL→Float64` rounding (§2) is included in
the observed floor and therefore in the calibrated tolerance. The
procedure is re-runnable per CARB release as the floor may shift.

The Tier 0 published-inventory comparison (CARB GHG inventory CSVs) has
**no tolerance** — it is informational only and the divergence is a
recorded artifact, not a pass/fail signal.

---

## 6. Migration order (incremental delivery)

Each phase ships with green CI and snapshot tests for everything it produces.
**Risk-adjusted timeline: 28–36 months for full feature parity at sustained
pace; first end-to-end result (one fixture passing) by month 7–9.** Phase 0
is now a 16–20 week multi-deliverable gate that includes Windows canonical
capture, dependency-version reconstruction from the bundle metadata, full
per-calculator scratch instrumentation (promoted from a tier-5a feeder to
the primary porting aid), and `_MEIPASS`/PyInstaller-bootstrap empirical
validation. Phases 3–10 are bounded by porting velocity against
SIF-instrumented baselines for *every* calculator, since Python 3.12
bytecode cannot be reliably decompiled.

#### Staffing assumption

The timeline above assumes:

- **~1.5 FTE Rust engineers** with Polars / Arrow / numerical-software
  background, one of whom is comfortable reading Python 3.12 bytecode
  disassembly (skill: ~2 weeks of ramp-up against EMFAC modules using
  Phase 0.8 pre/post snapshots as ground truth).
- **0.25 FTE domain reviewer** (transportation-emissions modelling
  background, ideally moves.rs or EMFAC operator experience) for
  calculator-correctness spot checks.
- **0.1 FTE Python/MariaDB sysadmin** part-time across Phase 0.4
  (Windows canonical pipeline) and Phase 0.5 (SIF stand-up).

Single-engineer scaling: multiply by ≈2.5–3× (calendar 70–100 months) —
the validation-feedback loop time dominates over headcount in early
phases, so doubling people does not halve calendar time. Disclose the
actual team profile in `README.md` before commitments.

**Bytecode-vs-source porting velocity.** A porter reading disassembly +
pre/post snapshots is empirically ~3–4× slower per calculator than the
same porter reading equivalent Python source. The 20,000-LoC
`emfac-calculators` target is therefore a **floor**, not a midpoint;
Phases 4–6 (the LD/HD/PHEV calculator chains, which carry most of the
imperative table mutation logic) are the most exposed to this
multiplier. If `decompyle3` ships reliable 3.12 support during Phase 0,
treat as a velocity bonus, not a baseline assumption.

### Phase 0 — Bootstrap, Windows canonical, instrumentation (week 1-20, **hard gate**)

The project does not proceed past Phase 0 until every Phase-0 deliverable
passes. The two unrecoverable failure modes are:

- **The `.pyc` bundle won't import or run on Linux.** Mitigation: at
  Tier 0 the canonical pipeline becomes "Windows-only" (skip the SIF
  entirely; gate emfac.rs directly against Windows canonical, accepting
  reduced CI velocity). The Rust port can still proceed; only the SIF
  intermediate is lost.
- **The Windows canonical pipeline cannot be operated.** Mitigation: none.
  Without Windows canonical there is no external ground truth and the
  project cannot deliver an auditable port. This must be cleared in 0.4
  before serious Rust work begins.

Phase 0 deliverables run in approximate parallel (some have
dependencies — see week ranges) but the gate is *all of them*, not the
longest.

**0.1 — Workspace + CI scaffolding + early bundle-import smoke test (week 1-2)**
- Empty workspace, CI mirror of moves.rs (`fmt`, `clippy -D warnings`,
  `build`, `test`, `doc -D warnings`, `cargo deny`, wasm build).
- `moves-snapshot` vendored as a pinned-commit dependency (not copied — see §7).
- **Bundle-import smoke test on Linux** — already exercised empirically
  during plan authoring (see `analysis/smoke-test/`); the SIF strategy
  is **viable**. Result: 30/30 in-scope EMFAC modules import cleanly
  on `python:3.12-slim-bookworm` once the following are in place
  (preserve this checklist as the Phase 0.1 acceptance gate):
  - `sitecustomize.py` sets `sys.frozen=True`, `sys._MEIPASS=/opt/emfac/data`.
  - `winreg.py` stub on `sys.path` (installed **after** pip completes —
    if it's available during pip install, pip subprocess crashes on
    `setuptools` retrieval; install order matters). The stub must
    return an empty `_RegHandle` from `OpenKey()` rather than raising,
    because CPython 3.12 `mimetypes.MimeTypes()` (called transitively
    from `openpyxl` import) calls
    `winreg.OpenKey(HKEY_CLASSES_ROOT, '')` outside any try/except.
  - System tcl/tk packages installed (`apt install tk libtk8.6 libtcl8.6`).
    `__main__.pyc` line 37 imports `emfac.ui.gui` **unconditionally**
    before argparse dispatches to CLI vs GUI mode — so the SIF needs Tk
    libraries even though no GUI ever renders. A `tkinter` stub is the
    alternative but is more invasive.
  - PyPI-installed Linux wheels at the recovered bundle versions
    (see 0.3 — read from `<pkg>/_version.pyc` in the PYZ tree, NOT
    `_internal/*.dist-info/METADATA` which only exists for `attrs`,
    `importlib_metadata`, and a vendored `wheel`).
  - The PYZ-extracted `emfac/` tree copied to `site-packages/emfac/`
    (not the broader `_internal/`, which contains
    `cp312-win_amd64.pyd` binaries that cannot load on Linux).
  - `_internal/emfac/` (data — db ZIPs, evaporative inputs, resources)
    copied to `/opt/emfac/data/emfac/` to satisfy `_MEIPASS` paths.
  - **CLI flag set confirmed empirically** by running
    `python __main__.pyc -h`: `-h -c -C -m -i -o -l -s -r -t -X`.
    The plan previously missed `-t` (test MySQL and input); add it to
    `run-fixture.sh` if useful for SIF smoke checks.
  - **Three pip dependencies** the original plan missed and which the
    empirical run surfaced: `click==8.1.8`, `rich` (version not stored
    in PYZ literals — pin best-effort from PyPI date proximity to the
    EMFAC.exe build), and `xlrd3==1.1.0`. Add to `pip-requirements.in`.
- The captured smoke-test SIF + `import_smoke.py` script in
  `analysis/smoke-test/` are the executable form of this acceptance
  gate; commit them as the Phase 0.1 deliverable.
- **Plan B (Windows-only canonical) is no longer the expected outcome**
  but is retained in §8 as the contingency if a future CARB release
  reorganizes the bundle such that the gates above no longer hold.

**0.2 — DAG extraction (week 1-4)**
- `analysis/extract_call_graph.py` ships; produces `call_graph.json`
  enumerating call-order and read/write scratch-table sets across all 68
  modules. **Extractor is best-effort**: control-flow recovery from
  Python 3.12 bytecode is heuristic.
- The CI diff against `CALCULATOR_DAG` is graded as a **warning, not a
  hard gate**.
- Reliable graph checks layer on top:
  - **Tier 5b** (table-set diff against SIF output) catches missing
    calculators.
  - **Tier 5c** (per-calculator pre-state hash sequence diff; see §4)
    catches wrong-order execution.
  - `extract_call_graph.py` is treated as a low-noise reviewer aid, not
    the primary safeguard.

**0.3 — Bundled-native-dep version reconstruction (week 2-4)**
- **`_internal/*.dist-info/METADATA` is NOT the recovery source.**
  PyInstaller's default `--onefile` build strips dist-info from the
  bundled packages; the EMFAC bundle preserves only three (`attrs`,
  `importlib_metadata`, and a vendored `wheel`). Use this recipe instead:
  - **Primary**: disassemble `<pkg>/_version.pyc`, `<pkg>/version.pyc`,
    or `<pkg>/_version_meson.pyc` under
    `EMFAC.exe_extracted/PYZ-00.pyz_extracted/` with `xdis.load.load_module`
    and read the version string literal out of `co.co_consts`. A
    `__version__ = "X.Y.Z"` binding compiles to a string constant
    matching `^\d+\.\d+(\.\d+...)?$`.
  - **Secondary (for packages that build `__version__` from int parts,
    e.g. IPython)**: read int constants from
    `<pkg>/core/release.pyc` / `<pkg>/_version_info.pyc` and reassemble.
  - **Tertiary (for packages that use `importlib_metadata` at runtime,
    e.g. openpyxl, sh)**: no version literal is preserved. Pin
    best-effort from the EMFAC.exe build date (2025-03-03) against
    PyPI release history. Flag these as "pin-by-date" in the manifest
    so they're audited per CARB release.
- **Empirically recovered for EMFAC2025 v2.1.0** (commit these to
  `bundled_deps_manifest.toml`):

  | Package | Version | Source |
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
  | IPython | 8.31.x | `IPython/core/release.pyc` ints (8,31,'.dev') |
  | MySQLdb (mysqlclient) | 2.0 (literal) | `MySQLdb/__init__.pyc` — low fidelity; pin `mysqlclient` from PyPI by build-date proximity |
  | openpyxl | pin-by-date | runtime `importlib_metadata` lookup; not in PYZ |
  | sh | pin-by-date | runtime `importlib_metadata` lookup; not in PYZ |
  | rich | pin-by-date | not in PYZ (transitive of click? confirmed installed via `__main__.pyc` import chain) |

  The `analysis/smoke-test/` SIF was built against these pins and
  successfully imports every in-scope EMFAC module.
- Generate `pip-requirements.in` from this manifest. Run
  `pip-compile --generate-hashes` against PyPI to produce
  `pip-requirements.lock`. This is the single most important change for
  SIF/Windows fidelity — installing a different numpy ruins float
  reduction trees; installing a different mysqlclient changes `DECIMAL`
  handling on the wire.
- For "pin-by-date" packages, run a Phase 0.7 sub-experiment: do they
  affect numerical output? If openpyxl/sh/rich are I/O-only and not on
  the calculator hot path, version drift is irrelevant. If any are
  surprising, the Tier 0 dry-run drift will surface it.
- Any package whose bundle-shipped version is not on PyPI (CARB-patched
  forks, e.g.) is flagged as a Phase 0 blocker for the SIF strand.
  None observed for EMFAC2025 v2.1.0.

**0.4 — Windows canonical capture pipeline (week 2-6, BLOCKER for project)**

*Operational ownership.* Before any other Phase 0 work is committed:
nominate an **owner** for the Windows host (engineer + named host
identity), get budget for a Windows VM or physical box, and confirm
CARB's licence terms allow third-party canonical capture (EMFAC.exe is
free-to-download but the registration page asserts CARB ownership;
re-publishing canonical outputs is a downstream act and should be
cleared with CARB before commitment). Without an owner and a host,
none of the rest of Phase 0 has a faithfulness gate. **If this is
unresolved at week 1, do not begin Rust work** — proceed with the SIF
strand alone and document it as "self-consistent Linux re-execution,
not gated against CARB's binary."

- Stand up a Windows host (VM or physical) with `EMFAC.exe` installed
  per CARB's official instructions. Record the OS build, EMFAC.exe
  SHA256, MySQL version, Python+pyodbc versions.
- Author `characterization/windows-capture/run-fixture.ps1` + the
  matching `dump_output_tables.py`. Validate that running a fixture
  through the GUI vs `EMFAC.exe -c -i <input> -o <output> -s`
  produces identical MySQL state.
- **Generate the initial `.ers` fixture corpus from the Windows GUI.**
  This converts the "hand-authored fixtures" weakness from §8 into a
  Windows-canonical artifact: the operator opens the GUI, configures
  each canonical scenario (Statewide / Annual / Default Activity /
  CY 2010, 2020, 2023 / GHG / all on-road; plus the simpler
  single-area Phase-0.7 fixture and a Phase-3 activity-only fixture),
  saves the `.ers`, runs it, captures the output. Both the `.ers` and
  the output Parquet go into `canonical-windows/` together.
- Operator runbook (`windows-capture/README.md`) is the project's
  contract for how to re-capture canonical on a new EMFAC release.

**0.5 — Apptainer SIF + headless CLI invocation (week 3-10)**
- `characterization/apptainer/emfac-reference.def` builds successfully
  with the pinned MariaDB image digest and the `pip-requirements.lock`
  from 0.3 (versions matching the bundle).
- `pyinstaller_stub.py` (`sitecustomize`) sets `sys.frozen=True` and
  `sys._MEIPASS=/opt/emfac/data` so `__main__.pyc`'s
  `not_run_from_exer`-style check passes and the bundle's own CLI
  dispatcher routes via `emfac_cl` (CLI mode).
- **Empirical `_MEIPASS` path-resolution audit.** Disassemble
  `common/config.pyc`, `common/db.pyc`, `ui/run.pyc`, and grep the
  bundle for `_MEIPASS`, `sys.frozen`, `os.path.join.*MEIPASS`,
  `pkg_resources`, `importlib.resources`, `ROOT_DIR`. For every
  call site, document what subdirectory of `_MEIPASS` is expected and
  whether `/opt/emfac/data/` covers it. If a call site expects
  `_MEIPASS/_internal/...` rather than `_MEIPASS/...`, adjust the SIF
  `%files` layout. Failure mode: silent fallback to default paths
  could produce sane-looking but wrong-database output, undetectable
  except via Tier 0 diff.
- **DB_UPDATES.csv vs DB_UPDATES_PREPROCESSED.csv — resolved (see §2).**
  Empirically (disassembly of `common/utils.pyc::get_db_version_from_csv`,
  `common/utils.pyc::get_updated_tables_from_csv`,
  `ui/import_db.pyc::ThreadedTaskImportDB.import_tables`): both files
  are *version journals* (newest version first), not ALTER streams.
  Top row's `version` column is the bundle's version. Each subsequent
  row is `version,table,comment,committer,date`; a `!` prefix on
  `table` marks a deletion. At runtime the importer reads them only to
  decide which `*.sql.zip` files to (re-)import incrementally when the
  running MySQL/MariaDB schema lags the bundle. `DB_UPDATES_PREPROCESSED.csv`
  governs the separate `db_preprocessed` schema (the eight preprocessed
  evap tables only, per the file's own 8-line content). emfac.rs needs
  no schema-ALTER overlay model — the `.sql.zip` files **are** the
  schema; the converter reproduces them as a Parquet tree per release.
  `db_preprocessed` is its own root in the converted tree, derivable
  independently. Phase 0.5 retains an empirical *cross-check* step:
  capture the table list + row counts of both `default` and
  `db_preprocessed` schemas immediately after `import_db_func` runs in
  the SIF, and confirm they match the `.sql.zip` enumeration in
  `_internal/emfac/db/` (default) and
  `_internal/emfac/db_preprocessed/` (preprocessed) respectively. A
  mismatch would indicate an undocumented runtime mutation.
- `winreg_stub.py` + any other Windows-only-import stubs sufficient for
  every import surfaced by 0.1's report. Stubs only — do NOT install
  real Windows-targeted packages on Linux.
- `python /opt/emfac/__main__.py -c -i input -o output -s` produces
  numerically-sane output for the simplest Windows-canonical fixture
  (no crashes, all expected tables present, no NaN/Inf in emission
  columns).
- `seed_and_reset.py` does `random.seed(0)` + `numpy.random.seed(0)` +
  `numpy.random.default_rng(0)` + `drop_child_schemas` +
  `reset_run_schema` + fresh `import_db_func` + filesystem-artifact
  cleanup (Excel outputs from prior runs, log dirs) reliably between
  runs.
- **MariaDB ↔ MySQL semantic audit.** Extract from the bundle (a) the
  exact MySQL version CARB validates against, (b) the configured
  `sql_mode`, (c) any explicit `ORDER BY` / index hints in INSERTs
  that imply MySQL stability assumptions. Pin SIF MariaDB to the
  closest semantic match; set `sql_mode` explicitly. Anywhere the
  bundle relies on MySQL-specific behaviour MariaDB doesn't reproduce,
  document the workaround.
- **`EmissionOutputManagement` cache-bypass empirical check.** Two
  back-to-back runs of the same fixture; dump the cache lookup table
  *and* the filesystem artifact set both times; assert both are clean
  when run 2 begins.
- **MariaDB connection-state determinism audit.** Audit MariaDB
  session-level state that could leak into output between runs:
  `LAST_INSERT_ID()` (per-connection counter — does any EMFAC code
  embed it in a row?), `CONNECTION_ID()` (only relevant if it lands in
  a temporary table name), `pseudo_thread_id`, autocommit mode,
  isolation level. Tier 1's twice-in-SIF byte-identity catches the
  aggregate symptom, but a per-connection counter that happens to
  match across runs by chance would mask the leak. `seed_and_reset.py`
  should also close all client-side connections (`mySQL.connection.close()`)
  before each fixture so connection IDs reset deterministically.
  MariaDB server-side `RAND()` is seeded only by `RAND(0)`; grep the
  disassembled bundle's run-time SQL constants for raw `RAND(` calls.
- **Set/dict iteration determinism audit.** Grep the disassembled
  bundle for `set(`/`dict(` construction in the calc-chain hot path;
  for each hit, manually verify iteration order is irrelevant (sorted
  before consumption) or hash-stable under `PYTHONHASHSEED=0`.
- **`autologging` × monkey-patching interaction check.** Confirm that
  user-installed monkey-patches applied at module-load time
  (Phase 0.8's instrumentation) survive autologging's `@traced` class
  decoration. If autologging wraps method dispatch before monkey-patches
  apply, instrumentation needs to attach to autologging's wrappers
  rather than the underlying methods.
- **Tier 1 reproducibility self-check passes**: same fixture twice in
  the SIF produces byte-identical Parquet output. Aggregate symptom
  check.
- **Tier 0 dry run**: run one Windows-canonical fixture through the
  SIF; diff against `canonical-windows/<fixture>/`. Document observed
  drift per column. This is the first empirical check on the entire
  Linux interpretation; differences must be understood before
  calibration in 0.7.

**0.6 — Calculator-trait mutating-spike (week 8-12, parallel to 0.5)**
- Pick `acc_er_module.acc_er_pre` (small, mutates `emission_rate_exh` in
  place). Prototype the Rust `Calculator` trait + `ScratchNamespace` with
  `Append` / `UpdateWhere` semantics. Validate the trait shape with this
  one mutating calculator before scaling out. Confirm the rebuild-then-
  replace cost is acceptable on a realistic input (§3 "Accepted
  performance cost").

**0.7 — Tolerance calibration (week 12-16)**
- Simplest possible single-area, single-year Burden run from the
  Windows-canonical fixture set.
- **Two-source tolerance calibration**:
  - *Windows ↔ SIF drift*: diff per-column SIF output against Windows
    canonical for the calibration fixture.
  - *SIF self-drift*: run the fixture through the SIF with MariaDB
    row-order permuted; measure per-column drift across runs.
- Set per-column tolerance to 5× the larger of the two observed floors.
  Any column where Windows ↔ SIF exceeds 5× the self-drift floor is a
  Linux-interpretation issue and gets diagnosed individually (likely
  outcomes: a bundled-vs-pinned dep version mismatch, an MariaDB
  semantic that didn't match MySQL, an `_MEIPASS` path that silently
  fell back).
- Procedure documented for re-run on every CARB release.

**0.8 — Per-calculator scratch instrumentation (week 4-16, PRIMARY PORTING AID)**

This is **promoted from a tier-5a feeder to the primary porting aid for
Phases 3–10**, because Python 3.12 bytecode cannot be reliably
decompiled. Without source code, the only way a porter understands what
a calculator does is by reading the disassembly *while* observing the
calculator's input/output state on a real fixture. That requires
per-call snapshots of every input table and every mutation.

- Extend the SIF to monkey-patch every top-level function in
  `call_graph.json` (with autologging interaction handled per 0.5):
  - On entry, snapshot every scratch table the function reads (per its
    declared `reads` from `call_graph.json`) to
    `<fixture>/<calculator>/pre/<table>.parquet`.
  - On exit, snapshot every scratch table the function wrote or
    mutated to `<fixture>/<calculator>/post/<table>.parquet`.
  - Record `(calculator_name, pre_state_hash, post_state_hash)` for
    Tier 5c.
- **Must ship before Phase 3 starts.** A calculator port in Phase 3+
  proceeds as:
  1. Read the disassembled bytecode for the calculator.
  2. Read the pre/post scratch tables for a representative fixture.
  3. Implement the Rust calculator.
  4. Run it against the pre snapshot; diff result against the post
     snapshot at calibrated tolerance.
  5. Iterate until pass.
  This makes porting tractable without decompilation; without it, a
  porter is guessing at semantics from instruction streams.
- Per-fixture-run output size is non-trivial (hundreds of tables ×
  hundreds of calculators); store in `characterization/intermediate/`
  with retention policy on disk size, regenerated as needed from the
  SIF.

### Phase 1 — Data conversion (week 16-22, overlapping Phase 0 tail)

- `emfac-default-db-convert` ships; runs against the 196 `.sql.zip` files,
  produces partitioned Parquet + manifest.
- `emfac-data-default` ships with `DefaultDb::open` + `scan` + content hash.
- `ResolvedDefaultDb` overlay machinery (§2) ships; tested against the
  documented runtime mutations (`set_correct_temp_rhum`,
  `preprocess_co2_accf_adjustment`) and the `DB_UPDATES` stream
  reconciled in Phase 0.5. Overlays carry `(schema, frame)` pairs so
  schema-add and column-type ALTERs can be modeled without rewriting
  the on-disk Parquet tree.
- Schema registry populated for all 197 static tables.
- Snapshot test: read every table, write back to snapshot, diff against a
  capture of the same table from MariaDB via the SIF. Catches
  type-conversion bugs. `DECIMAL→Float64` source-side rounding is
  expected; the diff uses a **placeholder broad tolerance** (1e-6
  relative, 1e-9 floor) pending the Phase 0.7 calibration. The
  placeholder is overwritten in `tolerance.toml` once 0.7 measures
  real drift.

### Phase 2 — Framework scaffolding (week 20-26)

- `emfac-data` ships: `PollutantId`, `ProcessId`, `GaiId`, `VccId`, `RunMode`,
  `FuelId` enums + phf lookups against the default DB.
- `emfac-runspec` ships: serde TOML round-trip with all `EmfacScenario`
  fields. **TOML compatibility golden tests** confirm `toml-rs` accepts
  every `.ers` file `tomlkit` accepts (and rejects the same ones).
- `emfac-framework` Calculator / `ScratchNamespace` (with all five
  `TableWrite` variants) / `ScenarioContext` / `ResolvedRunSpec` /
  `MasterLoop` / `OutputProcessor` (with rollup) skeletons. Engine returns
  empty output.
- Two engine entry points: `run_burden` and `run_hd_legacy`.
- `emfac-cli run --runspec foo.ers` works end-to-end, produces an empty
  `emfac_output.parquet`-shaped file. Regression test passes (because
  canonical output for an empty calculator set is also empty).

### Phase 3 — First calculator + activity pipeline (week 23-32)

Start with `ac_compressor_on_fractions` (49 LoC, pure arithmetic) to
validate the architecture end-to-end. Then port the activity pipeline:

- `activity_emission_calc.{activity_emission_calc, emrate_activity, emrate_activity_agg}`
- `age45_plus.{add_age45plus_pop, age45plus_activity}`
- `area_spd_frac.{area_speed_frac_calc_ld, area_speed_frac_calc_hd, area_speed_frac_calc}`
- `evaporative::generate_activity` (per liquid_leaks, permeation, tank_vapor_venting)
- `ldv_activity_post_processing::{activity_post_process, _add_act_lhd_public_other}`
- `hd_activity_post_processing::{hd_activity_hr_spd, hd_activity_selected_tables_creation, hd_activity_post_process}`
- `activity_output::{create_final_activity_tables, insert_ldv_activity_output, insert_hd_activity_output, split_bev_fcev_activity, generate_all_activities, preprocess_activity_output, get_activity_table_columns}`
- `energy_consumption::calculate_energy_consumption`
- `h2_consumption::calculate_h2_consumption`

End of Phase 3: a "no emissions, activity-only" fixture passes
row-for-row at the calibrated tolerance.

### Phase 4 — Burden core LD path (week 31-44)

The heart of EMFAC, LD side:

- `start_cf.{start_base_cf, time_off_frac, start_soak_cf, start_soak_cf_emrate, start_tcf_b1, start_weighted_tcf, start_cf_independent}` — **all 7 callables**, not just `start_cf`
- `create_tables.{create_er_table, create_final_tables, create_temp_rhum_table, emrate_create_ber_table, emrate_create_er_table}`
- `calc_exhaust_bers.{ex_techgroup_my, calc_exhaust_bers}`
- `calc_ber_cf.{exhcf_temp, exhcf_rh, exhcf_ac, exhcf_fuel, calc_ber_cf}`
- `calc_emissions.{calc_emissions, emrate_calc_emission}`
- `calc_rates.calc_rates` + `calc_rates_emrate.{get_temp_rhum, calc_rates_emrate}`
- `calc_average.{month_accumulate, month_average}`
- `acc_er_module.{acc_er_pre, acc_er_post, emrate_acc_er_pre}`
- `insert_results.{insert_results, emrate_insert_results}`
- `speciation_og_pm.speciation`
- `calc_ammonia.calc_ammonia`
- `calc_ubus.{cal_ubus_ei, ubus_activity, ubus_emissions_hd, ubus_emissions_ld, ubus_insert_results}` + `_emrate` sibling

End of Phase 4: full LD Burden mode passing against canonical for the
golden fixture.

### Phase 5 — Burden HD legacy path (week 43-52)

The HD entry point `emfac2013_hd_run.burden_hd_run` and its chain. ~30 nodes:

- `calc_emissions_hd.{hd_activity_hr_spd, hd_runex_ei, hd_idlex_ei, hd_start_ei, hd_brakewear_ei, hd_tirewear_ei, insert_result, select_temp_rhum}`
- `calc_emissions_ng.{ng_runex_ei, ng_idlex_ei, ng_start_ei, ng_brakewear_ei, ng_tirewear_ei, ng_insert_result, ng_swcv_ei}`
- `calc_hd_emission_rates.{hd_running_er, hd_start_er, hd_idle_er}`

End of Phase 5: HD pollutants pass canonical for the golden fixture.

### Phase 6 — PHEV (week 51-60)

PHEV gets its own phase because it interleaves with most other modules
(BER, AC, evap, start, idle) and at 1204 source LoC + dual-fuel split is
larger than originally budgeted (target 2200–2800 LoC, not 1800).

- `calc_phev.{cal_phev_module, phev_activity, phev_time_off_frac, calc_phev_rates, phev_start_soak_temp_cf, phev_activity_emission_calc, phev_insert_results}` + `_er` siblings

End of Phase 6: PHEV-included fixtures pass canonical.

### Phase 7 — Evaporative model (week 59-64)

Port `emfac/evaporative/{liquid_leaks, permeation, tank_vapor_venting}.py`.
`tank_vapor_venting.py` is literally MOVES code with `##create.TableName##`
placeholders. **Vendor it independently** in `emfac-evap` with a documented
MOVES-version pin in `emfac-evap/MOVES-VERSION.md` — do not depend on
`moves-evap` even if available. EMFAC ships a specific MOVES vintage's
algorithm + coefficients (the `evap_*` static tables); transitive coupling
to a moves.rs crate that tracks a different MOVES vintage would silently
corrupt outputs. See §7.

### Phase 8 — Regulatory adjustments (week 63-72)

~15 modules under `RunScenario.set_rules`:

- `ghg_reg::phase_i_and_ii` + `ghg::{ghg_diesel_fleet.calc_diesel_ghg, ghg_gasoline_fleet.calc_gasoline_ghg, ghg_output_daily, fuel_to_co2}`
- `hd_regs::{lownox_gasoline, hd_im, warranty, warranty_lownox, lownox_start, hd_im_start, lownox_idle, hdim_idle}`
- `controls_smartway`, `controls_lcfs`, `controls_im`, `controls_pavley_acc`, `controls_opacity_warranty`
- `low_nox`, `federal_multipollutant_rule_2024`, `fed_ctp`
- `act_rule` (Advanced Clean Trucks), `acf_public_only` (Advanced Clean Fleets)

These are the option/control toggles in `RunScenario.set_rules`. Most
**mutate** upstream emission tables (`UPDATE` / `DELETE` against existing
rows) — the `Calculator` trait redesign in §3 is what makes them
expressible. Snapshot tests cover every combination of `option_list`
toggles relevant to the canonical fixture set.

### Phase 9 — Emission Rates mode (PL) (week 71-80)

The `emrate_*` parallel chain in `emrate_ldv.emrate_ldv`,
`emrate_hd.emrate_hd`, `emrate_er_aggregation.emrate_er_aggregation`. Most
`emrate_*` siblings of Phase 4 calculators are already implemented; this
phase wires up the alternate output path and rollup.

### Phase 10 — Scenario Generator mode (week 79-88)

The `sg_*` family (`sg_functions`, `sg_excel_reader`, `sg_excel_writer`,
`generate_sg_template`). Different output shape (activity-only,
pre-emissions, for downstream travel-demand models). Lowest priority; some
users may not need it.

### Phase 11 — Polish, wasm, docs (ongoing)

- `emfac-wasm` cdylib + JS bindings (mirror `moves-wasm`).
- `docs/developer-guide.md`, `docs/migration-guide.md`.
- Tighten `tolerance.toml` where the algebra permits, but accept that
  bit-identity is not achievable across Polars and MariaDB; document the
  irreducible floor (1e-9 relative is realistic; 1e-12 with sink-to-disk
  fences between aggregation stages may be reachable for some columns).
- Auto-update of default DB when CARB ships a new EMFAC2025 patch
  (`emfac-default-db-convert` becomes a release-trigger tool).
- Re-run DAG extraction (`extract_call_graph.py`) on every CARB release;
  diff against `CALCULATOR_DAG` const; surface added/removed/reorganized
  modules as CI failures.

---

## 7. The MOVES integration question (deferred — and constrained)

EMFAC's `evaporative/` is derived from MOVES (tank_vapor_venting.sql credits
Wesley Faler; `evap_*` table names match MOVES). But EMFAC ships a *specific
vintage* of the MOVES algorithm plus the matching `evap_*` static tables
(coefficients). MOVES has evolved since; depending on `moves-evap` directly
means inheriting a different vintage's coefficients than the ones in CARB's
default DB.

**Template-syntax note.** EMFAC's `tank_vapor_venting.py` contains
`##create.TableName##` placeholders — MOVES's SQL-templating syntax
for runtime table-name substitution. Porting it means either:
- Re-implementing MOVES's `##create.X##` template engine inside
  `emfac-evap` (~150 LoC of substitution machinery; carries its own
  version-pin maintenance).
- Or — if and only if `moves.rs/crates/moves-evap` already has the
  ported Rust calculator for the same MOVES vintage as EMFAC ships —
  copying that Rust source into `emfac-evap` and freezing it (still
  vendoring, but at a Rust source level, not a moves.rs crate
  dependency). Verify in Phase 0.1 that the moves.rs `evap_*` table
  coefficients match the EMFAC-shipped ones (compare `evap_*.sql.zip`
  byte hashes against moves.rs's converted fixture); if they don't,
  the vintages diverge and we re-implement from EMFAC's `.py` files.

**Decision: vendor independently from day 1.**

- `emfac-evap` carries its own implementation of liquid leaks, permeation, and
  tank vapor venting, with `emfac-evap/MOVES-VERSION.md` documenting the
  EMFAC-shipped MOVES vintage (extract the algorithm version from the SQL
  comments + the `evap_*` table schemas).
- `emfac-snapshot` is **vendored as a versioned dependency** from
  `github.com/EarthSciML/moves.rs/crates/moves-snapshot` (verified to exist as of plan authoring) at a pinned commit, not
  copied. Vendoring-by-commit gives reproducibility without code drift; if
  moves-snapshot changes, emfac.rs bumps the commit deliberately.
- A future "shared `emissions-snapshot` crate" extraction can happen only if
  both ports converge on identical determinism rules. Don't plan for it.

Rationale: the original "extract a shared crate post-Phase-5" plan creates a
silent-divergence risk that's incompatible with the "auditable, faithful
reproduction" goal. Better to have two clearly-versioned copies than one
shared crate whose version drift you can't track.

---

## 8. Risks and open questions

| Risk | Mitigation |
|---|---|
| **The `.pyc` bundle won't run on Linux.** | **Resolved empirically — viable.** 30/30 in-scope EMFAC modules import cleanly on `python:3.12-slim-bookworm` with: sitecustomize (`sys.frozen=True`, `sys._MEIPASS`), `winreg` stub returning empty handles (NOT raising — CPython 3.12 `mimetypes` calls `OpenKey(HKEY_CLASSES_ROOT, '')` without a try/except), pip-installed Linux wheels at bundle-recovered versions (Phase 0.3 table), and **system tcl/tk libraries** (because `__main__.pyc` line 37 unconditionally imports `emfac.ui.gui` before argparse dispatch). The bundle's own `-h -c -C -m -i -o -l -s -r -t -X` CLI is verified to print help on Linux. **Plan B (Windows-only canonical) is now a contingency**, not the expected path. See `analysis/smoke-test/` for the executable proof. |
| **Linux-interpretation drift from Windows ground truth.** | **Now detectable** via Tier 0 (Windows canonical capture, §5). Every fixture in `canonical-windows/` becomes a per-column drift measurement against the SIF. A SIF column that diverges more than 5× SIF self-drift is a Linux-interpretation defect (likely sources: bundled-vs-pinned dep mismatch, MariaDB-vs-MySQL semantic, `_MEIPASS` silent fallback, autologging interaction). The Phase 0.5 "Tier 0 dry run" makes the first measurement before Phase 0.7 calibration locks in tolerances. |
| **Windows-host operational ownership is unnamed.** | Phase 0.4 now explicitly requires a named owner + provisioned host + cleared CARB licence position **before** committing to Phase 0 onward. If unresolved at week 1, the project proceeds as "self-consistent Linux re-execution," not "faithful reproduction of CARB's binary," and that limitation is disclosed in `README.md`. This is the single biggest non-technical risk to the auditable-faithfulness claim. |
| **Circular tolerance calibration — large drift gets absorbed.** | `tolerance.toml` is capped at the absolute `max_relative_tolerance` values in §5 ("Upper-bound tripwire"): 1e-4 relative on every aggregated emission and activity-output column, 1e-3 default. If Phase 0.7 measures Windows↔SIF drift above the cap for any column, the SIF strand is rejected (Plan B: Windows-only canonical). Definition-of-done (§10) makes the caps an auditable acceptance criterion independent of the calibration data. |
| **Tier 4 byte-identity flakes on multi-core float-summation.** | Tier 4 no longer asserts cross-N byte-identity (Polars' rayon reductions aren't bit-stable across thread counts for Float64). Instead: (a) determinism at fixed N (byte-identical Parquet from twice-the-same run) and (b) cross-N agreement under the calibrated tolerance. `OutputProcessor` enforces a deterministic final reduction (sort + sequential KBN sum) so the *written* output is bit-stable across N for aggregated columns. See §5 Tier 4. |
| **DAG completeness diff misfires on alternative valid orderings.** | The SIF instrumentation emits `canonical_execution_order.json`; the Rust `CalculatorRegistry` honors that order verbatim in tie-break, so any hash-sequence mismatch in Tier 5c is necessarily input-state disagreement, not ordering ambiguity. See §4 "Edge-order verification." |
| **`PARALLEL_SPLIT_METHOD` not pinned in canonical capture.** | The Windows canonical capture and the SIF capture both pin `PARALLEL_SPLIT_METHOD = 1year_1area` (smallest unit of work, minimizes per-chunk MariaDB aggregation ordering effects). Recorded in `validation-reference.toml`; a mismatch between the two reference captures invalidates the Tier 0 comparison. See §4 "Engine." |
| **20,000-LoC `emfac-calculators` target with bytecode-only source.** | Disclosed in §6 as a *floor*, not a midpoint. Bytecode-vs-source porting velocity is empirically 3-4× slower. Phases 4–6 are most exposed; staffing assumption is in §6 ("Staffing assumption"). If decompyle3 ships reliable 3.12 support during Phase 0, that's a velocity bonus, not baseline. |
| **MariaDB connection-state leakage between runs.** | Phase 0.5 audits `LAST_INSERT_ID()` usage in run-time SQL constants, server-side `RAND()` calls, and ensures `seed_and_reset.py` closes all client connections between fixtures so `CONNECTION_ID()`/`pseudo_thread_id` reset deterministically. Tier 1 catches the aggregate symptom; the per-state audit catches root causes. |
| **`tank_vapor_venting.py` `##create.TableName##` MOVES templating.** | §7 now explicitly chooses between (a) re-implementing the substitution engine inside `emfac-evap` (~150 LoC) or (b) copying the moves.rs Rust port if-and-only-if its `evap_*` coefficient vintage matches EMFAC's (`.sql.zip` byte-hash compare in Phase 0.1). The vendoring-by-source-copy fallback preserves version-pin clarity. |
| **`canonical_comparison_<year>.csv` artifact mistaken for a validation failure.** | Each year's CSV is published with a sibling `canonical_comparison_<year>.README.md` explaining the gap (pre-v2.0.0 N2O draft, "Not Specified" translation step), so auditors opening the file see context rather than a surprise. See §5 Tier 0 "informational" paragraph. |
| **Fixture provenance.** | Phase 0.4 generates the canonical `.ers` corpus on the Windows GUI alongside the canonical output capture. The fixtures are no longer hand-authored — they are GUI-saved artifacts that round-trip through CARB's tool. The fixture and the output Parquet ship together in `canonical-windows/<fixture>/`. |
| **Bundled-native-dep version drift between SIF venv and EMFAC bundle.** | **Recovery method corrected** — Phase 0.3 reads `<pkg>/_version.pyc` / `version.pyc` / `_version_meson.pyc` from `PYZ-00.pyz_extracted/` via `xdis.load.load_module`, NOT `_internal/*.dist-info/METADATA` (the bundle only preserves dist-info for `attrs`, `importlib_metadata`, and a vendored `wheel` — PyInstaller strips the rest). 20+ versions empirically recovered and tabulated in §6 Phase 0.3. Three packages (openpyxl, sh, rich) require pin-by-date fallback because they read `__version__` via `importlib_metadata` at runtime and therefore have no PYZ literal. A wrong numpy or pandas version silently changes reduction-tree order; a wrong mysqlclient version changes wire-protocol `DECIMAL` handling. No CARB-patched-fork-on-PyPI conflicts observed for EMFAC2025 v2.1.0. |
| **`_MEIPASS` path layout silent fallback.** | A path inside the bundle that resolves relative to `_MEIPASS` (e.g., `os.path.join(_MEIPASS, "_internal", "emfac", "db", ...)` vs `os.path.join(_MEIPASS, "emfac", "db", ...)`) could partially match the SIF layout and silently fall through to a default path, giving sane-looking but wrong-database output. Phase 0.5 audits every `_MEIPASS`/`ROOT_DIR`/`pkg_resources` call site in the bundle and confirms the SIF `%files` layout covers each one. Tier 0 dry run is the empirical check. |
| **`DB_UPDATES_PREPROCESSED.csv` is not currently accounted for.** | **Resolved** (see §2 note + Phase 0.5). Both CSVs are version journals (newest first), not ALTER streams. `DB_UPDATES_PREPROCESSED.csv` governs the separate `db_preprocessed` schema (the eight preprocessed evap tables only). emfac.rs converts both schemas into separate Parquet roots; no schema-mutation overlays are needed. Phase 0.5 retains a cross-check: confirm SIF post-import table list + row counts match the `.sql.zip` enumeration in both `_internal/emfac/db/` and `_internal/emfac/db_preprocessed/`. |
| **Host kernel / glibc / CPU SIMD baseline drift.** | Numpy and Polars dispatch to SIMD kernels (AVX2 vs AVX-512); the same SIF on different runners can produce different float reduction trees. The reproducibility contract in §5 pins the self-hosted runner kernel, glibc version, and CPU SIMD baseline (e.g. `x86_64-v3` = AVX2 only, no AVX-512). Apptainer image SHA alone is not sufficient. |
| **`numpy.random` and `numpy.random.default_rng` are not seeded by `random.seed`.** | `seed_and_reset.py` now seeds all three: `random.seed(0)` + `numpy.random.seed(0)` + `numpy.random.default_rng(0)`. Pandas operations route through numpy; without numpy seeding any pandas call that touches randomness (sample, shuffle) is non-deterministic and Tier 1 self-check would fire with poor diagnostic value. |
| **`autologging` × monkey-patching ordering.** | `@traced` class decorators wrap method dispatch at class-definition time, before user monkey-patching can attach. Phase 0.5 empirical check confirms instrumentation hooks attach correctly; if not, instrumentation must hook autologging's wrapper layer rather than the underlying methods. Failure mode: per-calculator pre/post snapshots (0.8) silently capture wrapper state instead of real method state. |
| **Python 3.12 bytecode cannot be reliably decompiled.** | `decompyle3`/`uncompyle6` 3.12 support is not yet stable. Mitigation: Phase 0.8 per-calculator scratch instrumentation is promoted from a tier-5a feeder to the *primary* porting aid. Every Phase 3+ calculator port reads disassembled bytecode + pre/post SIF snapshots together — without the snapshots, porting from bytecode alone is infeasible. If `decompyle3` matures during Phase 0, integrate as a reviewer aid, but don't depend on it. |
| **`__main__.pyc` CLI is undocumented by CARB.** | **Empirically verified** — `python __main__.pyc -h` on Linux prints the full usage string with flags `-h -c -C -m -i -o -l -s -r -t -X` (the plan originally listed all of these except `-t`; added). **Important wrinkle discovered:** `__main__.pyc` line 37 imports `emfac.ui.gui` **unconditionally** before argparse dispatches between CLI and GUI mode, so the SIF requires tcl/tk system packages installed (or a `tkinter` stub) even for purely-headless runs. The plan's "bundle's own CLI handles the run, no custom Python glue" claim therefore stands, but with this caveat. **Plan B** (custom `__main__.py` shim that bypasses the bundle entry point) remains on file as the fallback if a future EMFAC release reorganizes `__main__.pyc` in a way that breaks the SIF. Re-validate the CLI dispatcher exists on each CARB release as part of `extract_call_graph.py`. |
| **Polars LazyFrame mutation rebuild-then-replace performance.** | Accepted cost (see §3 "Accepted performance cost"). For hot loops that mutate one scratch table many times, prefer building the full new state and using `Replace` over N `UpdateWhere` calls; documented in `CONTRIBUTING.md`. Re-evaluate only if Phase-4 empirical measurements show scratch-mutation dominates wall time. |
| **Calculator graph: right tables, wrong execution order.** | Tier 5b catches missing tables but not wrong-order. Tier 5c (§4 edge-order verification) compares per-calculator pre-state hash sequences between SIF and Rust runs; a divergence pinpoints the first calculator whose inputs disagree, which is almost always a missing upstream edge in `CALCULATOR_DAG`. |
| **`extract_call_graph.py` heuristic recovery from Python 3.12 bytecode.** | Control-flow recovery from `co_code` is best-effort. Demoted from a hard CI gate to a warning-grade reviewer aid (§6 Phase 0.2). The reliable graph-completeness check is Tier 5b — the set of tables in the SIF `run`/`output` schema vs the set emfac.rs produces. Mis-extracted edges produce noisy diffs that humans triage; missed calculators surface via Tier 5b table-set mismatch. |
| **Per-calculator scratch instrumentation requires monkey-patching the Python bundle.** | Now *primary porting aid*, not just a Tier 5a feeder (Phase 0.8 promoted). Without Python 3.12 decompilation, every calculator port reads disassembled bytecode + pre/post SIF snapshots together. Cost: several weeks of Python instrumentation work in Phase 0; must ship before Phase 3 starts. Failure mode (instrumentation captures wrapper state due to autologging interaction — see separate row) is empirically checked in Phase 0.5. |
| **MariaDB ↔ MySQL semantic divergence.** | Phase 0.5 audits `common/db.pyc` for the CARB-validated MySQL version, configured `sql_mode`, and any MySQL-specific behaviour the bundle relies on. SIF MariaDB is pinned to the closest semantic match; `sql_mode` is set explicitly. Residual divergence (`SUM(DOUBLE)` reduction order, `GROUP BY` non-`ONLY_FULL_GROUP_BY` mode, collation defaults) is **measurable** via Tier 0 (Windows uses CARB's MySQL; SIF uses pinned MariaDB) and the gap is absorbed into per-column tolerance. A divergence wider than the calibrated floor demands diagnosis, not absorption. |
| **Each SIF run re-imports the entire 196-table default DB.** | `seed_and_reset.py` calls a fresh `import_db_func` per fixture so input files are never mutated on disk. Cost: seconds-to-minutes of import per run, multiplied by Tier 1's twice-in-SIF check and Tier 6's full fixture suite. Mitigation if the cycle becomes infeasible: switch `seed_and_reset.py` to `mariabackup`-restore from a frozen freshly-imported snapshot (still satisfies "no input files modified on disk" because the snapshot is a build artifact). |
| **~~`DB_UPDATES.csv` ALTERs change schema, not just data.~~** | **Withdrawn** — empirically falsified in §2 / Phase 0.5. `DB_UPDATES.csv` is a version journal read only by the SIF importer to decide which `.sql.zip` files to refresh; it produces no runtime ALTERs. `ResolvedDefaultDb` overlays carry pure data only. The Rust converter re-runs against each new bundle release; the `db_version` is a manifest tag, not a row to write. Removes a substantial chunk of design surface from §2 (`(schema, frame)` overlay pairs are unnecessary). |
| **`PYTHONHASHSEED=0` is necessary but not sufficient.** | Set iteration order is hash-stable per process under the env var, but a code path that constructs a set from non-hash-stable sources (file globs, dict.keys() from C extensions, JSON ordering on round-trip) can still vary across runs. Phase 0.5 audits the bundle for such constructions in the calc-chain hot path. Tier 1's twice-in-SIF byte-identical check catches the aggregate symptom but provides poor diagnostic if it fires. |
| **`EmissionOutputManagement` cache may leak across runs in non-schema ways.** | `seed_and_reset.py` empties the schema-based lookup *and* the filesystem artifact set (Excel output dirs, log dirs from prior runs). Phase 0.5 empirical check: dump cache state and artifact list before run 2; both must be clean. Tier 1 (twice-in-SIF reproducibility) confirms no cross-run contamination as a final aggregate check. |
| **`tomlkit` vs `toml-rs` round-trip on `.ers` files.** | Now testable against the Windows-GUI-generated `.ers` corpus from Phase 0.4. Phase 2 golden tests confirm `toml-rs` accepts every Windows-saved `.ers` file `tomlkit` accepts (and rejects the same ones). |
| **Float divergence between Polars aggregation and MariaDB aggregation** | Tolerance is relative-with-floor, calibrated empirically in Phase 0.7 from Windows ↔ SIF drift and SIF self-drift. Bit-identity is not pursued because it's not achievable across two unrelated reduction-tree implementations. |
| **EMFAC calculators mutate shared scratch tables** (`acc_er_pre` appends to `emission_rate_exh`; `phase_i_and_ii` updates upstream BER rows; `month_average` reads twelve monthly outputs from a single table). | `Calculator::execute` takes `&mut ScenarioContext`; `ScratchNamespace` exposes `create` / `append` / `update_where` / `delete_where` / `replace` (§3). The trait shape is validated against `acc_er_pre` in Phase 0.6 before scaling out. |
| **MySQL-specific SQL semantics** | `INSERT IGNORE` (Polars: filter pre-join), `ON DUPLICATE KEY UPDATE` (Polars: groupby+last on key), `GROUP BY` over non-grouped columns (MySQL with relaxed sql_mode allows; Polars doesn't — explicit `first()` / aggregation required). Catalog as encountered; document the translation in each calculator's doc comment. **Pin** MariaDB's `sql_mode` in the SIF (`STRICT_TRANS_TABLES,ONLY_FULL_GROUP_BY,NO_ENGINE_SUBSTITUTION` or whatever CARB's deployment uses — extract from EMFAC code or default) so the reference matches a known semantics. |
| **MariaDB sort stability** | MySQL `ORDER BY` is stable for equal keys; Polars sort isn't by default. Add `.sort_by_exprs(..., maintain_order=true)` where the result feeds downstream order-dependent logic. |
| **Source-side `DECIMAL→Float64` rounding** | DECIMAL columns (`decimal(25,20)` in `regression_coeff`, `decimal(12,2)` in `fuel_cf_data_*`, `decimal(10,1)` speed-bin midpoints) are converted to `Float64` at import time (§2). Rounding is non-zero but bounded; absorbed into the per-column relative-with-floor tolerance calibrated in Phase 0.7. Polars `Decimal(p,s)` arithmetic was rejected for incomplete-op coverage and performance reasons. The Windows reference is also pandas-on-mysqlclient which yields Float64 for DECIMAL → so the two sides face the same conversion floor and Tier 0 measures their joint residual. |
| **Calculator graph errors** (missing calc, wrong-edge order, wiring) | Four independent checks: (a) Registry validates declared `reads`/`writes` at construction time. (b) `extract_call_graph.py` diff vs `CALCULATOR_DAG` (warning-grade). (c) Tier 5b (`dag_completeness.rs`) — table-set equality. (d) Tier 5c (`edge_order.rs`) — per-calculator pre-state hash sequence equality (catches right-tables-wrong-order). |
| **Two top-level Burden entry points** (`burden_func.burden` and `emfac2013_hd_run.burden_hd_run`), both active in EMFAC2025 | `EmfacEngine::run_burden` and `EmfacEngine::run_hd_legacy`; dispatch logic extracted from `_run_emission_modules` bytecode (§4). |
| **EMFAC's `RunScenario` carries computed state** (`gai_list`, `vcc_list`, table-name selections, option resolutions) | `ResolvedRunSpec` (§3) carries all of it. Resolution happens once at run start; resolved struct is immutable post-construction. |
| **Default-DB runtime mutations** (`set_correct_temp_rhum`, `preprocess_co2_accf_adjustment`, `DB_UPDATES.csv` ALTERs, `db_version` row) | Modeled as `ResolvedDefaultDb` overlays on top of the immutable Parquet tree (§2). No input files are modified on disk. SIF replicates by fresh-importing the default DB into MariaDB before every run, then applying mutations only in the working schema. |
| **CARB releases EMFAC patches** | Release checklist: (1) re-run `emfac-default-db-convert` against the new ZIP, producing a new content-hashed Parquet tree. (2) re-capture Windows canonical for every fixture using `windows-capture/run-fixture.ps1` on the new EMFAC.exe. (3) regenerate `bundled_deps_manifest.toml` from new `_internal/*.dist-info`; bump `pip-requirements.lock`. (4) re-run `extract_call_graph.py` against the new bundle; CI surfaces DAG diffs (warning-grade). (5) re-calibrate tolerance per Phase 0.7. (6) regenerate informational `canonical_comparison_<year>.csv` reports; baseline drift recorded, not gated. |
| **Reference random/timestamp non-determinism** | `seed_and_reset.py` seeds `random.seed(0)` + `numpy.random.seed(0)` + `numpy.random.default_rng(0)` before `EFMySQL.create_unique_subrun_schemas`. Schema names are process-internal and don't affect output numerics. `PYTHONHASHSEED=0` set in SIF env. Tier 1 reproducibility self-check confirms two SIF runs produce byte-identical output. The same seeding is applied to the Windows canonical capture so Tier 0 comparison is meaningful. |
| **Parallelism non-determinism in reference** | Pin `PARALLEL_MODE = "serial"` in both the SIF and the Windows canonical capture (§4 reference determinism contract). Tier 4 tests Rust-side parallelism only; both Python references are always serial. Rust-side parallelism is capped by `--max-parallel-chunks` (default 1) so out-of-the-box statewide runs are memory-safe. |
| **`EmissionOutputManagement` caching leaks across runs** | `seed_and_reset.py` drops all child schemas, resets `run`/`output`/`sg` schemas, and cleans filesystem artifacts (Excel output dirs, log dirs) before every fixture. The bundle's own CLI dispatcher (`emfac_cl` in `__main__.pyc`) does invoke `EmissionOutputManagement.get_existing_table` along the normal run path, but after `seed_and_reset.py` both the lookup table and the filesystem cache are empty, so the cache miss forces fresh computation. Tier 1 (twice-in-SIF reproducibility) confirms no cross-run contamination. |
| **EmfacScenario state mutation across `set_sg` / `set_pl`** | Done once during `RunScenario.__init__` before resolution. `ResolvedRunSpec` captures the post-mutation state. |
| **Run-mode-specific DAG edges** | Each `ModuleEntry` tagged with `applicable_run_modes: &[RunMode]`. `modules_for_runspec` filters on it. |
| **Aggregation roll-up not happening inside calculators** | `OutputProcessor::rollup_and_write` (§4) handles `area_agg_level` / `run_mpo` roll-ups after the calculator chain finishes. Reports themselves stay out of scope, but the rollup is in scope because canonical CARB outputs are post-rollup. |
| **Runtime scratch tables with data-dependent shape** (e.g., `activity_temp` has three different shapes across `burden` / `emrate_activity` / `emrate_activity_agg`) | `ScratchTable<H: TableShape>` with runtime-validated variants (§2). Realistic surface: 250–400 typed (handle, variant) pairs. |
| **TSV round-trip lossiness** | Don't use `mysqldump --tab`. Dump output tables via pandas+pyarrow to Parquet inside the SIF, preserving Float64 bits (§5 `run-fixture.sh`). |
| **PHEV interleaves with most modules** | Phase 6 dedicated to PHEV; 2200–2800 LoC budget (§6). |
| **Apptainer not on standard GHA runners** | Self-hosted runner required for Tier 6 weekly. Tier 3 / 4 / 5 don't need Apptainer (they diff against pre-captured snapshots). |
| **SIF dependencies un-pinned** | `pip-requirements.lock` is hash-pinned (`pip-compile --generate-hashes`); MariaDB image pinned by digest, not tag; CPython patch version explicit. `validation-reference.toml` enumerates every pin (§5 Tier 6 contract). |
| **TOML parsing differs between tomlkit (Python) and toml-rs (Rust)** | Phase 2 golden tests confirm equivalent parses on every `.ers` fixture. |
| **Performance / memory** for statewide multi-year runs producing GB-scale scratch tables | `ScratchNamespace` sinks LazyFrames to temp Parquet between phases when plan depth grows; budgeted as part of `OutputProcessor`. **`--max-parallel-chunks` defaults to 1** for memory-safe out-of-the-box behaviour; operator raises it explicitly with headroom. Reference SIF likely needs ≥64 GB RAM for statewide runs; document in `validation-reference.toml` including Windows host requirements for canonical capture. |
| **Scenario Generator's preprocessed activity tables write to default schema** | Out of scope until Phase 10. When SG ships, model the preprocessed table writes as named overlay outputs in `ResolvedDefaultDb` rather than writing back to disk. |
| **Custom user inputs (VMT/speed-fraction overrides via Excel)** | Out of scope initial; deferred to a future `emfac-importer` crate. RunSpec field `custom_vmt_type` and `custom_speed_fractions` documented but not exercised by canonical fixtures. |

---

## 9. Crate-by-crate summary

| Crate | LoC est. | Mirrors | Notes |
|---|---|---|---|
| `emfac-data` | 1,000 | moves-data | Definitional enums, phf, output schema |
| `emfac-default-db-convert` | 2,500 | moves-default-db-convert | One-shot tool; `DECIMAL→Float64` conversion (§2) and YEAR quirks |
| `emfac-data-default` | 1,200 | moves-data-default | Lazy reader + `ResolvedDefaultDb` overlay (carries `(schema, frame)` pairs to model schema-mutation ALTERs) + content hashing |
| `emfac-framework` | 10,000 | moves-framework | Calculator + ScratchNamespace (mutating) + Registry + MasterLoop + Engine (run_burden + run_hd_legacy + run_emrate + run_sg) + OutputProcessor with rollup |
| `emfac-runspec` | 2,000 | moves-runspec | TOML only + ResolvedRunSpec with derived state + tomlkit-compat tests |
| `emfac-calculator-graph` | 1,200 | (no analog — handwritten) | DAG as const data; ~180 nodes; JSON fixture; diffable vs `call_graph.json` |
| `emfac-calculators` | 20,000 | moves-calculators | The main porting effort; includes mutating-calculator support code |
| `emfac-evap` | 2,000 | (independently vendored from MOVES) | Tank vapor venting + permeation + liquid leaks; pinned MOVES-vintage |
| `emfac-snapshot` | (vendored from moves-snapshot) | moves-snapshot | Versioned-dep, not copied |
| `emfac-fixture-capture` | 2,000 | moves-fixture-capture | Drives reference EMFAC headlessly, captures snapshots via pandas+pyarrow |
| `emfac-cli` | 1,200 | moves-cli | `emfac run` binary; exposes `--max-parallel-chunks` (default 1, matches moves.rs convention) |
| `emfac-wasm` | 800 | moves-wasm | cdylib + rlib |
| **total** | **~44,000** | | (vs ~25k EMFAC SLOC — Rust is ~75% verbose here, larger than the original estimate because mutating-calc support code, `ResolvedDefaultDb` overlays with schema-mutation support, and rollup add framework surface) |

---

## 10. Definition of "done"

The port is complete when:

1. **Functional**: For every fixture in `canonical-windows/`, all four run
   modes (LD Burden / HD legacy / EmRate / SG) produce snapshots that
   `diff_snapshots(rust, sif) -> Ok` **and**
   `diff_snapshots(sif, windows_canonical) -> Ok` at the empirically
   calibrated relative-with-floor tolerance.
2. **Anchored to Windows canonical** (the substantive faithfulness claim):
   The composition of the two snapshot diffs above gates emfac.rs against
   CARB's binary running on CARB's reference platform. The defensible
   claim is "emfac.rs reproduces, within calibrated tolerance, the same
   outputs CARB's Windows-shipped EMFAC v2.1.0 binary produces on the
   same fixtures." External CARB-published numbers (2025-edition GHG
   inventory) are recorded as informational `canonical_comparison_<year>.csv`
   artifacts (Tier 0 inventory strand) but are not gating; see §5 Tier 0
   §"Why CARB-published inventory is not gating".
3. **Quantified upper bounds** (independent of calibration; auditable):
   The calibrated `tolerance.toml` must everywhere be **at or below**
   the absolute caps in `max_relative_tolerance` (see §5
   "Upper-bound tripwire"): 1e-4 relative on every aggregated
   emission column (`emissions_output.emissionQuant`,
   `emission_rates.emissionRate`), every activity-output column
   (`activity_output.{vmt, pop, trips}`), and 1e-3 relative as the
   global default. An auditor can verify these caps independently of
   the calibration data: open `tolerance.toml`, every entry's
   `relative` is ≤ the corresponding cap in `max_relative_tolerance`.
   A column whose Windows↔SIF or SIF↔Rust drift would require a looser
   tolerance than its cap fails the project (the SIF strand or the
   Rust port, respectively, is rejected for that column).
4. **Reproducible**: Anyone with Apptainer + fakeroot + a Windows host
   matching the canonical-windows pin can re-derive every snapshot.
   The reproducibility contract is enumerated in
   `characterization/validation-reference.toml` (see §5 Tier 6 full
   contract table): Windows host pin (OS build, EMFAC.exe SHA256, MySQL
   version, capture-toolchain SHA), SIF Apptainer image SHA, MariaDB
   image digest, CPython patch version, `pip-requirements.lock` hash,
   `bundled_deps_manifest.toml` (versions matching the bundle's
   `.dist-info`), host kernel + glibc + CPU SIMD baseline,
   default-DB ZIP SHA, `DB_UPDATES.csv` + `DB_UPDATES_PREPROCESSED.csv`
   SHA, seeds (`PYTHONHASHSEED=0` + `random.seed(0)` +
   `numpy.random.seed(0)` + `numpy.random.default_rng(0)`),
   fixture `.ers` bytes, and `tolerance.toml`. **No input data files
   are modified on disk.** Informational CARB-published numbers in
   `canonical-published/` have their own SHA256 manifest but are not
   part of the gated contract.
5. **CI green**: All eight tiers (0 Windows canonical gate, 1 SIF
   reproducibility, 2 capture format, 3 regression, 4 concurrency,
   5a per-calculator integration, 5b DAG completeness, 5c edge-order,
   6 weekly full-suite) pass on every PR / on the schedule for tier 6.
   DAG-extraction diff (`extract_call_graph.py` vs `CALCULATOR_DAG`)
   is part of CI as a warning-grade signal and fires on any
   CARB-release-induced drift.
6. **Embeddable**: `emfac-wasm` builds for `wasm32-unknown-unknown` and
   runs a fixture in-browser producing the same Parquet bytes as the
   native build (within Tier 5 tolerance — WASM may use different SIMD
   reduction trees, so bit-identity is not required).
7. **Documented**: `CONTRIBUTING.md` walkthrough for adding a calculator
   (covering the mutating-calculator pattern, the declared-reads/writes
   contract, the tolerance-debugging workflow, the Replace-vs-N×UpdateWhere
   performance guidance from §3); per-crate `lib.rs` overviews;
   `characterization/README.md` explaining the eight-tier validation
   hierarchy and how to interpret a failed snapshot diff;
   `characterization/windows-capture/README.md` runbook for canonical
   re-capture on a new CARB release.

Bit-identity (tolerance = 0) is **not** a stated goal and is unlikely
to be achievable across Polars, MariaDB, and MySQL given non-associative
float summation in all three engines and the source-side `DECIMAL→Float64`
floor. The strongest publishable claim is "emfac.rs reproduces, within
the calibrated relative-with-floor tolerance, the outputs of CARB's
Windows-shipped EMFAC v2.1.0 binary, validated end-to-end via the
Apptainer SIF re-execution as a CI intermediate." Tightening tolerance
below the calibrated floor requires sink-to-disk fences between
aggregation stages to force evaluation order; pursue selectively where
the algebraic chain depth permits.

---

## Appendix A — Module-to-calculator mapping (full Phase 3-9 detail)

Phase column shows where the calculator is ported. "LoC source" is the line
count from the disassembled .pyc files (see `analysis/count_lines.py`).
"LoC target est." accounts for Rust verbosity + mutating-calculator scaffolding
+ explicit type handling for decimals and runtime-shape variants.

| EMFAC Python module | Rust calculator name | Phase | LoC src | LoC tgt |
|---|---|---|---|---|
| `burden_func.burden` | `EmfacEngine::run_burden` (orchestration) | 2 | — | — |
| `emfac2013_hd_run.burden_hd_run` | `EmfacEngine::run_hd_legacy` (orchestration) | 2 | — | — |
| `emrate_ldv.emrate_ldv` | `EmfacEngine::run_emrate_ldv` (orchestration) | 9 | — | — |
| `emrate_hd.emrate_hd` | `EmfacEngine::run_emrate_hd` (orchestration) | 9 | — | — |
| `emrate_er_aggregation` | `EmrateErAggregation` | 9 | ~250 | 400 |
| `activity_emission_calc` | `ActivityEmissionCalc` + `EmrateActivity` + `EmrateActivityAgg` | 3 | ~400 | 700 |
| `age45_plus.{add_age45plus_pop, age45plus_activity}` | `Age45PlusPop` + `Age45PlusActivity` | 3 | ~150 | 250 |
| `area_spd_frac.{area_speed_frac_calc_ld, _hd, _calc}` | `AreaSpeedFracLd` + `AreaSpeedFracHd` | 3 | ~300 | 500 |
| `ldv_activity_post_processing` | `LdvActivityPostProcess` | 3 | ~250 | 400 |
| `hd_activity_post_processing` | `HdActivityPostProcess` + 2 helpers | 3 | ~400 | 650 |
| `activity_output` (7 callables) | `ActivityOutputAssemble` + 6 helpers | 3 | ~600 | 1000 |
| `energy_consumption.calculate_energy_consumption` | `EnergyConsumption` | 3 | ~150 | 250 |
| `h2_consumption.calculate_h2_consumption` | `H2Consumption` | 3 | ~100 | 180 |
| `start_cf` (7 callables) | `StartBaseCf` + `TimeOffFrac` + `StartSoakCf` + `StartSoakCfEmrate` + `StartTcfB1` + `StartWeightedTcf` + `StartCfIndependent` | 4 | 396 | 850 |
| `calc_exhaust_bers.{ex_techgroup_my, calc_exhaust_bers}` | `ExTechgroupMy` + `ExhaustBaseEmissionRates` | 4 | 376 | 600 |
| `calc_ber_cf` (5 callables) | `ExhcfTemp` + `ExhcfRh` + `ExhcfAc` + `ExhcfFuel` + `BasicEmissionRateCorrectionFactors` | 4 | 446 | 800 |
| `ac_compressor_on_fractions` | `AcCompressorOnFractions` | 3 | 49 | 80 |
| `calc_emissions.{calc_emissions, emrate_calc_emission}` | `LdvEmissions` + `LdvEmissionsEmrate` | 4 | 569 | 900 |
| `calc_rates` + `calc_rates_emrate` | `EmissionRateCalc` + `GetTempRhum` + `EmissionRateCalcPl` | 4 | 1180 | 1900 |
| `calc_average.{month_accumulate, month_average}` | `MonthAccumulate` + `MonthAverage` (mutating) | 4 | 105 | 250 |
| `acc_er_module.{acc_er_pre, acc_er_post, emrate_acc_er_pre}` | `AccErPre` + `AccErPost` + `EmrateAccErPre` (all mutating) | 4 | 376 | 700 |
| `insert_results.{insert_results, emrate_insert_results}` | `InsertResults` + `EmrateInsertResults` (mutating; build progressive output) | 4 | 391 | 700 |
| `speciation_og_pm.speciation` | `OgPmSpeciation` (mutating) | 4 | 213 | 400 |
| `calc_ammonia` | `Ammonia` | 4 | 49 | 80 |
| `calc_ubus` (5 callables) | `UrbanBus` + `UbusActivity` + `UbusEmissionsHd` + `UbusEmissionsLd` + `UbusInsertResults` | 4 | 709 | 1200 |
| `calc_ubus_emrate` (5 callables) | `UrbanBusEmrate` + 4 helpers | 9 | 491 | 850 |
| `calc_emissions_hd` (8 callables) | `HdActivityHrSpd` + `HdRunexEi` + `HdIdlexEi` + `HdStartEi` + `HdBrakewearEi` + `HdTirewearEi` + `HdInsertResult` + `SelectTempRhum` | 5 | 1129 | 2000 |
| `calc_emissions_ng` (7 callables) | `NgRunexEi` + `NgIdlexEi` + `NgStartEi` + `NgBrakewearEi` + `NgTirewearEi` + `NgInsertResult` + `NgSwcvEi` | 5 | 1009 | 1700 |
| `calc_hd_emission_rates.{hd_running_er, hd_start_er, hd_idle_er}` | `HdRunningEr` + `HdStartEr` + `HdIdleEr` | 5 | ~400 | 700 |
| `calc_emissions_hd_emrate` | `HdvEmissionRatesEmrate` (split) | 9 | 822 | 1400 |
| `calc_emissions_ng_emrate` | `NgvEmissionRatesEmrate` (split) | 9 | 893 | 1500 |
| `calc_phev` (9 callables) | `CalPhevModule` + `PhevActivity` + `PhevTimeOffFrac` + `CalcPhevRates` + `PhevStartSoakTempCf` + `PhevActivityEmissionCalc` + `PhevInsertResults` + `_er` siblings | 6 | 1204 | 2500 |
| `evaporative/liquid_leaks` (2 callables) | `LiquidLeaksActivity` + `LiquidLeaksEmissionRates` | 7 | ~400 | 700 |
| `evaporative/permeation` (2 callables) | `PermeationActivity` + `PermeationEmissionRates` | 7 | ~400 | 700 |
| `evaporative/tank_vapor_venting` (2 callables) | `TankVaporVentingActivity` + `TankVaporVentingEmissionRates` | 7 | ~500 | 900 |
| `evaporative/__init__` helpers | `GenerateEvapActivityAggPl` + `AddEmissionRates` | 7 | ~200 | 350 |
| `ghg_reg.phase_i_and_ii` (mutating) | `GhgPhase1And2` | 8 | ~300 | 500 |
| `ghg/ghg_diesel_fleet.calc_diesel_ghg` | `GhgDieselFleet` | 8 | ~200 | 350 |
| `ghg/ghg_gasoline_fleet.calc_gasoline_ghg` | `GhgGasolineFleet` | 8 | ~200 | 350 |
| `ghg/__init__.{ghg_output_daily, fuel_to_co2}` | `GhgOutputDaily` + `FuelToCo2` | 8 | ~150 | 250 |
| `hd_regs` (8 callables, mostly mutating) | `LownoxGasoline` + `HdIm` + `Warranty` + `WarrantyLownox` + `LownoxStart` + `HdImStart` + `LownoxIdle` + `HdimIdle` | 8 | 613 | 1100 |
| `controls_smartway`, `controls_lcfs`, `controls_im`, `controls_pavley_acc`, `controls_opacity_warranty`, `low_nox`, `federal_multipollutant_rule_2024`, `fed_ctp`, `act_rule`, `acf_public_only`, `hd_im` (top-level wrappers) | one mutating calculator per rule | 8 | ~1500 | 2800 |
| `create_tables` (5 callables) | subsumed by `ScratchNamespace` declarations; no Calculator impl | 2 | 219 | — |
| `sg_functions` (12 callables) | `SgDefaultActivityBySpeed` + `SgAdjustmentCalculate` + … (one per callable) | 10 | ~800 | 1500 |
| `sg_excel_reader` / `sg_excel_writer` | out of scope (Excel I/O), or `emfac-sg-excel` future crate | 10 | ~1200 | — |
| `generate_sg_template.ThreadedTaskGenerateSGTemplate` | `GenerateSgTemplate` (driver path only) | 10 | ~200 | 400 |
| `runspec.{generate_file_name, validate_runspec, validate_ers_file}` | in `emfac-runspec` | 2 | ~300 | 500 |
| `scenario_classes.{EmfacScenario, RunScenario}` | `RunSpec` + `ResolvedRunSpec` (resolve fn) | 2 | ~600 | 1200 |
| `common/utils.{DefVehicleClasses, DefAreas, …}` | `emfac-data` lookup machinery | 1, 2 | ~400 | 800 |
| `common/db` | replaced by `ResolvedDefaultDb` + Polars; no port | — | ~600 | — |
| `ui/run.ThreadedTaskRunEmfac` | replaced by `EmfacEngine` (Rust side). Python side uses EMFAC's own `__main__.py -c` CLI inside the SIF; no custom driver | 2 | ~700 | — |
| `report/*` | out of scope initial; rollup logic only lives in `OutputProcessor` | 11 | ~1500 | — |
| `parallel.EmfacParallel` | replaced by Rayon `BoundedExecutor` + `ChunkStrategy` | 2 | ~400 | 600 |
