# Phase 0.1 EMFAC bundle import smoke test.
#
# Usage: BUNDLE_ROOT=/path/to/EMFAC2025-v2.1.0 make smoke
#
# BUNDLE_ROOT must point at the directory that contains _internal/ and
# EMFAC.exe_extracted/ (post-pyinstxtractor-ng extraction of EMFAC.exe).

SHELL := /bin/bash
BUNDLE_ROOT ?= $(error set BUNDLE_ROOT=/path/to/EMFAC2025-v2.1.0)
APPTAINER ?= apptainer
SIF := emfac-smoke.sif
DEF := emfac.def
GENERATED_DEF := emfac.generated.def
APPTAINER_TMPDIR ?= /tmp/apptainer-tmp

.PHONY: smoke build run clean

smoke: build run

build: $(SIF)

$(SIF): $(DEF) sitecustomize.py winreg.py import_smoke.py
	@mkdir -p $(APPTAINER_TMPDIR)
	@sed 's|{{BUNDLE_ROOT}}|$(BUNDLE_ROOT)|g' $(DEF) > $(GENERATED_DEF)
	@APPTAINER_TMPDIR=$(APPTAINER_TMPDIR) APPTAINER_CACHEDIR=$(APPTAINER_TMPDIR) \
	  $(APPTAINER) build --force $(SIF) $(GENERATED_DEF)

run: $(SIF)
	@$(APPTAINER) run $(SIF)

clean:
	@rm -f $(SIF) $(GENERATED_DEF)
