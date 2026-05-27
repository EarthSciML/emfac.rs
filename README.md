# emfac.rs

A Rust port of CARB's EMFAC2025 on-road emissions inventory model,
validated end-to-end against canonical outputs captured on a Windows
host running the unmodified `EMFAC.exe` v2.1.0 binary.

Sister project to [moves.rs](https://github.com/EarthSciML/moves.rs);
shares its repo layout, validation philosophy (snapshot-driven, byte-
or tolerance-bounded), and embeddable / wasm-able data plane (Polars
LazyFrames, no DB server at runtime).

**Status**: planning. Phase 0.1 (bundle import on Linux) is empirically
green; see
[`characterization/apptainer/smoke-test/`](characterization/apptainer/smoke-test/).
No Rust code yet.

## Repository layout

```
emfac.rs/
├── README.md                            (this file)
├── LICENSE
├── plan/
│   └── PORT_PLAN.md                     full port plan: scope, validation tiers, phases, risks
├── analysis/
│   ├── SOURCE_MAP.md                    auto-generated EMFAC Python source map (68 modules, 6 subpackages)
│   ├── db_schema.md                     auto-generated static-DB schema (197 tables)
│   ├── db_schema_runtime.md             auto-generated runtime-table templates (~117 scratch tables)
│   └── FINDINGS.md                      hand-written empirical findings (DB_UPDATES semantics, native-dep versions, Linux-import gotchas)
└── characterization/
    └── apptainer/
        └── smoke-test/                  Phase 0.1 gate: build a SIF that imports the EMFAC bundle on Linux
            ├── README.md
            ├── Makefile
            ├── emfac.def
            ├── sitecustomize.py
            ├── winreg.py
            └── import_smoke.py
```

The crate workspace (`crates/`), the canonical Apptainer reference
(`characterization/apptainer/emfac-reference.def`), and the Windows
canonical capture toolchain (`characterization/windows-capture/`)
arrive in later phases per [`plan/PORT_PLAN.md`](plan/PORT_PLAN.md).

## What "faithful reproduction" means here

The validation chain (`plan/PORT_PLAN.md` §5) is:

1. **Tier 0 — Windows canonical (external)**: CARB's `EMFAC.exe`
   v2.1.0 runs against committed `.ers` fixtures on a Windows host;
   output tables dumped to Parquet via pyodbc+pyarrow (lossless
   Float64). These are the external ground truth.
2. **Apptainer SIF reproduction of Windows canonical**: a Linux SIF
   re-executes the unmodified bundled `.pyc` files (via `__main__.pyc`'s
   own `-c -s` CLI, plus `sys.frozen=True`/`_MEIPASS` stubs and
   matching Linux-wheel pip pins) and must match the Windows output
   within calibrated relative-with-floor tolerance.
3. **Rust port reproduction of SIF**: emfac.rs's output is diffed
   against the SIF snapshot at the same tolerance.

Bit-identity is not the goal and is not achievable across Polars,
MariaDB, and MySQL. The defensible claim is "reproduces CARB's binary
on CARB's reference platform within a calibrated, auditable tolerance
floor with absolute upper-bound caps (`max_relative_tolerance` in
`tolerance.toml`) per `plan/PORT_PLAN.md` §10."

## Reading order

1. [`plan/PORT_PLAN.md`](plan/PORT_PLAN.md) — start here. The full
   plan is long; the table of decisions in §0, the validation tiers
   in §5, the risk table in §8, and definition-of-done in §10 are the
   high-leverage sections.
2. [`analysis/FINDINGS.md`](analysis/FINDINGS.md) — empirical
   findings that inform the plan but aren't derivable from the
   disassembled bundle.
3. [`characterization/apptainer/smoke-test/README.md`](characterization/apptainer/smoke-test/README.md) —
   how to reproduce the Phase 0.1 gate result on your machine.
4. [`analysis/SOURCE_MAP.md`](analysis/SOURCE_MAP.md) and
   [`analysis/db_schema.md`](analysis/db_schema.md) — reference
   material when porting individual calculators.

## License

Apache-2.0. See [`LICENSE`](LICENSE).
