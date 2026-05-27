"""Empirical Linux import smoke test for the EMFAC bundle.

Reports, per module, which import succeeds, which fails, and the failure cause.
This is the Phase 0.1 go/no-go.
"""
import importlib
import sys
import traceback

# Set up faux PyInstaller environment before any bundle import
sys.frozen = True
sys._MEIPASS = "/opt/emfac/data"

MODULES = [
    # bootstrap-tier — must succeed for the rest
    "emfac.common.config",
    "emfac.common.utils",
    "emfac.common.db",
    # core orchestration
    "emfac.scenario_classes",
    "emfac.runspec",
    "emfac.parallel",
    # calculator chain heads
    "emfac.burden_func",
    "emfac.emfac2013_hd_run",
    "emfac.emrate_ldv",
    "emfac.emrate_hd",
    "emfac.emrate_er_aggregation",
    # representative calculators (cheap, deep, mutating)
    "emfac.ac_compressor_on_fractions",
    "emfac.acc_er_module",
    "emfac.calc_ammonia",
    "emfac.calc_ber_cf",
    "emfac.calc_exhaust_bers",
    "emfac.calc_emissions",
    "emfac.calc_rates",
    "emfac.calc_phev",
    "emfac.calc_ubus",
    # evaporative subpackage
    "emfac.evaporative.liquid_leaks",
    "emfac.evaporative.permeation",
    "emfac.evaporative.tank_vapor_venting",
    # ghg subpackage
    "emfac.ghg.ghg_diesel_fleet",
    "emfac.ghg.ghg_gasoline_fleet",
    # ui (gui will fail — that's expected; cli & run is what matters)
    "emfac.ui.cli",
    "emfac.ui.run",
    "emfac.ui.import_db",
    "emfac.ui.emission_output_management",
    # report (out of scope but listed for survey)
    "emfac.report",
]

passes = []
fails = []
for m in MODULES:
    try:
        importlib.import_module(m)
        passes.append(m)
        print(f"OK   {m}")
    except Exception as e:
        first_line = (traceback.format_exception_only(type(e), e)[0]).strip()
        fails.append((m, first_line))
        print(f"FAIL {m} :: {first_line}")

print()
print(f"=== Summary: {len(passes)} ok / {len(fails)} fail ===")
print()
if fails:
    print("Failures grouped by error:")
    by_err = {}
    for m, e in fails:
        by_err.setdefault(e, []).append(m)
    for err, mods in sorted(by_err.items(), key=lambda kv: -len(kv[1])):
        print(f"\n  {err}")
        for mm in mods:
            print(f"    - {mm}")
