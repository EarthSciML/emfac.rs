# EMFAC2025 v2.1.0 — Source Code Map

Generated from disassembling Python 3.12 .pyc files extracted via pyinstxtractor-ng + xdis.

> **Hand-written addenda live in [`FINDINGS.md`](FINDINGS.md)** — empirical
> Linux-import behaviour, recovered native-dep versions, semantics of
> `DB_UPDATES.csv`, and other items not derivable from disassembly alone.
> This file is regenerated from the bundle; do not edit by hand.

**Package**: `emfac` — 68 modules across 6 subpackages.

## Table of contents
- [`(top-level)`](#top-level) — 45 modules
- [`common`](#common) — 4 modules
- [`evaporative`](#evaporative) — 4 modules
- [`ghg`](#ghg) — 3 modules
- [`report`](#report) — 3 modules
- [`ui`](#ui) — 9 modules

## `(top-level)`

### `__init__.pyc`
**Imports/names**: `common.config, EMFAC_VERSION, __version__`


### `ac_compressor_on_fractions.pyc`
**Imports/names**: `autologging, logged, traced, ac_on_fractions`

**Defines**:
- `ac_on_fractions(RH, Temp)` — ac_on_fractions(RH,Temp) compute the air conditioner compressor working time fra

### `acc_er_module.pyc`
**Imports/names**: `autologging, traced, common.config, ACC_REGRESSIONS, acc_er_pre, acc_er_post, emrate_acc_er_pre`

**Defines**:
- `acc_er_pre(mySQL, myScen, cyr)`
- `acc_er_post(mySQL, myScen, cyr)` — Apply adjustments that are not tech group specific (e.g. PM), which only
- `emrate_acc_er_pre(mySQL, myScen)`

### `activity_emission_calc.pyc`
**Imports/names**: `autologging, traced, , evaporative, age45_plus, age45plus_activity, activity_emission_calc, emrate_activity, emrate_activity_agg`

**Defines**:
- `activity_emission_calc(mySQL, myScen, calyr)`
- `emrate_activity(mySQL, myScen)`
- `emrate_activity_agg(mySQL, myScen)`

### `activity_output.pyc`
**Imports/names**: `autologging, logged, traced, , hd_activity_post_processing, ldv_activity_post_processing, common.db, db_info_to_EFMySQL, mysqldump, energy_consumption, calculate_energy_consumption, create_final_activity_tables, insert_ldv_activity_output, insert_hd_activity_output, split_bev_fcev_activity, generate_all_activities, preprocess_activity_output, get_activity_table_columns`

**Defines**:
- `create_final_activity_tables(mySQL, myScen, include_model_year)`
- `insert_ldv_activity_output(mySQL, myScen, include_model_year)`
- `insert_hd_activity_output(mySQL, myScen, include_model_year)`
- `split_bev_fcev_activity(mySQL, vmt_table, population_table, trips_table)`
- `generate_all_activities(mySQL, myScen, sg_use_preprocessed, sg_preprocess, include_model_year)` — Generate all activities. Note that model_year is needed in most cases except
- `preprocess_activity_output(mySQL, myScen, master_mySQL_info, lock, check_master)` — preprocess vmt, trip, pop tables for a given myScen for SG
- `get_activity_table_columns(myScen, include_model_year)`

### `age45_plus.pyc`
**Imports/names**: `autologging, traced, add_age45plus_pop, age45plus_activity`

**Defines**:
- `add_age45plus_pop(mySQL, baseyear)` — This function adds the GAI-distributed population for
- `age45plus_activity(mySQL, calyr, myScen)`

### `area_spd_frac.pyc`
**Imports/names**: `autologging, logged, traced, common.utils, SPEED_BINS, DefAreas, area_speed_frac_calc_ld, area_speed_frac_calc_hd, area_speed_frac_calc`

**Defines**:
- `area_speed_frac_calc_ld(mySQL, myScen)` — get area_speed_frac for LD
- `area_speed_frac_calc_hd(mySQL, myScen)` — get area_speed_frac for HD
- `area_speed_frac_calc(mySQL, myScen, is_ld)` — get area_speed_frac

### `burden_func.pyc`
**Imports/names**: `logging, time, autologging, TRACE, logged, traced, , acc_er_module, activity_emission_calc, calc_average, calc_ber_cf, calc_emissions, calc_rates, calc_ubus, create_tables, evaporative, ghg_reg, hd_regs, insert_results, speciation_og_pm, start_cf, calc_exhaust_bers, ex_techgroup_my, calc_phev, cal_phev_module, burden`

**Defines**:
- `burden(mySQL, myScen)`

### `calc_ammonia.pyc`
**Imports/names**: `autologging, traced, calc_ammonia`

**Defines**:
- `calc_ammonia(mySQL, myScen, ammonia_vmt_table)`

### `calc_average.pyc`
**Imports/names**: `autologging, traced, month_accumulate, month_average`

**Defines**:
- `month_accumulate(mySQL, run_mode)` — Computed the average correction factors of 12 months when annual average emissio
- `month_average(mySQL, run_mode)`

### `calc_ber_cf.pyc`
*A collection of exhaust correction factor subroutines based on EMFAC2011 Fortran code Calc_BER_CF.for*

**Imports/names**: `autologging, traced, ac_compressor_on_fractions, ac_on_fractions, exhcf_temp, exhcf_rh, exhcf_ac, exhcf_fuel, calc_ber_cf`

**Defines**:
- `exhcf_temp(mySQL)` — exhcf_temp() computes temperature correction factors and save in table computed_
- `exhcf_rh(mySQL)` — Compute Abs humidity from temperature and relative humidity
- `exhcf_ac(mySQL, calyr, preprocess)` — exhcf_ac() computes air condition correction factors and save in table computed_
- `exhcf_fuel(mySQL, gai, calyr, month)` — exhcf_fuel() computes fuel correction factors for gas and diesel
- `calc_ber_cf(mySQL, gai, calyr, month)`

### `calc_emissions.pyc`
**Imports/names**: `autologging, traced, common.config, EVAP_DETAILED_OUTPUT, calc_emissions, emrate_calc_emission`

**Defines**:
- `calc_emissions(mySQL, calyr, gai, myScen)` — Function to calculate emissions for Burden mode
- `emrate_calc_emission(mySQL, calyr, gai, myScen)` — Function to calculate emissions for PL

### `calc_emissions_hd.pyc`
*Calculate final hd emissions*

**Imports/names**: `logging, autologging, TRACE, traced, , hd_regs, common.utils, DefAreas, hd_activity_hr_spd, hd_runex_ei, hd_idlex_ei, hd_start_ei, hd_brakewear_ei, hd_tirewear_ei, insert_result, select_temp_rhum`

**Defines**:
- `hd_activity_hr_spd(mySQL, myScen, cyr, gai, veh_list, my_sql)`
- `hd_runex_ei(mySQL, by_speed)`
- `hd_idlex_ei(mySQL, by_speed, cyr, myScen, gai)`
- `hd_start_ei(mySQL, by_speed)` — Input:
- `hd_brakewear_ei(mySQL, by_speed)` — Input:
- `hd_tirewear_ei(mySQL, by_speed)` — Input:
- `insert_result(mySQL, myScen, cyr, gai, output_table)`
- `select_temp_rhum(mySQL, myGai, myMonth)`

### `calc_emissions_hd_emrate.pyc`
*Calculate total hd emissions for calculating emission rates*

**Imports/names**: `logging, autologging, TRACE, traced, , hd_activity_post_processing, hd_regs, create_hd_activity_table, hd_activity_daily, hd_runex_ei, hd_start_ei, hd_idlex_ei, hd_brakewear_ei, hd_tirewear_ei, insert_result`

**Defines**:
- `create_hd_activity_table(mySQL)`
- `hd_activity_daily(mySQL, myScen, cyr, gai, veh_list, my_sql)`
- `hd_runex_ei(mySQL, scen_spd)`
- `hd_start_ei(mySQL)` — Input:
- `hd_idlex_ei(mySQL, scen_spd, run_type, cyr, myScen, gai)`
- `hd_brakewear_ei(mySQL, myScen)` — Input:
- `hd_tirewear_ei(mySQL, myScen)` — Input:
- `insert_result(mySQL, myScen, cyr, gai, output_table)`

### `calc_emissions_ng.pyc`
**Imports/names**: `logging, autologging, TRACE, traced, ng_runex_ei, ng_idlex_ei, ng_start_ei, ng_brakewear_ei, ng_tirewear_ei, ng_insert_result, ng_swcv_ei`

**Defines**:
- `ng_runex_ei(mySQL, scen_spd)`
- `ng_idlex_ei(mySQL, scen_spd, cyr, myScen)`
- `ng_start_ei(mySQL, scen_spd)` — Input:
- `ng_brakewear_ei(mySQL, scen_spd)` — Input:
- `ng_tirewear_ei(mySQL, scen_spd)` — Input:
- `ng_insert_result(mySQL, myScen, cyr, gai, output_table)`
- `ng_swcv_ei(mySQL, myScen, cyr, gai, output_table)` — This module computes the natural gas T7 SWCV exhaust emissions

### `calc_emissions_ng_emrate.pyc`
**Imports/names**: `logging, autologging, TRACE, traced, ng_runex_ei, ng_idlex_ei, ng_brakewear_ei, ng_tirewear_ei, ng_insert_result, ng_swcv_ei`

**Defines**:
- `ng_runex_ei(mySQL, myScen, scen_spd)` — This module computes the natural gas T6, T7 natural gas HD trucks exhaust emissi
- `ng_idlex_ei(mySQL, scen_spd, cyr, myScen)`
- `ng_brakewear_ei(mySQL, myScen, scen_spd)` — Input:
- `ng_tirewear_ei(mySQL, myScen, scen_spd)` — Input:
- `ng_insert_result(mySQL, myScen, cyr, gai, output_table)`
- `ng_swcv_ei(mySQL, myScen, cyr, gai, output_table)` — This module computes the natural gas T7 SWCV exhaust emissions

### `calc_exhaust_bers.pyc`
**Imports/names**: `autologging, logged, traced, common.config, ACC_REGRESSIONS, common.utils, DefVehicleClasses, ex_techgroup_my, calc_exhaust_bers`

**Defines**:
- `ex_techgroup_my(mySQL, ex_tg_frac_table)` — Select what tech groups to run. Tech groups are defined in
- `calc_exhaust_bers(mySQL, cal_year, myScen, gai, veh_class_list)`

### `calc_hd_emission_rates.pyc`
**Imports/names**: `autologging, logged, traced, , hd_regs, common.utils, DefAreas, hd_running_er, hd_start_er, hd_idle_er`

**Defines**:
- `hd_running_er(mySQL, myScen, calyr, gai, veh_list, myr_where_sql, myr_sql)` — Compute HDT running emission rates.
- `hd_start_er(mySQL, myScen, calyr, veh_list, myr_sql, gai)` — hd_start_er() computes start NOx emissions per day per vehicle for MY2010+ HDTs.
- `hd_idle_er(mySQL, myScen, calyr, myr_where_sql)`

### `calc_phev.pyc`
*PHEV module in EMFAC computes plug-in hybrid electric vehicle emissions using*

**Imports/names**: `logging, autologging, TRACE, logged, traced, cal_phev_module, phev_activity, phev_time_off_frac, calc_phev_rates, phev_start_soak_temp_cf, phev_activity_emission_calc, phev_insert_results, phev_activity_emission_calc_er, phev_insert_results_er`

**Defines**:
- `cal_phev_module(mySQL, myScen, calyr, gai)`
- `phev_activity(mySQL, myScen, veh_list, cyr_list, gai_list, myr_sql)`
- `phev_time_off_frac(mySQL)`
- `calc_phev_rates(mySQL, myScen, calyr)`
- `phev_start_soak_temp_cf(mySQL, myScen, calyr)`
- `phev_activity_emission_calc(mySQL, calyr, gai, myScen)`
- `phev_insert_results(mySQL, myScen, calyr, gai, output_table)`
- `phev_activity_emission_calc_er(mySQL, calyr, gai, myScen)`
- `phev_insert_results_er(mySQL, myScen, calyr, gai)`

### `calc_rates.pyc`
*Calculate corrected emission rates for a given GAI*

**Imports/names**: `logging, autologging, TRACE, traced, calc_rates`

**Defines**:
- `calc_rates(gai, mySQL, myScen)` — Parameters used:

### `calc_rates_emrate.pyc`
*Calculate corrected emission rates for a given GAI*

**Imports/names**: `logging, autologging, TRACE, logged, traced, get_temp_rhum, calc_rates_emrate`

**Defines**:
- `get_temp_rhum(mySQL, myScen, use_preprocessed)`
- `calc_rates_emrate(gai, mySQL, myScen)` — Calculate corrected emission rates for a given GAI for emission rate output.

### `calc_ubus.pyc`
*New module introduced in EMFAC2017 that computes urban buses emissions using newest emission rate and activity data.*

**Imports/names**: `autologging, traced, cal_ubus_ei, ubus_activity, ubus_emissions_hd, ubus_emissions_ld, ubus_insert_results`

**Defines**:
- `cal_ubus_ei(mySQL, myScen, cyr, gai)`
- `ubus_activity(mySQL, myScen, cyr, gai)`
- `ubus_emissions_hd(mySQL, myScen, cyr, gai)`
- `ubus_emissions_ld(mySQL, myScen, cyr, gai)`
- `ubus_insert_results(mySQL, myScen, cyr, gai, output_table)`

### `calc_ubus_emrate.pyc`
*New module introduced in EMFAC2017 that computes urban buses emissions using newest emission rate and activity data.*

**Imports/names**: `autologging, traced, cal_ubus_ei, ubus_activity, ubus_emissions_hd, ubus_emissions_ld, ubus_insert_results`

**Defines**:
- `cal_ubus_ei(mySQL, myScen, cyr, gai)`
- `ubus_activity(mySQL, myScen, cyr, gai)`
- `ubus_emissions_hd(mySQL, myScen, cyr, gai)`
- `ubus_emissions_ld(mySQL, myScen, cyr, gai)`
- `ubus_insert_results(mySQL, myScen, cyr, gai, output_table)`

### `create_tables.pyc`
**Imports/names**: `autologging, traced, create_er_table, create_final_tables, create_temp_rhum_table, emrate_create_ber_table, emrate_create_er_table`

**Defines**:
- `create_er_table(mySQL)`
- `create_final_tables(mySQL, myScen)`
- `create_temp_rhum_table(mySQL, gai, month)`
- `emrate_create_ber_table(mySQL)`
- `emrate_create_er_table(mySQL, myScen)`

### `emfac2013_hd_run.pyc`
*EMFAC 2013 HD main program*

**Imports/names**: `logging, autologging, TRACE, logged, traced, , calc_emissions_hd, calc_emissions_ng, calc_hd_emission_rates, burden_hd_run`

**Defines**:
- `burden_hd_run(mySQL, myScen)`

### `emrate_er_aggregation.pyc`
**Imports/names**: `time, autologging, logged, traced, , activity_emission_calc, common.config, EVAP_DETAILED_OUTPUT, emrate_er_aggregation`

**Defines**:
- `emrate_er_aggregation(mySQL, myScen, preprocessed_table, preprocess_act_tab, use_preprocessed)`

### `emrate_hd.pyc`
*EMFAC 2013 HD main program for computing total HD emissions for emission rate outputs*

**Imports/names**: `time, autologging, logged, traced, , calc_emissions_hd_emrate, calc_emissions_ng_emrate, calc_hd_emission_rates, emrate_hd`

**Defines**:
- `emrate_hd(mySQL, myScen)`

### `emrate_ldv.pyc`
**Imports/names**: `time, autologging, logged, traced, , acc_er_module, activity_emission_calc, calc_average, calc_ber_cf, calc_emissions, calc_rates_emrate, calc_ubus_emrate, create_tables, evaporative, ghg_reg, hd_regs, insert_results, speciation_og_pm, start_cf, calc_exhaust_bers, ex_techgroup_my, calc_phev, cal_phev_module, common.utils, find_model_year_range, emrate_ldv`

**Defines**:
- `emrate_ldv(mySQL, myScen)`

### `energy_consumption.pyc`
*Calculates outputs for energy consumption from evmt*

**Imports/names**: `logging, autologging, TRACE, traced, common.utils, DefAreas, calculate_energy_consumption`

**Defines**:
- `calculate_energy_consumption(myScen, mySQL, vmt_table)` — Calculates energy consumption from the eletrical grid (kWhr) for PHEVs and BEVs

### `generate_sg_template.pyc`
**Imports/names**: `threading, autologging, logged, traced, activity_output, generate_all_activities, sg_excel_writer, sg_excel_write, Thread, ThreadedTaskGenerateSGTemplate`

**Defines**:
- **class `ThreadedTaskGenerateSGTemplate`** — ThreadedTaskGenerateSGTemplate
  - `.__init__(self, sg_msg_queue, mySQL, run_scenario, emfac_scenario, worksheet_list, file_path, use_preprocessed)`
  - `.run(self)`

### `ghg_reg.pyc`
**Imports/names**: `logging, autologging, TRACE, traced, phase_i_and_ii`

**Defines**:
- `phase_i_and_ii(mySQL, calyr, myScen)` — account for ghg phase I and II

### `h2_consumption.pyc`
**Imports/names**: `autologging, traced, common.utils, DefAreas, calculate_h2_consumption`

**Defines**:
- `calculate_h2_consumption(myScen, mySQL, vmt_table)`

### `hd_activity_post_processing.pyc`
**Imports/names**: `autologging, logged, traced, , area_spd_frac, common.utils, DefAreas, hd_activity_hr_spd, hd_activity_selected_tables_creation, hd_activity_post_process`

**Defines**:
- `hd_activity_hr_spd(mySQL, myScen, cyr, gai)`
- `hd_activity_selected_tables_creation(mySQL, myScen, cyr, gai)`
- `hd_activity_post_process(mySQL, myScen, gai, cyr)`

### `hd_regs.pyc`
**Imports/names**: `autologging, traced, lownox_gasoline, hd_im, warranty, warranty_lownox, lownox_start, hd_im_start, lownox_idle, hdim_idle`

**Defines**:
- `lownox_gasoline(mySQL, cyr, myScen)` — This function accounts T6TS and T7IS, i.e. heavy-duty gasoline
- `hd_im(mySQL, calyr, gai)`
- `warranty(mySQL, calyr)`
- `warranty_lownox(mySQL, calyr, myScen)`
- `lownox_start(mySQL, calyr, myScen)` — This function adjusts the start emissions by the Low NOx reductions
- `hd_im_start(mySQL, calyr, gai)` — This function adjusts the start emissions for HD I/M
- `lownox_idle(mySQL, cyr, myScen)` — This function adjusts the start emissions by the Low NOx reductions
- `hdim_idle(mySQL, cyr, gai)` — This function adjusts the start emissions by the Low NOx reductions

### `insert_results.pyc`
**Imports/names**: `logging, autologging, TRACE, traced, , evaporative, common.utils, find_model_year_range, insert_results, emrate_insert_results`

**Defines**:
- `insert_results(mySQL, calyr, month, gai, myScen)`
- `emrate_insert_results(mySQL, myScen, calyr, month, gai)`

### `ldv_activity_post_processing.pyc`
**Imports/names**: `autologging, traced, , area_spd_frac, calc_phev, phev_activity, common.utils, DefAreas, activity_post_process, _add_act_lhd_public_other`

**Defines**:
- `activity_post_process(mySQL, myScen, gai, cyr)`
- `_add_act_lhd_public_other(mySQL, myScen, activity, activity_table)`

### `parallel.pyc`
**Imports/names**: `copy, json, multiprocessing, mp, multiprocessing.managers, managers, SyncManager, os, queue, random, sys, time, collections, defaultdict, datetime, timedelta, autologging, logged, traced, common.config, PARALLEL_SPLIT_METHOD, common.db, db_info_to_EFMySQL, common.utils, find_model_year_range, report.reports, PlanningInventoryReportOptions, planning_inventory_report, sb375_report, scenario_classes, RunScenario, MyManager, register, PriorityQueue, GLOBAL_MYSQL_DB_INFO, MYSQL_PARENT_OUTPUT, EmfacParallelContext, EmfacParallel, _parallel_queue_entry, _parallel_entry`

**Defines**:
- **class `MyManager`** — MyManager
- **class `EmfacParallelContext`** — EmfacParallelContext
  - `.__init__(self, gai_list, cal_year_list)`
  - `.__repr__(self)`
- **class `EmfacParallel`** — EmfacParallel
  - `.__init__(self, emfacScen, time_stamp, mySQL, runspec_name, output_dir, save_final_tables, use_preprocessed, preprocessed_table, mySQLs_db_info, completed_contexts_file)`
  - `.split_run_scenario(self)`
  - `.run_parallel(self, contexts)`
  - `._split_run_scenario_1year_1area(self)`
  - `._split_run_scenario_1year_all_areas(self)`
  - `._split_run_scenario_all_years_1area(self)`
- `_parallel_queue_entry(todo_queue, done_queue, my_queue, msg_queue, output_lock)`
- `_parallel_entry(context, done_queue, my_queue, msg_queue, output_lock)`

### `readXL.pyc`
**Imports/names**: `string, sys, autologging, traced, openpyxl.reader.excel, load_workbook, openpyxl.styles, Alignment, Border, Color, Font, NamedStyle, PatternFill, Side, borders, colors, fills, openpyxl.utils, get_column_letter, openpyxl.workbook, Workbook, openpyxl.worksheet.worksheet, ColumnDimension, xlrd3, XL_CELL_TEXT, open_workbook, object, Ostrich, readExcel, get_sheetnames, str_to_type, set_borders2, clean_sheetname, write_workbook, append_workbook`

**Defines**:
- **class `Ostrich`** — Ostrich
  - `.write(self, text)`
- `readExcel(filename, sheetname)` — Reads the sheetname in an excel workbook with the name filename.   Returns a tup
- `get_sheetnames(excel_file)` — return a list of sheetnames
- `str_to_type(a_cell)`
- `set_borders2(ws, records)`
- `clean_sheetname(sheetname)`
- `write_workbook(filename, sheetname, headers, records, col_widths, append)` — Writes an new excel workbook, including headers.
- `append_workbook(filename, sheetname, headers, records, col_widths)`

### `runspec.pyc`
**Imports/names**: `autologging, logged, traced, common.config, EMFAC_NAME, EMFAC_VERSION, common.utils, ACTIVITY_LIST, POLLUTANT_LIST_DEFAULT, POLLUTANT_LIST_PL, POLLUTANT_LIST_SG, DefAreas, DefVehicleClasses, find_model_year_range, scenario_classes, EmfacScenario, generate_file_name, validate_runspec, validate_ers_file`

**Defines**:
- `generate_file_name(current_scenario, extension_name, sg_unique)`
- `validate_runspec(scenario_dict, mySQL)`
- `validate_ers_file(ers_file, mySQL)` — Validate ers_file

### `scenario_classes.pyc`
**Imports/names**: `emfac.common.db, EFMySQL, copy, deepcopy, tomlkit, autologging, traced, common.utils, ACTIVITY_LIST, CAL_YEARS_SUPPORTED, POLLUTANT_LIST_DEFAULT, POLLUTANT_LIST_PL, POLLUTANT_LIST_SG, SPEED_BINS, DefAreas, DefVehicleClasses, find_model_year_range, EmfacScenario, RunScenario`

**Defines**:
- **class `EmfacScenario`** — EmfacScenario
  - `.__init__(self, ers_file, mySQL)`
  - `.__repr__(self)`
  - `.reset(self)`
  - `.set_sg(self, mySQL)`
  - `.set_pl(self)`
  - `.import_emfac_run_spec(self, emfac_run_spec_file, mySQL)` — Import EMFAC Run Spec TOML file
  - `.export_emfac_run_spec(self, emfac_run_spec_file, mySQL)` — Export EMFAC Run Spec TOML file
- **class `RunScenario`** — RunScenario
  - `.__init__(self, mySQL, emfac_scenario)`
  - `.set_rules(self, activity_scenario)`
  - `.set_ld_activity_table(self, mySQL)` — define ld activity table
  - `.set_lhd_activity_table(self, mySQL)`
  - `.set_phase_table(self)`
  - `.set_ld_tech_group_tables(self)`
  - `.check_hd_scenario(self)`
  - `.get_hd_scenario(self)`
  - `.set_hd_activity_table(self, mySQL)`
  - `.set_preprocess_co2_accf_adjustment(self, tf)`
  - `.set_correct_temp_rhum(self, tf)`
  - `._convert_area(self, mySQL)`
  - `._convert_month(self)` — convert season_month_value to month id
  - `._convert_vehclass(self, mySQL)`
  - `._convert_pollutant(self, mySQL)`
  - `._generate_agg_list(self)`
  - `.set_as_natural_gas_heavy_duty_run(self)`
  - `.set_as_act_run(self)`
  - `.set_as_ghg_run(self, mySQL)`

### `sg_excel_reader.pyc`
**Imports/names**: `os, math, ceil, autologging, logged, traced, common.utils, SPEED_BINS, DefAreas, DefVehicleClasses, is_number, readXL, get_sheetnames, readExcel, sg_qa_worksheets, sg_excel_read_settings, sg_excel_check_sb375, scenario_from_user_data, scenario_from_settings, worksheet_is_empty, list_empty, sg_excel_read, sg_user_provided`

**Defines**:
- `sg_qa_worksheets(xlname)`
- `sg_excel_read_settings(mySQL, xlname)`
- `sg_excel_check_sb375(xlname)` — Check whether a template is a SB375 one or not. This is used by emfac-api
- `scenario_from_user_data(mySQL, scenario)`
- `scenario_from_settings(mySQL, scenario)`
- `worksheet_is_empty(xlrecords)`
- `list_empty(worksheet, list_in)`
- `sg_excel_read(mySQL, xlname)`
- `sg_user_provided(mySQL)`

### `sg_excel_writer.pyc`
**Imports/names**: `xlsxwriter, autologging, logged, traced, common, config, common.utils, SEASONS, SPEED_BINS, DefAreas, DefVehicleClasses, SHEETS_PROVIDED, sg_excel_write_size_estimate, sg_user_areas, sg_hourly_default_speed_fractions, sg_excel_write`

**Defines**:
- `sg_excel_write_size_estimate(worksheet_list, area_list, cal_year_list, mySQL)`
- `sg_user_areas(mySQL, myScenario)`
- `sg_hourly_default_speed_fractions(mySQL, vmt_source)`
- `sg_excel_write(mySQL, xlname, worksheet_list, scenario)`

### `sg_functions.pyc`
**Imports/names**: `logging, autologging, TRACE, traced, common.utils, DefAreas, DefVehicleClasses, sg_default_activity_by_speed, sg_adjustment_calculate, sg_copy_emissions, sg_adjust_emissions, sg_daily_total_to_veh_tech, sg_create_hourly_vmt_speed, sg_drop_unneeded_tables, sg_finalize_import, sg_data_exists, sg_get_gai_years, sg_process_emissions, sg_save_emissions`

**Defines**:
- `sg_default_activity_by_speed(mySQL, activity_table)`
- `sg_adjustment_calculate(mySQL)` — Calculate SG scalars using vmt
- `sg_copy_emissions(mySQL, emissions_table)`
- `sg_adjust_emissions(mySQL, time_stamp)`
- `sg_daily_total_to_veh_tech(mySQL, area_agg_level, vmt_source)`
- `sg_create_hourly_vmt_speed(mySQL, area_agg_level, vmt_table)`
- `sg_drop_unneeded_tables(mySQL, vmt_source)`
- `sg_finalize_import(mySQL, area_agg_level, vmt_source)`
- `sg_data_exists(mySQL, gai, cal_year)`
- `sg_get_gai_years(mySQL, gai)`
- `sg_process_emissions(mySQL, myScenario, vmt_source, emissions_source, time_stamp)`
- `sg_save_emissions(mySQL, emissions_source, cat_id)`

### `speciation_og_pm.pyc`
**Imports/names**: `autologging, traced, speciation`

**Defines**:
- `speciation(mySQL, pollutant_id_list, calyr, myScen, pl)`

### `start_cf.pyc`
**Imports/names**: `autologging, traced, common.config, ACC_REGRESSIONS, start_base_cf, time_off_frac, start_soak_cf, start_soak_cf_emrate, start_tcf_b1, start_weighted_tcf, start_cf_independent`

**Defines**:
- `start_base_cf(mySQL)` — start base correction factors (StartBCF) convert the UC bag one gram-per-mile em
- `time_off_frac(mySQL)` — Normalize the time off fractions so fractions add up t0 1 for each vehicle
- `start_soak_cf(mySQL)` — This function create start soak correction factor, which adjust for
- `start_soak_cf_emrate(mySQL)` — This function create start soak correction factor, which adjust for
- `start_tcf_b1(mySQL, ex_tg_frac_fuel)` — Start temperature correction factor is a weighted average between the TCF for co
- `start_weighted_tcf(mySQL)` — This function weights the TCF by mode using the weights computed by start_tcf_b1
- `start_cf_independent(mySQL, run_mode, ex_tg_frac_fuel)` — JH: Prepare start correction factors that are independent of region and

## `common`

### `common/__init__.pyc`

### `common/config.pyc`
*Configurations for EMFAC*

**Imports/names**: `os, EMFAC_NAME, EMFAC_VERSION, EVAP_DETAILED_OUTPUT, ACC_REGRESSIONS, PARALLEL_MODE, PARALLEL_SPLIT_METHOD, path, join, dirname, abspath, ROOT_DIR`


### `common/db.pyc`
*EMFAC wrapper for MySQLdb*

**Imports/names**: `csv, logging, os, random, re, string, sys, time, urllib.parse, urllib, warnings, filterwarnings, name, sh, MySQLdb, MySQLdb.cursors, pandas, pd, tomlkit, autologging, TRACE, logged, traced, sqlalchemy, create_engine, parse_mysql_config_toml, db_info_to_EFMySQL, EFMySQL, _single_line_sql, mysqldump, str, run_db_func, import_db_func`

**Defines**:
- `sh()`
- `parse_mysql_config_toml(mysql_config_toml)` — Parse EMFAC MySQL config TOML file
- `db_info_to_EFMySQL(db_info)` — return an EFMySQL instance with MySQL connection info (db_info)
- **class `EFMySQL`** — EFMySQL
  - `.__init__(self, host, port, username, password, schema, ncore, default, run, output, sg, db_prefix, db_preprocessed, unix_socket, compress)` — initialize
  - `.__repr__(self)`
  - `.login(self)` — Login: Login to MySQL; sets cursor and conn attribute if successful
  - `.sqlalchemy_create_engine(self)`
  - `.get_cursor(self, cursor)`
  - `.close(self)` — Close the MySQL connection
  - `.has_table(self, tablename, schema)` — Returns True if table in schema, False otherwise
  - `.drop_table(self, tablename)` — Drops table from schema if table exists
  - `.drop_schema(self, schemaname)` — Drops table from schema if table exists
  - `.has_index(self, tablename, keyname)` — Returns True of keyname exists for tablename
  - `.add_primary_key(self, tablename, fields)` — Add PRIMARY KEY to `tablename` table with `fields`
  - `.add_index(self, tablename, keyname_or_fields, fields)` — Adds an index to tablename with a list of fields or with the keyname
  - `.drop_index(self, tablename, keyname_or_fields)` — Drops index keyname from tablename
  - `.has_column(self, tablename, columnname)` — Returns true if a given tablename contains a given columnname.
  - `.get_columns(self, tablename)` — Returns a list of column names for tablename
  - `.count_records(self, tablename)` — Returns the number of records in a table; returns None if table does not exist
  - `.has_schema(self, schema)` — Returns true if a schema exists; returns False if it does not exist
  - `.get_schemas(self, like_schema)` — Returns schemas that match `like_schema`
  - `.create_schema(self, schema)` — Create a schema or database
  - `.run_sql(self, sql, retry)` — Returns True if SQL is executed, False otherwise. If not executed, a message
  - `.fetch_one(self, sql)`
  - `.fetch_all(self, sql)`
  - `.dump_as_csv(self, tablename, outputfile, append, headers)`
  - `.create_child_EFMySQL(self, db_name_suffix, parent_run, parent_output, parent_sg)`
  - `.create_unique_subrun_schemas(self, parent_run, parent_output, parent_sg)`
  - `.create_working_schemas(self)`
  - `.drop_working_schemas(self)`
  - `.reset_run_schema(self)`
  - `.reset_working_schemas(self)`
  - `.copy_table(self, table_org, table_copy, where)` — Create a copy `table_copy` from `table_org`
  - `.copy_schema(self, from_schema, to_schema)`
  - `.escape_string(self, value)` — Escape value to prevent sql injections especially with emfac web
  - `.get_dataframe(self, sql)` — Return the result of sql in Pandas DataFrame
  - `.drop_child_schemas(self)` — Drop all child schemas: {db_prefix}_output_*, {db_prefix}_run_*, {db_prefix}_sg_
  - `.run_sql_file(self, sql_file, mapping_dict, debug)` — Run sql file. It skips comments starting '--' and '#' and expects
- `_single_line_sql(sql)`
- `mysqldump(source_mySQL, target_mySQL, source_db, table, target_db, source_args, target_args)` — mysqldump: dump a table from source_db in source server (source_mySQL) to
- `run_db_func(func_name, mySQL)` — Executes a specified function on an EFMySQL instance.
- `import_db_func(mySQL, version_csv, preprocessed, update)`

### `common/utils.pyc`
*a collection of commonly used constants, classes, and methods*

**Imports/names**: `csv, os, time, uuid, collections, defaultdict, typing, Callable, List, Any, autologging, logged, traced, joblib, Parallel, parallel_config, delayed, common.db, EFMySQL, ACTIVITY_LIST, list, range, CAL_YEARS_SUPPORTED, POLLUTANT_LIST_DEFAULT, POLLUTANT_LIST_PL, POLLUTANT_LIST_SG, SEASONS, SPEED_BINS, DefVehicleClasses, DefAreas, timestamp, timestamp_unique_file_name, timestamp_unique_folder_name, nesteddict, is_number, bool, int, create_db_version_table, get_db_version_from_db, get_db_version_from_csv` ...

**Defines**:
- **class `DefVehicleClasses`** — DefVehicleClasses
  - `.__init__(self, mySQL)`
  - `.get_tdm_dicts(self, df)` — Generate dictionaries of ld veh_class_id and hd veh_category_id with
  - `.get_vccs_for_ld_veh_class_ids(self, ld_veh_class_ids)` — Return a set of vccs for a list of ld vehicle class ids
- **class `DefAreas`** — DefAreas
  - `.__init__(self, mySQL)`
  - `.get_gais(self, area_type, area_names)` — Return a list of gais for area_type and area_names
  - `.get_area_type(self, area_name)` — Return area type for area_name
- `timestamp()`
- `timestamp_unique_file_name(name_template, time_stamp)`
- `timestamp_unique_folder_name(name_template, time_stamp)`
- **class `nesteddict`** — nesteddict
  - `.__init__(self)`
  - `.walk(self)`
- `is_number(s)`
- `create_db_version_table(mySQL, preprocessed, version)`
- `get_db_version_from_db(mySQL, preprocessed)` — Return version from db_version table. Return -1 if db_version table does
- `get_db_version_from_csv(preprocessed, submodule)` — Return the version of the top most entry in DB_UPDATES.csv table. Lines
- `get_updated_tables_from_csv(version_db, preprocessed)` — Return the version of the top most entry in DB_UPDATES.csv table. Lines
- `find_model_year_range(cal_year_list)`
- `parallel_runs(func, args)` — Execute a given function in parallel threads for the provided arguments.

## `evaporative`

### `evaporative/__init__.pyc`
**Imports/names**: `logging, autologging, TRACE, common.config, EVAP_DETAILED_OUTPUT, , liquid_leaks, permeation, tank_vapor_venting, generate_evap_activity_agg_pl, add_emission_rates, generate_activity, generate_emission_rates`

**Defines**:
- `generate_evap_activity_agg_pl(mySQL, my_term_a, cat_term_b, cat_term_d, cat_term_e)` — Generate aggregated leak activity for pl
- `add_emission_rates(mySQL, month, speed_sql)` — Export evap_ber table to emission_rate_temp table
- `generate_activity(mySQL, speed_bin_null, pl)` — Generate evaporative emissions activity
- `generate_emission_rates(mySQL, calyr, month, gai, veh_class_list, model_year_list, evap_diurnal_temperature_profile, ev_tg_frac_fuel)` — Calculate evaporative emission rates and add them to evap_ber table

### `evaporative/liquid_leaks.pyc`
*Functions needed to estimate evaporative emissions from liquid leaks*

**Imports/names**: `itertools, autologging, traced, generate_activity, generate_emission_rates`

**Defines**:
- `generate_activity(mySQL, speed_bin_null, pl)` — Generate liquid leak activity (hotsoak hours, coalsoak hours, operating
- `generate_emission_rates(mySQL, cal_year, month, gai, veh_class_list, model_year_list, ev_tg_frac_fuel)` — Calculate evaporative emission rates for liquid leaks and add them to

### `evaporative/permeation.pyc`
*Functions needed to estimate evaporative emissions from permeation*

**Imports/names**: `itertools, autologging, traced, common.utils, DefAreas, generate_activity, generate_emission_rates`

**Defines**:
- `generate_activity(mySQL, speed_bin_null, pl)` — Generate permeation activity (hotsoak hours, coalsoak hours, operating
- `generate_emission_rates(mySQL, cal_year, month, gai, veh_class_list, model_year_list, evap_diurnal_temperature_profile, preprocess)` — Calculate evaporative emission rates for permeation and add them to

### `evaporative/tank_vapor_venting.pyc`
*Functions needed to estimate evaporative emissions from tank vapor venting*

**Imports/names**: `pathlib, autologging, traced, common.utils, DefAreas, find_model_year_range, generate_activity, generate_emission_rates`

**Defines**:
- `generate_activity(mySQL, speed_bin_null, pl)` — Generate tank_vapor_venting activity (hotsoak hours, coalsoak hours,
- `generate_emission_rates(mySQL, cal_year, month, gai, veh_class_list, model_year_list, evap_diurnal_temperature_profile, preprocess, debug)` — Generate emission rates for tank vapor venting process using the MOVES

## `ghg`

### `ghg/__init__.pyc`
**Imports/names**: `autologging, traced, ghg_diesel_fleet, calc_diesel_ghg, ghg_gasoline_fleet, calc_gasoline_ghg, ghg_output_daily, fuel_to_co2`

**Defines**:
- `ghg_output_daily(mySQL, emfac_rscen, timestamp, emission_table, vmt_table)`
- `fuel_to_co2(mySQL, emission_table_fuel)` — convert co2 from fuel in emission table

### `ghg/ghg_diesel_fleet.pyc`
**Imports/names**: `autologging, traced, calc_diesel_ghg`

**Defines**:
- `calc_diesel_ghg(mySQL, newRunScen, emission_table, vmt_table)` — generate diesel fleet ghg output using emission and vmt output table

### `ghg/ghg_gasoline_fleet.pyc`
**Imports/names**: `autologging, traced, calc_gasoline_ghg`

**Defines**:
- `calc_gasoline_ghg(mySQL, newRunScen, emission_table, vmt_table)` — generate gasoline fleet ghg output using emission and vmt output table

## `report`

### `report/__init__.pyc`

### `report/generate_report.pyc`
**Imports/names**: `csv, errno, os, MySQLdb.cursors, MySQLdb, autologging, logged, traced, common.utils, DefVehicleClasses, generate_csv_emissions, construct_query, generate_csv_emission_rates`

**Defines**:
- `generate_csv_emissions(myScen, split_output, mySQL, output_dir, runspec_name, timestamp, emissions_table, vmt_table, population_table, trips_table, ghg_table)`
- `construct_query(mySQL, field_name, target_table, myScen, veh_class_field, fuel_type_field, cal_year, gai, vcc_list)`
- `generate_csv_emission_rates(myScen, split_output, mySQL, output_dir, runspec_name, timestamp, emission_rates_table)`

### `report/reports.pyc`
**Imports/names**: `datetime, os, time, operator, itemgetter, autologging, logged, traced, common.config, EMFAC_NAME, EMFAC_VERSION, common.utils, DefAreas, DefVehicleClasses, is_number, nesteddict, timestamp, timestamp_unique_file_name, readXL, append_workbook, write_workbook, sg_functions, sg_data_exists, sg_get_gai_years, EmissionField, EmissionFields, excel_glossary, excel_readme, init_emission_tables, init_sg_summarize_activity, sg_summarize_activity, PlanningInventoryReportOptions, SummaryList, planning_detail_totals, sb375_filter_records, emissions_add, planning_inventory_report, sb375_report, ctf_report`

**Defines**:
- **class `EmissionField`** — EmissionField
  - `.__init__(self, record)`
- **class `EmissionFields`** — EmissionFields
  - `.__init__(self, mySQL)`
- `excel_glossary(xlname, sb375)`
- `excel_readme(xlname, report_name, glossary)`
- `init_emission_tables(mySQL, cat_id)`
- `init_sg_summarize_activity(mySQL, cat_id)`
- `sg_summarize_activity(mySQL, vmt_table, pop_table, trip_table, cat_id)`
- **class `PlanningInventoryReportOptions`** — PlanningInventoryReportOptions
  - `.__init__(self, workbookonarea, sheetonsubarea, areasummary, xlname)`
- **class `SummaryList`** — SummaryList
  - `.__init__(self, a_list)`
  - `.add(self, list2add)`
- `planning_detail_totals(worksheet_in)`
- `sb375_filter_records(records_in)`
- `emissions_add(emissions)`
- `planning_inventory_report(mySQL, myScenario, ems_table, report_options, sb375, xlname)`
- `sb375_report(mySQL, myScenario, ems_table, report_options, xlname)`
- `ctf_report(mySQL, emission_table, myScenario, sg_mode, dump_file)`

## `ui`

### `ui/Pmw.pyc`
**Imports/names**: `os, re, string, sys, time, tkinter, traceback, types, collections, Callable, ImportError, collections.abc, , PmwBlt, PmwColor, Color, Blt, _VERSION, setversion, setalphaversions, version, installedversions, END, SELECT, DEFAULT, INITOPT, _DEFAULT_OPTION_VALUE, _useTkOptionDb, _OPT_DEFAULT, _OPT_VALUE, _OPT_FUNCTION, _busyStack, _grabStack, __methodDict, __methods, __stringBody, __counter, __unique, __funcBody, forwardmethods` ...

**Defines**:
- `setversion(version)`
- `setalphaversions()`
- `version(alpha)`
- `installedversions(alpha)`
- `__methodDict(cls, dict)`
- `__methods(cls)`
- `__unique()`
- `forwardmethods(fromClass, toClass, toPart, exclude)`
- `setgeometryanddeiconify(window, geom)`
- **class `MegaArchetype`** — MegaArchetype
  - `.__init__(self, parent, hullClass)`
  - `.destroy(self)`
  - `.defineoptions(self, keywords, optionDefs, dynamicGroups)`
  - `.addoptions(self, optionDefs)`
  - `.createcomponent(self, componentName, componentAliases, componentGroup, widgetClass)`
  - `.destroycomponent(self, name)`
  - `.createlabel(self, parent, childCols, childRows)`
  - `.initialiseoptions(self, dummy)`
  - `.configure(self, option)`
  - `.__setitem__(self, key, value)`
  - `.component(self, name)`
  - `.interior(self)`
  - `.hulldestroyed(self)`
  - `.__str__(self)`
  - `.cget(self, option)`
  - `.isinitoption(self, option)`
  - `.options(self)`
  - `.components(self)`
  - `.componentaliases(self)`
  - `.componentgroup(self, name)`
- `pushgrab(grabWindow, globalMode, deactivateFunction)`
- `popgrab(window)`
- `grabstacktopwindow()`
- `releasegrabs()`
- `_grabtop()`
- **class `MegaToplevel`** — MegaToplevel
  - `.__init__(self, parent)`
  - `._settitle(self)`
  - `.userdeletefunc(self, func)`
  - `.usermodaldeletefunc(self, func)`
  - `._userdeletewindow(self)`
  - `.destroy(self)`
  - `.show(self, master)`
  - `._centreonscreen(self)`
  - `._sameposition(self)`
  - `.activate(self, globalMode, geometry)`
  - `.deactivate(self, result)`
  - `.active(self)`
- **class `MegaWidget`** — MegaWidget
  - `.__init__(self, parent)`
- `tracetk(root, on, withStackTrace, file)`
- `showbusycursor()`
- `hidebusycursor(forceFocusRestore)`
- `clearbusycursor()`
- `setbusycursorattributes(window)`
- `_addRootToToplevelBusyInfo()`
- `busycallback(command, updateFunction)`
- `reporterrorstofile(file)`
- `displayerror(text)`
- `initialise(root, size, fontScheme, useTkOptionDb, noBltBusy, disableKeyboardWhileBusy)`
- `alignlabels(widgets, sticky)`
- **class `_TraceTk`** — _TraceTk
  - `.__init__(self, tclInterp)`
  - `.getTclInterp(self)`
  - `.call(self)`
  - `.__getattr__(self, key)`
- `_setTkInterps(window, tk)`
- `_addToplevelBusyInfo(window)`
- `__TkinterToplevelTitle(self)`
- `_havebltbusy(window)`
- **class `_BusyWrapper`** — _BusyWrapper
  - `.__init__(self, command, updateFunction)`
  - `.callback(self)`
- `drawarrow(canvas, color, direction, tag, baseOffset, edgeOffset)`
- `__TkinterToplevelDestroy(tkWidget)`
- `__TkinterWidgetDestroy(tkWidget)`
- **class `__TkinterCallWrapper`** — __TkinterCallWrapper
  - `.__init__(self, func, subst, widget)`
  - `.__call__(self)`
- `_reporterror(func, args)`
- **class `_ErrorWindow`** — _ErrorWindow
  - `.__init__(self)`
  - `.showerror(self, text)`
  - `._hide(self)`
  - `._next(self)`
  - `._display(self, text)`
  - `._updateButtons(self)`
- **class `Dialog`** — Dialog
  - `.__init__(self, parent)`
  - `.interior(self)`
  - `.invoke(self, index)`
  - `._invokeDefault(self, event)`
  - `._doCommand(self, name)`
  - `._buttons(self)`
  - `._defaultButton(self)`
- `timestringtoseconds(text, separator)`
- `setyearpivot(pivot, century)`
- `datestringtojdn(text, fmt, separator)`
- `_cdiv(a, b)`
- `ymdtojdn(year, month, day, julian, papal)`
- `jdntoymd(jdn, julian, papal)`
- `stringtoreal(text, separator)`
- **class `Balloon`** — Balloon
  - `.__init__(self, parent)`
  - `.destroy(self)`
  - `.bind(self, widget, balloonHelp, statusHelp)`
  - `.unbind(self, widget)`
  - `.tagbind(self, widget, tagOrItem, balloonHelp, statusHelp)`
  - `.tagunbind(self, widget, tagOrItem)`
  - `.showstatus(self, statusHelp)`
  - `.clearstatus(self)`
  - `._state(self)`
  - `._relmouse(self)`
  - `._enter(self, event, widget, statusHelp, balloonHelp, isItem)`
  - `._leave(self, event)`
  - `._destroy(self, event)`
  - `._buttonpress(self, event)`
  - `._showBalloon(self, widget, balloonHelp, isItem)`
- **class `ButtonBox`** — ButtonBox
  - `.__init__(self, parent)`
  - `.destroy(self)`
  - `.numbuttons(self)`
  - `.index(self, index, forInsert)`
  - `.insert(self, componentName, beforeComponent)`
  - `.add(self, componentName)`
  - `.delete(self, index)`
  - `.setdefault(self, index)`
  - `.invoke(self, index, noFlash)`
  - `.button(self, buttonIndex)`
  - `.alignbuttons(self, when)`
- **class `EntryField`** — EntryField
  - `.__init__(self, parent)`
  - `.destroy(self)`
  - `._getValidatorFunc(self, validator, index)`
  - `._validate(self)`
  - `._checkValidateFunction(self, function, option, validator)`
  - `._executeCommand(self, event)`
  - `._preProcess(self)`
  - `._postProcess(self)`
  - `.checkentry(self)`
  - `._getValidity(self)`
  - `._checkValidity(self)`
  - `.invoke(self)`
  - `.valid(self)`
  - `.clear(self)`
  - `.__setEntry(self, text)`
  - `.setentry(self, text)`
  - `.getvalue(self)`
  - `.setvalue(self, text)`
- `numericvalidator(text)`
- `integervalidator(text)`
- `alphabeticvalidator(text)`
- `alphanumericvalidator(text)`
- `hexadecimalvalidator(text)`
- `realvalidator(text, separator)`
- `timevalidator(text, separator)`
- `datevalidator(text, fmt, separator)`
- `_registerEntryField(entry, entryField)`
- `_deregisterEntryField(entry)`
- `_preProcess(event)`
- `_postProcess(event)`
- `aligngrouptags(groups)`
- **class `Group`** — Group
  - `.__init__(self, parent)`
  - `.toggle(self)`
  - `.expand(self)`
  - `.collapse(self)`
  - `.interior(self)`
- **class `LabeledWidget`** — LabeledWidget
  - `.__init__(self, parent)`
  - `.interior(self)`
- **class `MainMenuBar`** — MainMenuBar
  - `.__init__(self, parent)`
  - `.deletemenuitems(self, menuName, start, end)`
  - `.deletemenu(self, menuName)` — Delete should be called for cascaded menus before main menus.
  - `.disableall(self)`
  - `.enableall(self)`
  - `.addmenu(self, menuName, balloonHelp, statusHelp, traverseSpec)`
  - `.addcascademenu(self, parentMenuName, menuName, statusHelp, traverseSpec)`
  - `._addmenu(self, parentMenuName, menuName, balloonHelp, statusHelp, traverseSpec, kw)`
  - `.addmenuitem(self, menuName, itemType, statusHelp, traverseSpec)`
  - `._addHotkeyToOptions(self, menuName, kw, traverseSpec)`
  - `._menuHelp(self, event, menuName)`
  - `._resetHelpmessage(self, event)`
- **class `MenuBar`** — MenuBar
  - `.__init__(self, parent)`
  - `.deletemenuitems(self, menuName, start, end)`
  - `.deletemenu(self, menuName)` — Delete should be called for cascaded menus before main menus.
  - `.disableall(self)`
  - `.enableall(self)`
  - `.addmenu(self, menuName, balloonHelp, statusHelp, side, traverseSpec)`
  - `.addcascademenu(self, parentMenuName, menuName, statusHelp, traverseSpec)`
  - `._addmenu(self, parentMenuName, menuName, balloonHelp, statusHelp, traverseSpec, side, textKey, kw)`
  - `.addmenuitem(self, menuName, itemType, statusHelp, traverseSpec)`
  - `._addHotkeyToOptions(self, menuName, kw, textKey, traverseSpec)`
  - `._menuHelp(self, menuName)`
  - `._resetHelpmessage(self, event)`
- **class `MessageBar`** — MessageBar
  - `.__init__(self, parent)`
  - `.destroy(self)`
  - `.message(self, type, text)`
  - `.helpmessage(self, text)`
  - `.resetmessages(self, type)`
  - `._clearActivemessage(self, priority)`
  - `._redisplayInfoMessage(self)`
- **class `MessageDialog`** — MessageDialog
  - `.__init__(self, parent)`
- **class `NoteBook`** — NoteBook
  - `.__init__(self, parent)`
  - `.insert(self, pageName, before)`
  - `.add(self, pageName)`
  - `.delete(self)`
  - `.page(self, pageIndex)`
  - `.pagenames(self)`
  - `.getcurselection(self)`
  - `.tab(self, pageIndex)`
  - `.index(self, index, forInsert)`
  - `.selectpage(self, page)`
  - `.previouspage(self, pageIndex)`
  - `.nextpage(self, pageIndex)`
  - `.setnaturalsize(self, pageNames)`
  - `.recolorborders(self)`
  - `._handleMap(self, event)`
  - `._handleConfigure(self, event)`
  - `._raiseNewTop(self, pageName)`
  - `._layout(self)`
- **class `OptionMenu`** — OptionMenu
  - `.__init__(self, parent)`
  - `.setitems(self, items, index)`
  - `.getcurselection(self)`
  - `.getvalue(self)`
  - `.setvalue(self, text)`
  - `.index(self, index)`
  - `.invoke(self, index)`
  - `._invoke(self, text)`
- **class `PanedWidget`** — PanedWidget
  - `.__init__(self, parent)`
  - `.insert(self, name, before)`
  - `.add(self, name)`
  - `.delete(self, name)`
  - `.setnaturalsize(self)`
  - `.move(self, name, newPos, newPosOffset)`
  - `._nameToIndex(self, nameOrIndex)`
  - `._initPaneOptions(self, name)`
  - `._parsePaneOptions(self, name, args)`
  - `._absSize(self, relvalue)`
  - `._sepName(self, n)`
  - `._buttonName(self, n)`
  - `._addSeparator(self)`
  - `._btnUp(self, event, item)`
  - `._btnDown(self, event, item)`
  - `._handleConfigure(self, event)`
  - `._getNaturalSizes(self)`
  - `._setrel(self, name)`
  - `._iterate(self, names, proc, n)`
  - `._grow(self, name, n)`
  - `._shrink(self, name, n)`
  - `._updateSizes(self)`
  - `._plotHandles(self)`
  - `.pane(self, name)`
  - `.panes(self)`
  - `.configurepane(self, name)`
  - `.updatelayout(self)`
  - `._getMotionLimit(self, item)`
  - `._btnMove(self, event, item)`
  - `.destroy(self)`
  - `._btnMoveCompressed(self, item)`
  - `._calculateChange(self, item, p)`
  - `._moveBefore(self, item, p)`
  - `._moveAfter(self, item, p)`
- **class `PromptDialog`** — PromptDialog
  - `.__init__(self, parent)`
  - `.insertentry(self, index, text)`
  - `.deleteentry(self, first, last)`
  - `.indexentry(self, index)`
- **class `RadioSelect`** — RadioSelect
  - `.__init__(self, parent)`
  - `.getcurselection(self)`
  - `.getvalue(self)`
  - `.setvalue(self, textOrList)`
  - `.numbuttons(self)`
  - `.index(self, index)`
  - `.button(self, buttonIndex)`
  - `.add(self, componentName)`
  - `.deleteall(self)`
  - `.__setSingleValue(self, value)`
  - `.invoke(self, index)`
- **class `ScrolledCanvas`** — ScrolledCanvas
  - `.__init__(self, parent)`
  - `.destroy(self)`
  - `.interior(self)`
  - `.resizescrollregion(self)`
  - `._hscrollMode(self)`
  - `._vscrollMode(self)`
  - `._configureScrollCommands(self)`
  - `._scrollXNow(self, first, last)`
  - `._scrollYNow(self, first, last)`
  - `._scrollBothLater(self, first, last)`
  - `._scrollBothNow(self)`
  - `._toggleHorizScrollbar(self)`
  - `._toggleVertScrollbar(self)`
  - `._setRegion(self)`
  - `.bbox(self)`
- **class `ScrolledField`** — ScrolledField
  - `.__init__(self, parent)`
  - `._text(self)`
- **class `ScrolledFrame`** — ScrolledFrame
  - `.__init__(self, parent)`
  - `.destroy(self)`
  - `.interior(self)`
  - `.reposition(self)`
  - `.xview(self, mode, value, units)`
  - `.yview(self, mode, value, units)`
  - `._hscrollMode(self)`
  - `._vscrollMode(self)`
  - `._horizflex(self)`
  - `._vertflex(self)`
  - `._reposition(self, event)`
  - `._getxview(self)`
  - `._getyview(self)`
  - `._scrollBothNow(self)`
  - `._toggleHorizScrollbar(self)`
  - `._toggleVertScrollbar(self)`
- **class `ScrolledListBox`** — ScrolledListBox
  - `.__init__(self, parent)`
  - `.destroy(self)`
  - `.clear(self)`
  - `.getcurselection(self)`
  - `.getvalue(self)`
  - `.setvalue(self, textOrList)`
  - `.setlist(self, items)`
  - `.get(self, first, last)`
  - `._hscrollMode(self)`
  - `._vscrollMode(self)`
  - `._configureScrollCommands(self)`
  - `._scrollXNow(self, first, last)`
  - `._scrollYNow(self, first, last)`
  - `._scrollBothLater(self, first, last)`
  - `._scrollBothNow(self)`
  - `._toggleHorizScrollbar(self)`
  - `._toggleVertScrollbar(self)`
  - `._handleEvent(self, event, eventType)`
  - `.size(self)`
  - `.bbox(self, index)`
- `_registerScrolledList(listbox, scrolledList)`
- `_deregisterScrolledList(listbox)`
- `_handleEvent(event, eventType)`
- **class `ScrolledText`** — ScrolledText
  - `.__init__(self, parent)`
  - `.destroy(self)`
  - `.clear(self)`
  - `.importfile(self, fileName, where)`
  - `.exportfile(self, fileName)`
  - `.settext(self, text)`
  - `.get(self, first, last)`
  - `.getvalue(self)`
  - `.setvalue(self, text)`
  - `.appendtext(self, text)`
  - `._hscrollMode(self)`
  - `._vscrollMode(self)`
  - `._configureScrollCommands(self)`
  - `._scrollXNow(self, first, last)`
  - `._scrollYNow(self, first, last)`
  - `._scrollBothLater(self, first, last)`
  - `._scrollBothNow(self)`
  - `._columnheaderscrolled(self, first, last)`
  - `._rowheaderscrolled(self, first, last)`
  - `._toggleHorizScrollbar(self)`
  - `._toggleVertScrollbar(self)`
  - `.bbox(self, index)`
- **class `HistoryText`** — HistoryText
  - `.__init__(self, parent)`
  - `.addhistory(self)`
  - `.next(self)`
  - `.prev(self)`
  - `.undo(self)`
  - `.redo(self)`
  - `.gethistory(self)`
  - `._modifyDisplay(self, command)`
- **class `SelectionDialog`** — SelectionDialog
  - `.__init__(self, parent)`
  - `.size(self)`
  - `.bbox(self, index)`
- **class `TextDialog`** — TextDialog
  - `.__init__(self, parent)`
  - `.bbox(self, index)`
- **class `TimeCounter`** — TimeCounter
  - `.__init__(self, parent)`
  - `._createComponents(self, kw)`
  - `._drawArrow(self, arrow, direction)`
  - `._resizeArrow(self, event)`
  - `._min(self)`
  - `._max(self)`
  - `.getvalue(self)`
  - `.setvalue(self, text)`
  - `.getstring(self)`
  - `.getint(self)`
  - `._countUp(self, button, increment)`
  - `._countDown(self, button, increment)`
  - `.increment(self, seconds)`
  - `.decrement(self, seconds)`
  - `._count(self, factor, newFlag, increment)`
  - `._setHMS(self)`
  - `._stopUpDown(self, button)`
  - `._invoke(self, event)`
  - `.invoke(self)`
  - `.destroy(self)`
- **class `AboutDialog`** — AboutDialog
  - `.__init__(self, parent)`
- `aboutversion(value)`
- `aboutcopyright(value)`
- `aboutcontact(value)`
- **class `ComboBox`** — ComboBox
  - `.__init__(self, parent)`
  - `.destroy(self)`
  - `.get(self, first, last)`
  - `.invoke(self)`
  - `.selectitem(self, index, setentry)`
  - `.size(self)`
  - `.bbox(self, index)`
  - `.clear(self)`
  - `._addHistory(self)`
  - `._next(self, event)`
  - `._previous(self, event)`
  - `._selectCmd(self, event)`
  - `._drawArrow(self, event, sunken)`
  - `._postList(self, event)`
  - `._dropdownBtnRelease(self, event)`
  - `._unpostOnNextRelease(self, event)`
  - `._resizeArrow(self, event)`
  - `._unpostList(self, event)`
  - `._selectUnpost(self, event)`
- **class `ComboBoxDialog`** — ComboBoxDialog
  - `.__init__(self, parent)`
  - `.size(self)`
  - `.bbox(self, index)`
- **class `Counter`** — Counter
  - `.__init__(self, parent)`
  - `._resizeArrow(self, event)`
  - `._drawUpArrow(self, event)`
  - `._drawDownArrow(self, event)`
  - `._drawArrow(self, arrow)`
  - `._stopCounting(self, event)`
  - `._countUp(self, event)`
  - `._countDown(self, event)`
  - `.increment(self)`
  - `.decrement(self)`
  - `._key_increment(self, event)`
  - `._key_decrement(self, event)`
  - `._datatype(self)`
  - `._forceCount(self, factor)`
  - `._count(self, factor, first)`
  - `.destroy(self)`
- `_changeNumber(text, factor, increment)`
- `_changeReal(text, factor, increment, separator)`
- `_changeDate(value, factor, increment, format, separator, yyyy)`
- `_changeTime(value, factor, increment, separator, time24)`
- **class `CounterDialog`** — CounterDialog
  - `.__init__(self, parent)`
  - `.insertentry(self, index, text)`
  - `.deleteentry(self, first, last)`
  - `.indexentry(self, index)`
- `_font_initialise(root, size, fontScheme)`
- `logicalfont(name, sizeIncr)`
- `logicalfontnames()`

### `ui/PmwBlt.pyc`
**Imports/names**: `tkinter, _busyCommand, _vectorCommand, _graphCommand, _testCommand, _chartCommand, _tabsetCommand, _haveBlt, _haveBltBusy, _forceBltDisable, setBltDisable, _checkForBlt, haveblt, havebltbusy, _loadBlt, busy_hold, busy_release, busy_forget, vector_expr, vector_names, Vector, _doConfigure, Widget, Graph, Stripchart, Tabset`

**Defines**:
- `setBltDisable(window, value)`
- `_checkForBlt(window)`
- `haveblt(window)`
- `havebltbusy(window)`
- `_loadBlt(window)`
- `busy_hold(window, cursor)`
- `busy_release(window)`
- `busy_forget(window)`
- `vector_expr(expression)`
- `vector_names(pattern)`
- **class `Vector`** — Vector
  - `.__init__(self, size, master)`
  - `.__del__(self)`
  - `.__str__(self)`
  - `.__repr__(self)`
  - `.__len__(self)`
  - `.__getitem__(self, key)`
  - `.__setitem__(self, key, value)`
  - `.__delitem__(self, key)`
  - `.__getslice__(self, start, end)`
  - `.__setslice__(self, start, end, list)`
  - `.__delslice__(self, start, end)`
  - `.__add__(self, list)`
  - `.__radd__(self, list)`
  - `.__mul__(self, n)`
  - `.append(self)`
  - `.count(self, obj)`
  - `.index(self, value)`
  - `.insert(self, index, value)`
  - `.remove(self, value)`
  - `.reverse(self)`
  - `.sort(self)`
  - `.clear(self)`
  - `.delete(self)`
  - `.expr(self, expression)`
  - `.length(self, newSize)`
  - `.range(self, first, last)`
  - `.search(self, start, end)`
  - `.set(self, lst)`
  - `.blt_sort(self)`
  - `.blt_sort_reverse(self)`
  - `.min(self)`
  - `.max(self)`
  - `.get(self)`
- `_doConfigure(widget, subcommand, option, kw)`
- **class `Graph`** — Graph
  - `.__init__(self, master, cnf)`
  - `.bar_create(self, name)`
  - `.line_create(self, name)`
  - `.extents(self, item)`
  - `.invtransform(self, winX, winY)`
  - `.inside(self, x, y)`
  - `.snap(self, photoName)`
  - `.transform(self, x, y)`
  - `.axis_cget(self, axisName, key)`
  - `.axis_configure(self, axes, option)`
  - `.axis_create(self, axisName)`
  - `.axis_delete(self)`
  - `.axis_invtransform(self, axisName, value)`
  - `.axis_limits(self, axisName)`
  - `.axis_names(self)`
  - `.axis_transform(self, axisName, value)`
  - `.xaxis_cget(self, key)`
  - `.xaxis_configure(self, option)`
  - `.xaxis_invtransform(self, value)`
  - `.xaxis_limits(self)`
  - `.xaxis_transform(self, value)`
  - `.xaxis_use(self, axisName)`
  - `.x2axis_cget(self, key)`
  - `.x2axis_configure(self, option)`
  - `.x2axis_invtransform(self, value)`
  - `.x2axis_limits(self)`
  - `.x2axis_transform(self, value)`
  - `.x2axis_use(self, axisName)`
  - `.yaxis_cget(self, key)`
  - `.yaxis_configure(self, option)`
  - `.yaxis_invtransform(self, value)`
  - `.yaxis_limits(self)`
  - `.yaxis_transform(self, value)`
  - `.yaxis_use(self, axisName)`
  - `.y2axis_cget(self, key)`
  - `.y2axis_configure(self, option)`
  - `.y2axis_invtransform(self, value)`
  - `.y2axis_limits(self)`
  - `.y2axis_transform(self, value)`
  - `.y2axis_use(self, axisName)`
  - `.crosshairs_cget(self, key)`
  - `.crosshairs_configure(self, option)`
  - `.crosshairs_off(self)`
  - `.crosshairs_on(self)`
  - `.crosshairs_toggle(self)`
  - `.element_activate(self, name)`
  - `.element_bind(self, tagName, sequence, func, add)`
  - `.element_unbind(self, tagName, sequence, funcid)`
  - `.element_cget(self, name, key)`
  - `.element_closest(self, x, y)`
  - `.element_configure(self, names, option)`
  - `.element_deactivate(self)`
  - `.element_delete(self)`
  - `.element_exists(self, name)`
  - `.element_names(self)`
  - `.element_show(self, nameList)`
  - `.element_type(self, name)`
  - `.grid_cget(self, key)`
  - `.grid_configure(self, option)`
  - `.grid_off(self)`
  - `.grid_on(self)`
  - `.grid_toggle(self)`
  - `.legend_activate(self)`
  - `.legend_bind(self, tagName, sequence, func, add)`
  - `.legend_unbind(self, tagName, sequence, funcid)`
  - `.legend_cget(self, key)`
  - `.legend_configure(self, option)`
  - `.legend_deactivate(self)`
  - `.legend_get(self, pos)`
  - `.pen_cget(self, name, key)`
  - `.pen_configure(self, names, option)`
  - `.pen_create(self, name)`
  - `.pen_delete(self)`
  - `.pen_names(self)`
  - `.postscript_cget(self, key)`
  - `.postscript_configure(self, option)`
  - `.postscript_output(self, fileName)`
  - `.marker_after(self, first, second)`
  - `.marker_before(self, first, second)`
  - `.marker_bind(self, tagName, sequence, func, add)`
  - `.marker_unbind(self, tagName, sequence, funcid)`
  - `.marker_cget(self, name, key)`
  - `.marker_configure(self, names, option)`
  - `.marker_create(self, type)`
  - `.marker_delete(self)`
  - `.marker_exists(self, name)`
  - `.marker_names(self)`
  - `.marker_type(self, name)`
- **class `Stripchart`** — Stripchart
  - `.__init__(self, master, cnf)`
- **class `Tabset`** — Tabset
  - `.__init__(self, master, cnf)`
  - `.activate(self, tabIndex)`
  - `.tag_bind(self, tagName, sequence, func, add)`
  - `.tag_unbind(self, tagName, sequence, funcid)`
  - `.delete(self, first, last)`
  - `.tab_focus(self, tabIndex)`
  - `.get(self, tabIndex)`
  - `.index(self, tabIndex)`
  - `.insert(self, position, name1)`
  - `.invoke(self, tabIndex)`
  - `.move(self, tabIndex1, beforeOrAfter, tabIndex2)`
  - `.nearest(self, x, y)`
  - `.scan_mark(self, x, y)`
  - `.scan_dragto(self, x, y)`
  - `.see(self, index)`
  - `.size(self)`
  - `.tab_cget(self, tabIndex, option)`
  - `.tab_configure(self, tabIndexes, option)`
  - `.tab_names(self)`
  - `.tab_tearoff(self, tabIndex, newName)`
  - `.view(self)`
  - `.view_moveto(self, fraction)`
  - `.view_scroll(self, number, what)`

### `ui/PmwColor.pyc`
**Imports/names**: `math, tkinter, pi, _PI, _TWO_PI, _THIRD_PI, _SIXTH_PI, float, _MAX_RGB, setscheme, getdefaultpalette, changebrightness, hue2name, bhi2saturation, hsi2rgb, average, rgb2name, rgb2brightness, rgb2hsi, name2rgb, _calcPalette, spectrum, correct, _recolorTree, changecolor, bordercolors`

**Defines**:
- `setscheme(root, background)`
- `getdefaultpalette(root)`
- `changebrightness(root, colorName, brightness)`
- `hue2name(hue, brightness)`
- `bhi2saturation(brightness, hue, intensity)`
- `hsi2rgb(hue, saturation, intensity)`
- `average(rgb1, rgb2, fraction)`
- `rgb2name(rgb)`
- `rgb2brightness(rgb)`
- `rgb2hsi(rgb)`
- `name2rgb(root, colorName, asInt)`
- `_calcPalette(root, background)`
- `spectrum(numColors, correction, saturation, intensity, extraOrange, returnHues)`
- `correct(rgb, correction)`
- `_recolorTree(widget, oldpalette, newcolors)`
- `changecolor(widget, background)`
- `bordercolors(root, colorName)`

### `ui/__init__.pyc`

### `ui/cli.pyc`
**Imports/names**: `os, queue, autologging, logged, traced, , runspec, generate_sg_template, ThreadedTaskGenerateSGTemplate, scenario_classes, EmfacScenario, RunScenario, sg_excel_writer, sg_excel_write_size_estimate, common.utils, DefVehicleClasses, GenerateSGTemplateCL`

**Defines**:
- **class `GenerateSGTemplateCL`** — GenerateSGTemplateCL
  - `.__init__(self, mySQL, run_spec_file_path, output_dir, current_scenario, generate_filename, use_preprocessed)`
  - `.run(self)`

### `ui/emission_output_management.pyc`
**Imports/names**: `itertools, random, string, MySQLdb, autologging, logged, traced, EmissionOutputManagement, _list_to_sorted_string, get_gai_cal_year_list, get_cal_year_model_year_list`

**Defines**:
- **class `EmissionOutputManagement`** — EmissionOutputManagement
  - `.__init__(self, mySQL, myScen, emission_output_table)`
  - `.insert_into_lookup_table(self)` — Insert saved table information into the lookup table
  - `.get_existing_table(self)` — Check if existing saved tables can be used, returns False if not, returns final 
  - `._check_consistency(self)`
  - `._compare_lists(self, result_dict, attribute)`
  - `._get_saved_table_list(self, month)`
  - `.get_final_tab(self, final_tab, suffix)`
- `_list_to_sorted_string(list)`
- `get_gai_cal_year_list(myScen)`
- `get_cal_year_model_year_list(myScen)`

### `ui/gui.pyc`
**Imports/names**: `base64, codecs, copy, datetime, os, queue, re, threading, time, tkinter, BOTH, BOTTOM, DISABLED, END, EXTENDED, GROOVE, HORIZONTAL, LEFT, NORMAL, RIDGE, RIGHT, SINGLE, SUNKEN, VERTICAL, Button, E, Entry, Frame, Label, LabelFrame, Listbox, Menu, Message, Scrollbar, StringVar, Tk, Toplevel, W, X, Y` ...

**Defines**:
- **class `MainGUI`** — MainGUI
  - `.__init__(self)`
  - `.initialize(self)`
  - `.set_checkpoint(self)`
  - `.create_menu(self)` — Create the menu
  - `.create_header(self)` — Create the image header
  - `.create_importdb_page(self, default_db_exists)`
  - `.process_queue_import_db(self)`
  - `.finish_import_db(self)`
  - `.import_default_db(self)`
  - `.create_dbconfig_page(self)`
  - `.create_start_page(self)`
  - `.switch_mode(self, tag)`
  - `.switch_type(self, tag)`
  - `.get_started(self)`
  - `.highlight_tab(self, tab_name)`
  - `.unhighlight_tab(self, tab_name)`
  - `.create_all_tabs(self)`
  - `.add_status_bar(self, parent, page_name, status_type)` — Add status bar at the bottom, to be used by tabs
  - `.create_running_dialog(self, dialog_type)` — Create a running dialog
  - `.cancel_run(self, dialog_type)`
  - `.create_new_run(self)`
  - `.runspec_changed(self)`
  - `.start_new_run(self)`
  - `.validate_entries(self)`
  - `.check_free_disk_space(self)`
  - `.run_emfac(self)`
  - `.process_queue_run_emfac(self)`
  - `.periodic_call_run_emfac(self)`
  - `.run_emission_modules(self)`
  - `.placeholder_callback(self)` — Function to save current scenario
  - `.open_runspec(self)` — Function to open existing scenario
  - `.update_gui(self, file_path)` — Update GUI for `file_path`
  - `.save_runspec(self)` — Function to save current scenario
  - `.show_emfac_info(self)` — Shows a simple dialog box.
  - `.process_queue_generate_template(self)`
  - `.periodic_call_generate_template(self)`
  - `.generate_template(self)`
- **class `AreaTab`** — AreaTab
  - `.__init__(self, mySQL)`
  - `.switch_area_list(self, tag)`
  - `.update_area_agg_level(self, tag)`
  - `.update_area_list(self, tag)`
  - `.update_area_tab(self)`
- **class `TimeTab`** — TimeTab
  - `.__init__(self)`
  - `.update_cal_year(self, tag)`
  - `.switch_season_month(self, tag)`
  - `.update_season_month_value(self, tag)`
  - `.update_time_agg_level(self, tag)`
  - `.update_time_tab(self)`
- **class `VehiclesTab`** — VehiclesTab
  - `.__init__(self, mySQL)`
  - `.switch_vehclass_list(self, tag)`
  - `.select_all_vehclass(self)`
  - `.update_vehclass_list(self, tag)`
  - `.update_vehclass_agg_level(self, tag)`
  - `.update_fuel_agg_level(self, tag)`
  - `.select_all_model_year(self)`
  - `.update_model_year_agg_level(self, tag)`
  - `.update_model_year_list(self, tag)`
  - `.select_all_speed(self)`
  - `.update_speed_agg_level(self, tag)`
  - `.update_speed_list(self, tag)`
  - `.get_vehicle_class_list(self, vehclass_type)`
  - `.update_vehicle_tab(self)`
- **class `MetTab`** — MetTab
  - `.__init__(self)`
  - `.validate_entry(self, show_msg, allow_empty)`
  - `.update_met_tab(self)`
- **class `VmtTab`** — VmtTab
  - `.__init__(self)`
  - `.set_sb375(self, tag, state)`
  - `.switch_vmt_type(self, tag)`
  - `.switch_speed_fractions(self, tag, state)`
  - `.update_vmt_tab(self)`
- **class `OutputTab`** — OutputTab
  - `.__init__(self)`
  - `.set_pollutants(self, tag, state)`
  - `.set_activities(self, tag, state)`
  - `.set_options(self, tag, state)`
  - `.set_save_option(self, tag, state)`
  - `.set_split_output_option(self, tag, state)`
  - `.change_output_dir(self)`
  - `.update_output_tab(self)`
- **class `SGOutputTab`** — SGOutputTab
  - `.__init__(self)`
  - `.set_report_types(self, tag, state)`
  - `.set_save_option(self, tag, state)`
  - `.change_output_dir(self)`
- **class `SGLoadTab`** — SGLoadTab
  - `.__init__(self)`
  - `.open_sg_file(self)`
  - `.load_sg_file(self)`
  - `.finish_load_sg_file(self)`
- **class `ConfigDB`** — ConfigDB
  - `.__init__(self)`
  - `.handle_invalid_dbinfo(self)`
  - `.validate_dbinfo(self)`
  - `.dbconfig_is_changed(self)` — Check if dbconfig values are changed
  - `.dbtest_callback(self)`
  - `.periodic_call_dbtest(self)`
  - `.save_callback(self)`
- `quit_confirm()`
- `emfac_gui()`
- **class `ThreadedDBTest`** — ThreadedDBTest
  - `.__init__(self, msg_queue, dbi)`
  - `.run(self)`
- `parse_config_file(cfg_file_path)` — Parse emfac config file and return the result as a dict. If parsing

### `ui/import_db.pyc`
*Import EMFAC Default Database*

**Imports/names**: `glob, os, queue, sys, threading, zipfile, autologging, logged, traced, common.config, ROOT_DIR, common.utils, create_db_version_table, get_db_version_from_db, get_updated_tables_from_csv, Thread, ThreadedTaskImportDB, import_one_sql_zip_file`

**Defines**:
- **class `ThreadedTaskImportDB`** — ThreadedTaskImportDB
  - `.__init__(self, mySQL, msg_queue, update, preprocessed)`
  - `.run(self)`
  - `.get_sql_files(self)`
  - `.import_tables(self)`
- `import_one_sql_zip_file(mySQL, sql_file_path)` — Import a zipped sql file

### `ui/run.pyc`
**Imports/names**: `copy, errno, logging, os, threading, time, traceback, autologging, TRACE, logged, traced, , calc_ammonia, calc_rates_emrate, create_tables, emrate_er_aggregation, emrate_hd, emrate_ldv, ldv_activity_post_processing, activity_output, generate_all_activities, split_bev_fcev_activity, burden_func, burden, common.config, PARALLEL_MODE, common.db, db_info_to_EFMySQL, mysqldump, common.utils, DefAreas, find_model_year_range, SPEED_BINS, emfac2013_hd_run, burden_hd_run, energy_consumption, calculate_energy_consumption, ghg, ghg_output_daily, h2_consumption` ...

**Defines**:
- **class `ThreadedTaskRunEmfac`** — ThreadedTaskRunEmfac
  - `.__init__(self, emfacScen, time_stamp, mySQL, runspec_name, output_dir, save_final_tables, use_preprocessed, preprocessed_table, parallel_context, parallel_done_queue, parallel_msg_queue, global_mysql_db_info, mySQLs_db_info, completed_contexts_file)`
  - `.run(self)`
  - `.run_parallel(self)`
  - `.run_serial(self)`
  - `.run_one_gai_one_calyear(self)`
  - `._run_emission_rates(self)`
  - `._run_emissions(self)`
  - `._run_activity_modules(self)`
  - `._run_emission_modules(self, vmt_table)`
  - `._run_sg(self, mySQL, default_emissions_table, vmt_table, pop_table, trips_table)` — Insert SG entry function here
  - `._sg_report_cleanup(self, mySQL)`
  - `._generate_reports(self, mySQL, emissions_table, sg_mode)`
  - `._push_queue_msg(self, step_time_pct, step, msg)`
  - `.acquire_lock(self)`
  - `.release_lock(self)`
  - `.split_bev_fcev_emissions(self, final_ei_table)` — split elec emissions between bev and fcev by model year
  - `.drop_model_year(self, final_ei_table)` — drop model_year from `final_ei_table`; used for SG preprocessing

