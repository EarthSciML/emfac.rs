# Phase 0.1 — EMFAC2025 bundle import smoke test (Apptainer)

This is the Phase 0.1 acceptance gate defined in [`plan/PORT_PLAN.md`](../../../plan/PORT_PLAN.md):
**does the CARB-shipped `EMFAC.exe` `.pyc` bundle import and dispatch
its own CLI on Linux?**

Result on `python:3.12-slim-bookworm` against EMFAC2025 v2.1.0
(EMFAC.exe SHA recorded in
[`analysis/FINDINGS.md`](../../../analysis/FINDINGS.md) when finalized):
**30/30 in-scope EMFAC modules import cleanly**, and
`python __main__.pyc -h` prints the documented CLI surface
(`-h -c -C -m -i -o -l -s -r -t -X`). The SIF strategy in
`plan/PORT_PLAN.md` §5 Tier 2 is empirically viable; Plan B
("Windows-only canonical") is a contingency, not the expected path.

## Prerequisites

- Apptainer (or Singularity) ≥ 1.3.
- ≥ 600 MB free disk for the built SIF.
- An unpacked EMFAC2025 v2.1.0 bundle: download from CARB, extract
  `EMFAC.exe` with `pyinstxtractor-ng`, leaving a directory layout
  like:

  ```
  EMFAC2025-v2.1.0/
    EMFAC.exe
    _internal/emfac/...
    EMFAC.exe_extracted/__main__.pyc
    EMFAC.exe_extracted/PYZ-00.pyz_extracted/emfac/...
    ...
  ```

## Build and run

```bash
BUNDLE_ROOT=/abs/path/to/EMFAC2025-v2.1.0 make smoke
```

Equivalently (manual):

```bash
sed 's|{{BUNDLE_ROOT}}|/abs/path/to/EMFAC2025-v2.1.0|g' emfac.def > emfac.generated.def
APPTAINER_TMPDIR=/tmp/apptainer-tmp \
APPTAINER_CACHEDIR=/tmp/apptainer-tmp \
  apptainer build --force emfac-smoke.sif emfac.generated.def
apptainer run emfac-smoke.sif
```

Expected output: 30 `OK` lines and `=== Summary: 30 ok / 0 fail ===`.

## What's in this directory

| File | Purpose |
|---|---|
| [`emfac.def`](emfac.def) | Apptainer build recipe with `{{BUNDLE_ROOT}}` placeholders. |
| [`Makefile`](Makefile) | Driver that substitutes `BUNDLE_ROOT` and runs `apptainer build`. |
| [`sitecustomize.py`](sitecustomize.py) | Sets `sys.frozen=True` + `sys._MEIPASS` so the bundle's PyInstaller detection succeeds without the bootloader. |
| [`winreg.py`](winreg.py) | No-op `winreg` stub. Must return an empty `_RegHandle` from `OpenKey()` rather than raising — CPython 3.12 `mimetypes` (called via openpyxl) calls `OpenKey(HKEY_CLASSES_ROOT, '')` without a try/except. |
| [`import_smoke.py`](import_smoke.py) | The actual gate: imports 30 EMFAC modules and reports pass/fail. |

## Non-obvious gotchas

Documented in [`analysis/FINDINGS.md`](../../../analysis/FINDINGS.md) §2:

1. **`__main__.pyc` is not cleanly headless.** Line 37 imports
   `emfac.ui.gui` unconditionally before argparse dispatches between
   CLI and GUI mode. Hence `apt install tk libtk8.6 libtcl8.6` in the
   `%post` block.
2. **Install order matters**: the `winreg` stub must land on `sys.path`
   *after* pip completes. The pip subprocess uses `winreg` internally
   on Windows and crashes against the stub during the
   setuptools-download step. The `%post` block handles this by copying
   the stub after pip finishes.
3. **`scipy` is not in the bundle.** Three pip dependencies the
   original `PORT_PLAN.md` text missed: `click`, `rich`, `xlrd3`. The
   import smoke test surfaced them.
4. **Bundle native extensions are Windows-only.** Every `.pyd` in
   `_internal/` is `cp312-win_amd64` and cannot load on Linux; the SIF
   copies only the pure-Python `_internal/emfac/` data tree, not the
   broader `_internal/`.

## Relationship to the canonical Apptainer reference

This smoke-test SIF is **not** the canonical reference defined in
`plan/PORT_PLAN.md` §5 Tier 2 — that SIF additionally starts MariaDB,
hashes its pip lockfile, and runs `__main__.py -c -s` against a
fixture. This smoke-test only verifies that the bundle imports. The
canonical reference is a Phase 0.5 deliverable that will live alongside
this directory at `characterization/apptainer/emfac-reference.def`.
