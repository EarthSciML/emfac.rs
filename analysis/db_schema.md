# EMFAC2025 Database Schema (static, shipped in `_internal/emfac/db/*.sql.zip`)

Total tables: 197 (197 = 196 shipped `.sql.zip` files + 1 runtime-created
`db_version` table per [`FINDINGS.md`](FINDINGS.md) §5).
Total SQL files: 196

> See [`FINDINGS.md`](FINDINGS.md) §1 for the runtime semantics of
> `DB_UPDATES.csv` (it is a version journal, NOT a runtime ALTER stream)
> and §5 for the 197-vs-196 reconciliation. The dynamic
> ("runtime-created") tables are in [`db_schema_runtime.md`](db_schema_runtime.md).
> This file is regenerated from the shipped `.sql.zip` dumps;
> do not edit by hand.

## `ac_cf_data`  (from ac_cf_data.sql.zip)
```sql
CREATE TABLE `ac_cf_data` (
`pol_id` smallint NOT NULL,
  `veh_class_id` smallint NOT NULL,
  `ac_slope` double(22,0) DEFAULT NULL,
  `ac_constant` double(22,0) DEFAULT NULL,
  PRIMARY KEY (`veh_class_id`,`pol_id`)
)
```

## `ac_frac`  (from ac_frac.sql.zip)
```sql
CREATE TABLE `ac_frac` (
`model_year` year NOT NULL,
  `veh_class` varchar(20) CHARACTER SET latin1 COLLATE latin1_swedish_ci NOT NULL,
  `ac_frac` double(22,0) DEFAULT NULL,
  PRIMARY KEY (`model_year`,`veh_class`) USING BTREE
)
```

## `ac_func`  (from ac_func.sql.zip)
```sql
CREATE TABLE `ac_func` (
`Age` smallint(6) DEFAULT NULL,
  `Veh_Class` varchar(20) DEFAULT NULL,
  `AC_Func` double DEFAULT NULL
)
```

## `ac_func_age_only`  (from ac_func_age_only.sql.zip)
```sql
CREATE TABLE `ac_func_age_only` (
`age` smallint NOT NULL,
  `ac_func` double DEFAULT NULL,
  PRIMARY KEY (`age`)
)
```

## `acc2_diesel`  (from acc2_diesel.sql.zip)
```sql
CREATE TABLE `acc2_diesel` (
`veh_class_id` int(11) DEFAULT NULL,
  `model_year` int(11) DEFAULT NULL
)
```

## `acc_evap_new_tech_groups`  (from acc_evap_new_tech_groups.sql.zip)
```sql
CREATE TABLE `acc_evap_new_tech_groups` (
`Tech_Group_ID_new` int(11) DEFAULT NULL,
  `Tech_Group_ID_ev` int(11) DEFAULT NULL,
  `Drnl_rest_ratio` double DEFAULT NULL,
  `Htsk_ratio` double DEFAULT NULL,
  `Run_ratio` double DEFAULT NULL,
  KEY `1` (`Tech_Group_ID_ev`)
)
```

## `acc_evap_new_tech_groups_2`  (from acc_evap_new_tech_groups_2.sql.zip)
```sql
CREATE TABLE `acc_evap_new_tech_groups_2` (
`Tech_Group_New` double DEFAULT NULL,
  `Tech_Group_Ev` double DEFAULT NULL,
  `Process_ID` double DEFAULT NULL,
  `Ratio` double DEFAULT NULL
)
```

## `acc_exh_new_tech_groups`  (from acc_exh_new_tech_groups.sql.zip)
```sql
CREATE TABLE `acc_exh_new_tech_groups` (
`Tech_Group_ID_new` tinyint(4) DEFAULT NULL,
  `Tech_Group_ID_ex` tinyint(4) DEFAULT NULL,
  `Fuel_ID` tinyint(4) DEFAULT NULL,
  `Pol_ID` tinyint(4) DEFAULT NULL,
  `Process_ID` tinyint(4) DEFAULT NULL,
  `Ratio` double DEFAULT NULL,
  KEY `1` (`Tech_Group_ID_ex`,`Process_ID`,`Pol_ID`),
  KEY `acc_er_pre_1` (`Tech_Group_ID_ex`,`Pol_ID`,`Process_ID`)
)
```

## `acc_gai_fuel_type`  (from acc_gai_fuel_type.sql.zip)
```sql
CREATE TABLE `acc_gai_fuel_type` (
`veh_class_id` int NOT NULL,
  `model_year` int NOT NULL,
  `gai` tinyint NOT NULL,
  `fuel_id` int NOT NULL,
  `fraction` double DEFAULT NULL,
  PRIMARY KEY (`veh_class_id`,`model_year`,`gai`,`fuel_id`)
)
```

## `acc_gai_fuel_type_cec2025`  (from acc_gai_fuel_type_cec2025.sql.zip)
```sql
CREATE TABLE `acc_gai_fuel_type_cec2025` (
`veh_class_id` int NOT NULL,
  `model_year` int NOT NULL,
  `gai` tinyint NOT NULL,
  `fuel_id` int NOT NULL,
  `fraction` double DEFAULT NULL,
  PRIMARY KEY (`veh_class_id`,`model_year`,`gai`,`fuel_id`)
)
```

## `accrual`  (from accrual.sql.zip)
```sql
CREATE TABLE `accrual` (
`GAI` bigint DEFAULT NULL,
  `Veh_Class_ID` bigint DEFAULT NULL,
  `Fuel_ID` bigint DEFAULT NULL,
  `VCC` bigint DEFAULT NULL,
  `Age` bigint DEFAULT NULL,
  `Accrual` double DEFAULT NULL
)
```

## `acf_pop_dist`  (from acf_pop_dist.sql.zip)
```sql
CREATE TABLE `acf_pop_dist` (
`Veh_Class_ID` int NOT NULL,
  `VCC` int NOT NULL,
  `Model_Year` int NOT NULL,
  `CYr` int NOT NULL,
  `Fuel_ID` int NOT NULL,
  `Fraction` double NOT NULL,
  PRIMARY KEY (`Veh_Class_ID`,`Model_Year`,`CYr`)
)
```

## `act_100ze_pop_dist`  (from act_100ze_pop_dist.sql.zip)
```sql
CREATE TABLE `act_100ze_pop_dist` (
`veh_class_id` int NOT NULL,
  `vcc` int NOT NULL,
  `model_year` int NOT NULL,
  `cyr` int NOT NULL,
  `fuel_id` int NOT NULL DEFAULT '3',
  `fraction` double NOT NULL DEFAULT '0',
  PRIMARY KEY (`veh_class_id`,`cyr`,`model_year`)
)
```

## `act_phase3_pop_dist`  (from act_phase3_pop_dist.sql.zip)
```sql
CREATE TABLE `act_phase3_pop_dist` (
`Veh_Class_ID` int NOT NULL,
  `VCC` int DEFAULT NULL,
  `Model_Year` int NOT NULL,
  `CYr` int NOT NULL,
  `Fuel_ID` int DEFAULT NULL,
  `Fraction` double DEFAULT NULL,
  PRIMARY KEY (`Veh_Class_ID`,`Model_Year`,`CYr`)
)
```

## `act_pop_dist`  (from act_pop_dist.sql.zip)
```sql
CREATE TABLE `act_pop_dist` (
`Veh_Class_ID` int NOT NULL,
  `VCC` int NOT NULL,
  `Model_Year` int NOT NULL,
  `CYr` int NOT NULL,
  `Fuel_ID` int NOT NULL,
  `Fraction` double NOT NULL,
  PRIMARY KEY (`Veh_Class_ID`,`CYr`,`Model_Year`)
)
```

## `age45_age_dist`  (from age45_age_dist.sql.zip)
```sql
CREATE TABLE `age45_age_dist` (
`age` int(11) DEFAULT NULL,
  `fraction` double DEFAULT NULL
)
```

## `age45_gai_vehclass_dist`  (from age45_gai_vehclass_dist.sql.zip)
```sql
CREATE TABLE `age45_gai_vehclass_dist` (
`gai` int NOT NULL,
  `veh_class_id` int NOT NULL,
  `percent` double DEFAULT NULL,
  PRIMARY KEY (`gai`,`veh_class_id`)
)
```

## `age45plus_pop`  (from age45plus_pop.sql.zip)
```sql
CREATE TABLE `age45plus_pop` (
`cy` year NOT NULL,
  `pop` double DEFAULT NULL,
  PRIMARY KEY (`cy`)
)
```

## `altcf_data`  (from altcf_data.sql.zip)
```sql
CREATE TABLE `altcf_data` (
`tech_group_id` smallint NOT NULL,
  `pol_id` smallint NOT NULL,
  `mode_id` smallint NOT NULL,
  `altcf` double NOT NULL,
  PRIMARY KEY (`tech_group_id`,`pol_id`,`mode_id`)
)
```

## `arb_tractor_trailer_reduction`  (from arb_tractor_trailer_reduction.sql.zip)
```sql
CREATE TABLE `arb_tractor_trailer_reduction` (
`Cal_year` year(4) DEFAULT NULL,
  `Model_Year` year(4) DEFAULT NULL,
  `Speed_Bin` tinyint(4) DEFAULT NULL,
  `tractor_trailor_reduction` double DEFAULT NULL,
  KEY `idx` (`Cal_year`,`Model_Year`,`Speed_Bin`)
)
```

## `area_speed_frac`  (from area_speed_frac.sql.zip)
```sql
CREATE TABLE `area_speed_frac` (
`gai` tinyint unsigned NOT NULL,
  `speed_cyr` year NOT NULL,
  `period_code` tinyint NOT NULL,
  `veh_type_tdm` varchar(1) CHARACTER SET latin1 COLLATE latin1_swedish_ci NOT NULL,
  `speed_bin` tinyint unsigned NOT NULL,
  `area_speed_fraction` double DEFAULT NULL,
  PRIMARY KEY (`gai`,`speed_cyr`,`veh_type_tdm`,`period_code`,`speed_bin`)
)
```

## `bev_fcev_split`  (from bev_fcev_split.sql.zip)
```sql
CREATE TABLE `bev_fcev_split` (
`vcc` int NOT NULL,
  `vcc_bev_reference` int NOT NULL,
  `my_range_start` int NOT NULL,
  `my_range_end` int NOT NULL,
  `fcev_frac` double DEFAULT NULL,
  PRIMARY KEY (`vcc`,`my_range_start`,`my_range_end`),
  KEY `vcc_bev_reference` (`vcc_bev_reference`)
)
```

## `bev_phev_econs`  (from bev_phev_econs.sql.zip)
```sql
CREATE TABLE `bev_phev_econs` (
`type` text COLLATE utf8mb4_unicode_ci,
  `vcc` int DEFAULT NULL,
  `speed_bin` int DEFAULT NULL,
  `evmt_frac` double DEFAULT NULL,
  `econs_per_mile` double DEFAULT NULL,
  `stop_cor` double DEFAULT NULL,
  `ChargeLoss_cor` double DEFAULT NULL
)
```

## `ca_cert_fractions`  (from ca_cert_fractions.sql.zip)
```sql
CREATE TABLE `ca_cert_fractions` (
`hd_firstsold_class` varchar(45) NOT NULL,
  `Age` int(11) NOT NULL,
  `Frac_FirstSold` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`hd_firstsold_class`,`Age`),
  KEY `Age_index` (`Age`)
)
```

## `ccf_data`  (from ccf_data.sql.zip)
```sql
CREATE TABLE `ccf_data` (
`tech_group_id` smallint NOT NULL,
  `pol_id` smallint NOT NULL,
  `mode_id` smallint NOT NULL,
  `ccf` double NOT NULL,
  PRIMARY KEY (`tech_group_id`,`pol_id`,`mode_id`)
)
```

## `co2_lcfs_corr`  (from co2_lcfs_corr.sql.zip)
```sql
CREATE TABLE `co2_lcfs_corr` (
`Cal_Year` year(4) NOT NULL,
  `LCFS_Corr` double DEFAULT NULL,
  PRIMARY KEY (`Cal_Year`)
)
```

## `co2_reduction_acc`  (from co2_reduction_acc.sql.zip)
```sql
CREATE TABLE `co2_reduction_acc` (
`model_year` year NOT NULL,
  `red_fac_pcs` double DEFAULT NULL,
  `red_fac_trucks` double DEFAULT NULL,
  PRIMARY KEY (`model_year`)
)
```

## `co2_reduction_acc2a_baseline`  (from co2_reduction_acc2a_baseline.sql.zip)
```sql
CREATE TABLE `co2_reduction_acc2a_baseline` (
`vcc` int NOT NULL,
  `model_year` int NOT NULL,
  `co2_correction_factor` double DEFAULT NULL,
  PRIMARY KEY (`vcc`,`model_year`)
)
```

## `co2_reduction_baseline`  (from co2_reduction_baseline.sql.zip)
```sql
CREATE TABLE `co2_reduction_baseline` (
`Model_Year` year(4) DEFAULT NULL,
  `Red_Fac_PCs` double DEFAULT NULL,
  `Red_Fac_Trucks` double DEFAULT NULL,
  KEY `idx` (`Model_Year`)
)
```

## `computed_start_base_cf_web`  (from computed_start_base_cf_web.sql.zip)
```sql
CREATE TABLE `computed_start_base_cf_web` (
`tech_group_id` smallint NOT NULL,
  `tcf_bound` smallint DEFAULT NULL,
  PRIMARY KEY (`tech_group_id`)
)
```

## `def_area_season`  (from def_area_season.sql.zip)
```sql
CREATE TABLE `def_area_season` (
`Month` smallint(6) DEFAULT NULL,
  `GAI` smallint(6) DEFAULT NULL,
  `Season_ID` tinyint(4) DEFAULT NULL
)
```

## `def_areas`  (from def_areas.sql.zip)
```sql
CREATE TABLE `def_areas` (
`gai` tinyint NOT NULL,
  `area` varchar(255) DEFAULT NULL,
  `county_code` tinyint DEFAULT NULL,
  `county_fips` smallint DEFAULT NULL,
  `county_name` varchar(255) DEFAULT NULL,
  `air_basin_code` varchar(255) DEFAULT NULL,
  `air_basin_code_ab` varchar(255) DEFAULT NULL,
  `air_basin_name` varchar(255) DEFAULT NULL,
  `air_district_code` varchar(255) DEFAULT NULL,
  `air_district_name` varchar(255) DEFAULT NULL,
  `fcf_area` varchar(255) DEFAULT NULL,
  `mpo` varchar(255) DEFAULT NULL,
  `air_basin_no` tinyint DEFAULT NULL,
  `air_district_no` tinyint DEFAULT NULL,
  `evap_moves_zoneid` mediumint DEFAULT NULL,
  PRIMARY KEY (`gai`),
  KEY `area_idx` (`area`),
  KEY `county_idx` (`county_name`),
  KEY `mpo_idx` (`mpo`),
  KEY `air_district_idx` (`air_district_name`),
  KEY `air_basin_idx` (`air_basin_name`)
)
```

## `def_calyr`  (from def_calyr.sql.zip)
```sql
CREATE TABLE `def_calyr` (
`CalYr` year(4) DEFAULT NULL,
  `CY_Range_Idle_T7` varchar(25) DEFAULT NULL,
  `CY_Range_Idle_APS` varchar(25) DEFAULT NULL,
  `CY_Range_Idle_T7_Sleeper` varchar(25) DEFAULT NULL,
  `Sulfur_CY` varchar(7) DEFAULT NULL,
  `Dsl_Sulfur_Schedule` varchar(5) DEFAULT NULL
)
```

## `def_cat_ncat`  (from def_cat_ncat.sql.zip)
```sql
CREATE TABLE `def_cat_ncat` (
`catalyst` varchar(5) NOT NULL,
  `cat_id` tinyint(3) DEFAULT NULL,
  PRIMARY KEY (`catalyst`)
)
```

## `def_emission_fields`  (from def_emission_fields.sql.zip)
```sql
CREATE TABLE `def_emission_fields` (
`id` int NOT NULL,
  `display_order` double NOT NULL,
  `fieldname` varchar(255) DEFAULT NULL,
  `process` varchar(255) DEFAULT NULL,
  `pollutant` varchar(255) DEFAULT NULL,
  `process_id` double DEFAULT NULL,
  `pol_id` double DEFAULT NULL,
  `total` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`id`,`display_order`)
)
```

## `def_fuel`  (from def_fuel.sql.zip)
```sql
CREATE TABLE `def_fuel` (
`Fuel_ID` tinyint(4) NOT NULL,
  `Fuel_Type` varchar(4) DEFAULT NULL,
  `TG_Fuel` varchar(1) DEFAULT NULL,
  `Fuel_Description` varchar(30) DEFAULT NULL,
  PRIMARY KEY (`Fuel_ID`)
)
```

## `def_hd_use_type`  (from def_hd_use_type.sql.zip)
```sql
CREATE TABLE `def_hd_use_type` (
`Veh_Use_ID` smallint(6) NOT NULL AUTO_INCREMENT,
  `Veh_Use_Code` varchar(50) NOT NULL,
  `Veh_Use_Description` varchar(80) NOT NULL,
  PRIMARY KEY (`Veh_Use_ID`)
)
```

## `def_hours`  (from def_hours.sql.zip)
```sql
CREATE TABLE `def_hours` (
`hour` smallint(6) DEFAULT NULL
)
```

## `def_mode_ex`  (from def_mode_ex.sql.zip)
```sql
CREATE TABLE `def_mode_ex` (
`mode_id` tinyint(4) DEFAULT NULL,
  `mode` varchar(5) DEFAULT NULL,
  `process_desc` varchar(10) DEFAULT NULL,
  `process_id` tinyint(3) DEFAULT NULL
)
```

## `def_model_year`  (from def_model_year.sql.zip)
```sql
CREATE TABLE `def_model_year` (
`model_year` year(4) NOT NULL,
  `my_range` varchar(10) DEFAULT NULL,
  `my_range_hd` varchar(10) DEFAULT NULL,
  `my_range_idle` varchar(10) DEFAULT NULL,
  `my_range_idle_t7` varchar(9) DEFAULT NULL,
  `my_range_idle_aps` varchar(9) DEFAULT NULL,
  `my_range_ng_swcv` varchar(10) DEFAULT NULL,
  `my_range_opacity` varchar(10) DEFAULT NULL,
  `my_range_hd_bw` varchar(10) DEFAULT NULL,
  PRIMARY KEY (`model_year`),
  KEY `my_range_hd` (`my_range_hd`),
  KEY `my_range_idle` (`my_range_idle`),
  KEY `my_range_opacity` (`my_range_opacity`),
  KEY `my_range_hd_bw` (`my_range_hd_bw`)
)
```

## `def_month`  (from def_month.sql.zip)
```sql
CREATE TABLE `def_month` (
`Month` tinyint(4) DEFAULT NULL,
  `Month_Desc` varchar(10) DEFAULT NULL
)
```

## `def_pollutant`  (from def_pollutant.sql.zip)
```sql
CREATE TABLE `def_pollutant` (
`pol_id` smallint NOT NULL,
  `pollutant` varchar(10) DEFAULT NULL,
  `use_pol` bit(1) DEFAULT NULL,
  `bur_use_pol` bit(1) DEFAULT NULL,
  `cefs_code` int DEFAULT NULL,
  PRIMARY KEY (`pol_id`)
)
```

## `def_process`  (from def_process.sql.zip)
```sql
CREATE TABLE `def_process` (
`process_id` bigint(20) NOT NULL,
  `process` varchar(255) DEFAULT NULL,
  `process_activity` varchar(255) DEFAULT NULL,
  `description` varchar(255) DEFAULT NULL,
  PRIMARY KEY (`process_id`)
)
```

## `def_speed_bin`  (from def_speed_bin.sql.zip)
```sql
CREATE TABLE `def_speed_bin` (
`Speed_Bin` int(11) DEFAULT NULL,
  `Speed` varchar(4) DEFAULT NULL,
  `Speed_bin_mp` decimal(10,1) DEFAULT NULL
)
```

## `def_tech_group_evap`  (from def_tech_group_evap.sql.zip)
```sql
CREATE TABLE `def_tech_group_evap` (
`Tech_Group_ID` int(11) DEFAULT NULL,
  `TechGroup` varchar(255) DEFAULT NULL,
  `TechGroupDescription` varchar(255) DEFAULT NULL,
  `TechGroupType` varchar(20) DEFAULT NULL,
  `CertStd` varchar(255) DEFAULT NULL,
  `Fuel_Type` varchar(255) DEFAULT NULL,
  `Gasoline` varchar(1) DEFAULT NULL,
  `Diesel` varchar(1) DEFAULT NULL,
  `ExhaustTech` varchar(1) DEFAULT NULL,
  `EvapTech` varchar(1) DEFAULT NULL,
  `Baseline` varchar(1) DEFAULT NULL,
  `LEV-noZEV` varchar(1) DEFAULT NULL,
  `LEV-wZEV` varchar(1) DEFAULT NULL
)
```

## `def_tech_group_ex`  (from def_tech_group_ex.sql.zip)
```sql
CREATE TABLE `def_tech_group_ex` (
`tech_group_id` smallint NOT NULL,
  `tg_fracmyr` varchar(16) DEFAULT NULL,
  `tg_fracveh` varchar(16) DEFAULT NULL,
  `tg_catalyst` smallint DEFAULT NULL,
  `tg_fueldeliv` smallint DEFAULT NULL,
  `tg_desca` varchar(128) DEFAULT NULL,
  `tg_descb` varchar(64) DEFAULT NULL,
  `tg_descc` varchar(64) DEFAULT NULL,
  `tg_descd` varchar(64) DEFAULT NULL,
  `tg_fuel` varchar(1) DEFAULT NULL,
  `fuel_id` tinyint(1) DEFAULT NULL,
  `tg_cat` varchar(4) DEFAULT NULL,
  `cat_id` tinyint DEFAULT NULL,
  `cat_ncat` varchar(4) DEFAULT NULL,
  `tg_vclass_lmdv` varchar(1) DEFAULT NULL,
  `tg_use_uc_mode` varchar(1) DEFAULT NULL,
  PRIMARY KEY (`tech_group_id`)
)
```

## `def_time_off`  (from def_time_off.sql.zip)
```sql
CREATE TABLE `def_time_off` (
`time_off_id` tinyint NOT NULL,
  `time_off` int DEFAULT NULL,
  PRIMARY KEY (`time_off_id`)
)
```

## `def_vcc_process_id_cat_id_to_eic`  (from def_vcc_process_id_cat_id_to_eic.sql.zip)
```sql
CREATE TABLE `def_vcc_process_id_cat_id_to_eic` (
`vcc` int NOT NULL,
  `process_id` smallint NOT NULL,
  `cat_id` smallint NOT NULL,
  `eic` double DEFAULT NULL,
  `eicsum` smallint DEFAULT NULL,
  `eicsou` smallint DEFAULT NULL,
  `eicmat` smallint DEFAULT NULL,
  `eicsub` smallint DEFAULT NULL,
  PRIMARY KEY (`vcc`,`process_id`,`cat_id`)
)
```

## `def_veh_class_hd`  (from def_veh_class_hd.sql.zip)
```sql
CREATE TABLE `def_veh_class_hd` (
`veh_category_id` tinyint unsigned NOT NULL,
  `vcc` smallint unsigned NOT NULL,
  `emfac2011ldv_category` varchar(10) CHARACTER SET latin1 COLLATE latin1_swedish_ci DEFAULT NULL,
  `emfac2007_category` varchar(10) CHARACTER SET latin1 COLLATE latin1_swedish_ci DEFAULT NULL,
  `emfac2011_category` varchar(50) CHARACTER SET latin1 COLLATE latin1_swedish_ci DEFAULT NULL,
  `veh_class_id` int DEFAULT NULL,
  `emfac_hd_category` varchar(50) CHARACTER SET latin1 COLLATE latin1_swedish_ci NOT NULL,
  `veh_class_idle` varchar(50) CHARACTER SET latin1 COLLATE latin1_swedish_ci DEFAULT NULL,
  `veh_class_deterioration` varchar(50) CHARACTER SET latin1 COLLATE latin1_swedish_ci DEFAULT NULL,
  `veh_class_brakewear` varchar(50) CHARACTER SET latin1 COLLATE latin1_swedish_ci DEFAULT NULL,
  `veh_class_tirewear` varchar(50) CHARACTER SET latin1 COLLATE latin1_swedish_ci DEFAULT NULL,
  `veh_class_er` varchar(2) CHARACTER SET latin1 COLLATE latin1_swedish_ci NOT NULL,
  `veh_class_er_ng` varchar(5) NOT NULL,
  `weight_group` varchar(5) CHARACTER SET latin1 COLLATE latin1_swedish_ci DEFAULT NULL,
  `veh_vocation` varchar(20) DEFAULT NULL,
  `hd_firstsold_class` varchar(45) DEFAULT NULL,
  PRIMARY KEY (`veh_category_id`),
  KEY `veh_vocation` (`veh_vocation`),
  KEY `emfac_hd_category` (`emfac_hd_category`),
  KEY `veh_class_er` (`veh_class_er`),
  KEY `veh_class_er_ng` (`veh_class_er_ng`),
  KEY `hd_firstsold_class` (`hd_firstsold_class`)
)
```

## `def_veh_class_ldv`  (from def_veh_class_ldv.sql.zip)
```sql
CREATE TABLE `def_veh_class_ldv` (
`veh_class_id` smallint(6) NOT NULL,
  `veh_class` varchar(20) CHARACTER SET latin1 DEFAULT NULL,
  `use_veh` varchar(1) CHARACTER SET latin1 DEFAULT NULL,
  `use_uc_mode` varchar(1) CHARACTER SET latin1 DEFAULT NULL,
  `veh_class_abbr` varchar(20) CHARACTER SET latin1 DEFAULT NULL,
  `veh_type_tdm` varchar(1) CHARACTER SET latin1 DEFAULT NULL,
  `emfac2011_category_id` smallint(6) DEFAULT NULL,
  `emfac202x_category_id` smallint(6) DEFAULT NULL,
  `veh_class_brakewear` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`veh_class_id`)
)
```

## `def_veh_classification_code`  (from def_veh_classification_code.sql.zip)
```sql
CREATE TABLE `def_veh_classification_code` (
`vcc` int NOT NULL,
  `emfac_current` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `emfac202x` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `emfac2011` varchar(50) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `emfac2007` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `veh_category_id` int DEFAULT NULL,
  `veh_class_id` int DEFAULT NULL,
  `light_heavy` varchar(10) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `ef_veh_tech` varchar(45) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `ef202x_veh_tech` varchar(45) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `ef2011_veh_tech` varchar(45) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `ef2007_veh_tech` varchar(45) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `truck1_truck2_nontruck` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `truck_nontruck` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `hd_firstsold_class` varchar(45) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `hd_veh_class_idle` varchar(25) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `veh_class_tdm` varchar(3) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `speed_exclude` varchar(1) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `operation_days` int DEFAULT NULL,
  `body_abbrev` varchar(3) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `fuel_abbrev` varchar(4) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `weight_abbrev` varchar(3) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `function_abbrev` varchar(5) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `vcc_abbrev` varchar(20) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  `fuel_id` int DEFAULT NULL,
  `veh_class_phasei` varchar(6) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci DEFAULT NULL,
  PRIMARY KEY (`vcc`),
  KEY `veh_class_id` (`veh_class_id`,`fuel_id`),
  KEY `emfac2011` (`emfac2011`,`fuel_abbrev`),
  KEY `emfac2007` (`emfac2007`,`fuel_abbrev`),
  KEY `hd_firstsold_class` (`hd_firstsold_class`),
  KEY `veh_cateogory_id` (`veh_category_id`),
  KEY `emfac_current` (`emfac_current`)
)
```

## `dmv_population`  (from dmv_population.sql.zip)
```sql
CREATE TABLE `dmv_population` (
`cyr` int(11) NOT NULL,
  `gai` int(11) NOT NULL,
  `veh_class_id` int(11) NOT NULL,
  `fuel_id` int(11) NOT NULL,
  `vcc` int(11) NOT NULL,
  `model_year` int(11) NOT NULL,
  `age` int(11) DEFAULT NULL,
  `total_pop` double DEFAULT NULL,
  PRIMARY KEY (`cyr`,`gai`,`model_year`,`vcc`),
  KEY `age` (`age`,`cyr`,`veh_class_id`)
)
```

## `economic_variables_ef`  (from economic_variables_ef.sql.zip)
```sql
CREATE TABLE `economic_variables_ef` (
`cal_year` int NOT NULL,
  `pop` int DEFAULT NULL,
  `gas_price` double DEFAULT NULL,
  `ur` double DEFAULT NULL,
  PRIMARY KEY (`cal_year`)
)
```

## `elec_heavy_duty_truck_frac`  (from elec_heavy_duty_truck_frac.sql.zip)
```sql
CREATE TABLE `elec_heavy_duty_truck_frac` (
`vcc` int NOT NULL,
  `vcc_ice_reference` int NOT NULL,
  `my_range_start` int NOT NULL,
  `my_range_end` int NOT NULL,
  `frac_elec` double DEFAULT NULL,
  `frac_elec_acfpublic_act_100ze` double DEFAULT NULL,
  `frac_elec_acf` double DEFAULT NULL,
  `frac_elec_acfpublic_only` double DEFAULT NULL,
  PRIMARY KEY (`vcc_ice_reference`,`my_range_start`,`my_range_end`)
)
```

## `epa_ghg_container_reduction`  (from epa_ghg_container_reduction.sql.zip)
```sql
CREATE TABLE `epa_ghg_container_reduction` (
`Model_Year` year(4) DEFAULT NULL,
  `Speed_Bin` int(11) DEFAULT NULL,
  `container_reduction` double DEFAULT NULL,
  KEY `idx` (`Model_Year`,`Speed_Bin`)
)
```

## `epa_phase_ii`  (from epa_phase_ii.sql.zip)
```sql
CREATE TABLE `epa_phase_ii` (
`model_year` year NOT NULL,
  `hd_firstsold_class` varchar(20) CHARACTER SET utf8mb3 COLLATE utf8mb3_unicode_ci NOT NULL,
  `fuel_id` tinyint NOT NULL,
  `reduction` double DEFAULT NULL,
  `reduction_act_adj` double DEFAULT NULL,
  `reduction_acf_adj` double DEFAULT NULL,
  PRIMARY KEY (`model_year`,`hd_firstsold_class`,`fuel_id`),
  KEY `idx` (`hd_firstsold_class`,`fuel_id`,`model_year`) /*!80000 INVISIBLE */,
  KEY `idx2` (`hd_firstsold_class`,`model_year`)
)
```

## `epa_phase_iii`  (from epa_phase_iii.sql.zip)
```sql
CREATE TABLE `epa_phase_iii` (
`model_year` year NOT NULL,
  `hd_firstsold_class` varchar(20) CHARACTER SET utf8mb3 COLLATE utf8mb3_unicode_ci NOT NULL,
  `fuel_id` tinyint NOT NULL,
  `reduction` double DEFAULT NULL,
  `reduction_act_adj` double DEFAULT NULL,
  `reduction_acf_adj` double DEFAULT NULL,
  PRIMARY KEY (`model_year`,`hd_firstsold_class`,`fuel_id`),
  KEY `idx` (`hd_firstsold_class`,`fuel_id`,`model_year`) /*!80000 INVISIBLE */,
  KEY `idx2` (`hd_firstsold_class`,`model_year`)
)
```

## `ev_accrual_cf`  (from ev_accrual_cf.sql.zip)
```sql
CREATE TABLE `ev_accrual_cf` (
`cal_year` int(11) NOT NULL,
  `factor` double DEFAULT NULL,
  PRIMARY KEY (`cal_year`)
)
```

## `ev_tg_frac_fuel`  (from ev_tg_frac_fuel.sql.zip)
```sql
CREATE TABLE `ev_tg_frac_fuel` (
`Veh_Class_ID` tinyint(3) DEFAULT NULL,
  `Model_Year` year(4) DEFAULT NULL,
  `Fuel_ID` tinyint(3) DEFAULT NULL,
  `VCC` int(11) DEFAULT NULL,
  `Tech_Group_ID` tinyint(3) DEFAULT NULL,
  `Frac` double DEFAULT NULL,
  KEY `1` (`VCC`,`Model_Year`,`Tech_Group_ID`)
)
```

## `ev_tg_frac_fuel_lev3`  (from ev_tg_frac_fuel_lev3.sql.zip)
```sql
CREATE TABLE `ev_tg_frac_fuel_lev3` (
`Veh_Class_ID` tinyint(3) DEFAULT NULL,
  `Model_Year` year(4) DEFAULT NULL,
  `Fuel_ID` tinyint(3) DEFAULT NULL,
  `VCC` int(11) DEFAULT NULL,
  `Tech_Group_ID` tinyint(3) DEFAULT NULL,
  `Frac` double DEFAULT NULL,
  KEY `1` (`VCC`,`Model_Year`,`Tech_Group_ID`)
)
```

## `evap_agecategory`  (from evap_agecategory.sql.zip)
```sql
CREATE TABLE `evap_agecategory` (
`ageID` smallint NOT NULL DEFAULT '0',
  `ageGroupID` smallint NOT NULL DEFAULT '0',
  `ageCategoryName` char(50) DEFAULT NULL,
  PRIMARY KEY (`ageID`),
  KEY `ageGroupID` (`ageGroupID`) USING BTREE
)
```

## `evap_averagetanktemperature`  (from evap_averagetanktemperature.sql.zip)
```sql
CREATE TABLE `evap_averagetanktemperature` (
`tankTemperatureGroupID` smallint NOT NULL DEFAULT '0',
  `zoneID` int NOT NULL DEFAULT '0',
  `monthID` smallint NOT NULL DEFAULT '0',
  `hourDayID` smallint NOT NULL DEFAULT '0',
  `opModeID` smallint NOT NULL DEFAULT '0',
  `averageTankTemperature` float DEFAULT NULL,
  `averageTankTemperatureCV` float DEFAULT NULL,
  `isUserInput` char(1) NOT NULL DEFAULT 'N',
  PRIMARY KEY (`tankTemperatureGroupID`,`zoneID`,`monthID`,`hourDayID`,`opModeID`),
  KEY `zoneID` (`zoneID`,`monthID`)
)
```

## `evap_coldsoakinitialhourfraction`  (from evap_coldsoakinitialhourfraction.sql.zip)
```sql
CREATE TABLE `evap_coldsoakinitialhourfraction` (
`sourceTypeID` smallint NOT NULL DEFAULT '0',
  `zoneID` int NOT NULL DEFAULT '0',
  `monthID` smallint NOT NULL DEFAULT '0',
  `hourDayID` smallint NOT NULL DEFAULT '0',
  `initialHourDayID` smallint NOT NULL DEFAULT '0',
  `coldSoakInitialHourFraction` float NOT NULL DEFAULT '0',
  `isUserInput` char(1) NOT NULL DEFAULT 'N',
  PRIMARY KEY (`sourceTypeID`,`zoneID`,`monthID`,`hourDayID`,`initialHourDayID`),
  KEY `isUserInput` (`isUserInput`),
  KEY `zoneID` (`zoneID`,`monthID`)
)
```

## `evap_coldsoaktanktemperature`  (from evap_coldsoaktanktemperature.sql.zip)
```sql
CREATE TABLE `evap_coldsoaktanktemperature` (
`zoneID` int NOT NULL DEFAULT '0',
  `monthID` smallint NOT NULL DEFAULT '0',
  `hourID` smallint NOT NULL DEFAULT '0',
  `coldSoakTankTemperature` float NOT NULL DEFAULT '0',
  PRIMARY KEY (`zoneID`,`monthID`,`hourID`)
)
```

## `evap_county`  (from evap_county.sql.zip)
```sql
CREATE TABLE `evap_county` (
`countyID` int NOT NULL DEFAULT '0',
  `stateID` smallint NOT NULL DEFAULT '0',
  `countyName` char(50) DEFAULT NULL,
  `altitude` char(1) DEFAULT NULL,
  `GPAFract` float DEFAULT NULL,
  `barometricPressure` float DEFAULT NULL,
  `barometricPressureCV` float DEFAULT NULL,
  PRIMARY KEY (`countyID`),
  KEY `countyID` (`countyID`,`stateID`),
  KEY `stateID` (`stateID`,`countyID`)
)
```

## `evap_cumtvvcoeffs`  (from evap_cumtvvcoeffs.sql.zip)
```sql
CREATE TABLE `evap_cumtvvcoeffs` (
`regClassID` smallint NOT NULL DEFAULT '0',
  `modelYearGroupID` int NOT NULL DEFAULT '0',
  `ageGroupID` smallint NOT NULL DEFAULT '0',
  `polProcessID` int NOT NULL DEFAULT '0',
  `tvvTermA` float DEFAULT NULL,
  `tvvTermB` float DEFAULT NULL,
  `tvvTermC` float DEFAULT NULL,
  `tvvTermACV` float DEFAULT NULL,
  `tvvTermBCV` float DEFAULT NULL,
  `tvvTermCCV` float DEFAULT NULL,
  `tvvTermAIM` float DEFAULT NULL,
  `tvvTermBIM` float DEFAULT NULL,
  `tvvTermCIM` float DEFAULT NULL,
  `tvvTermAIMCV` float DEFAULT NULL,
  `tvvTermBIMCV` float DEFAULT NULL,
  `tvvTermCIMCV` float DEFAULT NULL,
  `backPurgeFactor` double DEFAULT NULL,
  `averageCanisterCapacity` double DEFAULT NULL,
  `tvvEquation` varchar(4096) NOT NULL DEFAULT '',
  `leakEquation` varchar(4096) NOT NULL DEFAULT '',
  `leakFraction` double DEFAULT NULL,
  `tankSize` double DEFAULT NULL,
  `tankFillFraction` double DEFAULT NULL,
  `leakFractionIM` double DEFAULT NULL,
  PRIMARY KEY (`regClassID`,`modelYearGroupID`,`ageGroupID`,`polProcessID`),
  KEY `modelYearGroupID` (`modelYearGroupID`,`ageGroupID`)
)
```

## `evap_emissionratebyage`  (from evap_emissionratebyage.sql.zip)
```sql
CREATE TABLE `evap_emissionratebyage` (
`sourceBinID` bigint NOT NULL DEFAULT '0',
  `polProcessID` int NOT NULL DEFAULT '0',
  `opModeID` smallint NOT NULL DEFAULT '0',
  `ageGroupID` smallint NOT NULL DEFAULT '0',
  `meanBaseRate` float DEFAULT NULL,
  `meanBaseRateCV` float DEFAULT NULL,
  `meanBaseRateIM` float DEFAULT NULL,
  `meanBaseRateIMCV` float DEFAULT NULL,
  `dataSourceId` smallint DEFAULT NULL,
  PRIMARY KEY (`ageGroupID`,`opModeID`,`polProcessID`,`sourceBinID`),
  UNIQUE KEY `XPKEmissionRateByAge` (`sourceBinID`,`polProcessID`,`opModeID`,`ageGroupID`),
  KEY `polProcessID` (`polProcessID`)
)
```

## `evap_evaprvptemperatureadjustment`  (from evap_evaprvptemperatureadjustment.sql.zip)
```sql
CREATE TABLE `evap_evaprvptemperatureadjustment` (
`processID` smallint NOT NULL,
  `fuelTypeID` smallint NOT NULL,
  `RVP` double NOT NULL,
  `adjustTerm3` double NOT NULL DEFAULT '0',
  `adjustTerm2` double NOT NULL DEFAULT '0',
  `adjustTerm1` double NOT NULL DEFAULT '0',
  `adjustConstant` double NOT NULL DEFAULT '0',
  PRIMARY KEY (`processID`,`fuelTypeID`,`RVP`),
  KEY `RVP` (`RVP`,`processID`,`fuelTypeID`),
  KEY `RVP_2` (`RVP`,`fuelTypeID`,`processID`)
)
```

## `evap_evaptemperatureadjustment`  (from evap_evaptemperatureadjustment.sql.zip)
```sql
CREATE TABLE `evap_evaptemperatureadjustment` (
`processID` smallint NOT NULL,
  `tempAdjustTerm3` double NOT NULL DEFAULT '0',
  `tempAdjustTerm2` double NOT NULL DEFAULT '0',
  `tempAdjustTerm1` double NOT NULL DEFAULT '0',
  `tempAdjustConstant` double NOT NULL DEFAULT '0',
  PRIMARY KEY (`processID`)
)
```

## `evap_hourday`  (from evap_hourday.sql.zip)
```sql
CREATE TABLE `evap_hourday` (
`hourDayID` smallint NOT NULL DEFAULT '0',
  `dayID` smallint NOT NULL DEFAULT '0',
  `hourID` smallint NOT NULL DEFAULT '0',
  PRIMARY KEY (`hourDayID`),
  KEY `dayID` (`dayID`,`hourID`),
  KEY `hourID` (`hourID`)
)
```

## `evap_hourofanyday`  (from evap_hourofanyday.sql.zip)
```sql
CREATE TABLE `evap_hourofanyday` (
`hourID` smallint NOT NULL DEFAULT '0',
  `hourname` char(50) DEFAULT NULL,
  PRIMARY KEY (`hourID`)
)
```

## `evap_modelyeargroup`  (from evap_modelyeargroup.sql.zip)
```sql
CREATE TABLE `evap_modelyeargroup` (
`modelYearGroupID` int NOT NULL DEFAULT '0',
  `shortModYrGroupID` smallint NOT NULL DEFAULT '0',
  `modelYearGroupName` char(50) DEFAULT NULL,
  `modelYearGroupStartYear` smallint DEFAULT NULL,
  `modelYearGroupEndYear` smallint DEFAULT NULL,
  PRIMARY KEY (`modelYearGroupID`)
)
```

## `evap_samplevehicleday`  (from evap_samplevehicleday.sql.zip)
```sql
CREATE TABLE `evap_samplevehicleday` (
`vehID` int NOT NULL,
  `dayID` int NOT NULL,
  `sourcetypeid` int NOT NULL,
  KEY `vehID_dayID` (`vehID`,`dayID`) USING BTREE,
  KEY `dayID_sourcetypeid` (`dayID`,`sourcetypeid`) USING BTREE
)
```

## `evap_samplevehiclesoakingdaybasis`  (from evap_samplevehiclesoakingdaybasis.sql.zip)
```sql
CREATE TABLE `evap_samplevehiclesoakingdaybasis` (
`soakDayID` smallint NOT NULL,
  `dayID` smallint NOT NULL,
  `F` double DEFAULT NULL,
  PRIMARY KEY (`soakDayID`,`dayID`)
)
```

## `evap_samplevehicletrip`  (from evap_samplevehicletrip.sql.zip)
```sql
CREATE TABLE `evap_samplevehicletrip` (
`vehID` int NOT NULL,
  `dayID` int NOT NULL,
  `tripID` int NOT NULL,
  `hourID` int NOT NULL,
  `priortripid` int DEFAULT NULL,
  `keyontime` int DEFAULT NULL,
  `keyofftime` int DEFAULT NULL,
  KEY `vehID_dayID` (`vehID`,`dayID`) USING BTREE,
  KEY `keyontime` (`keyontime`)
)
```

## `evap_soakactivityfraction`  (from evap_soakactivityfraction.sql.zip)
```sql
CREATE TABLE `evap_soakactivityfraction` (
`sourceTypeID` smallint NOT NULL DEFAULT '0',
  `zoneID` int NOT NULL DEFAULT '0',
  `monthID` smallint NOT NULL DEFAULT '0',
  `hourDayID` smallint NOT NULL DEFAULT '0',
  `opModeID` smallint NOT NULL DEFAULT '0',
  `soakActivityFraction` float DEFAULT NULL,
  `soakActivityFractionCV` float DEFAULT NULL,
  `isUserInput` char(1) NOT NULL DEFAULT 'N',
  PRIMARY KEY (`sourceTypeID`,`zoneID`,`monthID`,`hourDayID`,`opModeID`),
  KEY `monthID` (`monthID`,`zoneID`,`opModeID`,`sourceTypeID`,`hourDayID`)
)
```

## `evap_tankvaporgencoeffs`  (from evap_tankvaporgencoeffs.sql.zip)
```sql
CREATE TABLE `evap_tankvaporgencoeffs` (
`ethanolLevelID` smallint NOT NULL DEFAULT '0',
  `altitude` char(1) NOT NULL DEFAULT '',
  `tvgTermA` float DEFAULT NULL,
  `tvgTermB` float DEFAULT NULL,
  `tvgTermC` float DEFAULT NULL,
  PRIMARY KEY (`ethanolLevelID`,`altitude`)
)
```

## `evap_veh_class_regclass_sourcetype`  (from evap_veh_class_regclass_sourcetype.sql.zip)
```sql
CREATE TABLE `evap_veh_class_regclass_sourcetype` (
`veh_class_id` tinyint NOT NULL DEFAULT '0',
  `veh_class_id_def` varchar(50) CHARACTER SET latin1 COLLATE latin1_swedish_ci NOT NULL,
  `regclassid` tinyint NOT NULL DEFAULT '0',
  `regclassid_def` varchar(50) CHARACTER SET latin1 COLLATE latin1_swedish_ci NOT NULL,
  `sourcetypeid` tinyint NOT NULL DEFAULT '0',
  `sourcetypeid_def` varchar(256) CHARACTER SET latin1 COLLATE latin1_swedish_ci DEFAULT NULL,
  PRIMARY KEY (`veh_class_id`,`regclassid`) USING BTREE,
  KEY `regclassid` (`regclassid`)
)
```

## `ex_tg_frac_fuel`  (from ex_tg_frac_fuel.sql.zip)
```sql
CREATE TABLE `ex_tg_frac_fuel` (
`Veh_Class_ID` tinyint(4) DEFAULT NULL,
  `Model_Year` year(4) DEFAULT NULL,
  `Fuel_ID` tinyint(4) DEFAULT NULL,
  `VCC` int(11) DEFAULT NULL,
  `Tech_Group_ID` smallint(6) DEFAULT NULL,
  `Frac` double DEFAULT NULL,
  KEY `1` (`VCC`,`Model_Year`,`Tech_Group_ID`),
  KEY `2` (`Tech_Group_ID`,`Veh_Class_ID`)
)
```

## `ex_tg_frac_fuel_lev3`  (from ex_tg_frac_fuel_lev3.sql.zip)
```sql
CREATE TABLE `ex_tg_frac_fuel_lev3` (
`veh_class_id` tinyint NOT NULL,
  `model_year` year NOT NULL,
  `fuel_id` tinyint NOT NULL,
  `vcc` int NOT NULL,
  `tech_group_id` smallint NOT NULL,
  `frac` double NOT NULL,
  PRIMARY KEY (`vcc`,`model_year`,`tech_group_id`),
  KEY `fuel_id` (`fuel_id`)
)
```

## `ex_tg_frac_fuel_lev4`  (from ex_tg_frac_fuel_lev4.sql.zip)
```sql
CREATE TABLE `ex_tg_frac_fuel_lev4` (
`veh_class_id` tinyint NOT NULL,
  `model_year` year NOT NULL,
  `fuel_id` tinyint NOT NULL,
  `vcc` int NOT NULL,
  `tech_group_id` smallint NOT NULL,
  `frac` double NOT NULL,
  PRIMARY KEY (`vcc`,`model_year`,`tech_group_id`),
  KEY `fuel_id` (`fuel_id`)
)
```

## `exhaust_ber_ammonia`  (from exhaust_ber_ammonia.sql.zip)
```sql
CREATE TABLE `exhaust_ber_ammonia` (
`vcc` mediumint NOT NULL,
  `model_year_first` mediumint NOT NULL,
  `model_year_last` mediumint NOT NULL,
  `x0` double DEFAULT NULL,
  PRIMARY KEY (`vcc`,`model_year_first`,`model_year_last`)
)
```

## `exhaust_ber_regressions`  (from exhaust_ber_regressions.sql.zip)
```sql
CREATE TABLE `exhaust_ber_regressions` (
`pol_id` smallint NOT NULL,
  `mode_id` smallint NOT NULL,
  `tech_group_id` smallint NOT NULL,
  `vcc` int NOT NULL,
  `veh_class_id` smallint DEFAULT NULL,
  `fuel_id` smallint DEFAULT NULL,
  `model_year_first` smallint NOT NULL,
  `model_year_last` smallint NOT NULL,
  `source` varchar(255) DEFAULT NULL,
  `reg_type` varchar(32) NOT NULL,
  `x_axis` varchar(32) DEFAULT NULL,
  `degree` int DEFAULT NULL,
  `scalar` decimal(25,20) DEFAULT NULL,
  `x0` decimal(25,20) DEFAULT NULL,
  `x1` decimal(25,20) DEFAULT NULL,
  `x2` decimal(25,20) DEFAULT NULL,
  `x3` decimal(25,20) DEFAULT NULL,
  `x4` decimal(25,20) DEFAULT NULL,
  `x5` decimal(25,20) DEFAULT NULL,
  `x6` decimal(25,20) DEFAULT NULL,
  PRIMARY KEY (`reg_type`,`tech_group_id`,`vcc`,`mode_id`,`model_year_first`,`model_year_last`,`pol_id`)
)
```

## `fuel_cf_data_dsl`  (from fuel_cf_data_dsl.sql.zip)
```sql
CREATE TABLE `fuel_cf_data_dsl` (
`Tech_Group_ID` smallint DEFAULT NULL,
  `Mode_ID` smallint DEFAULT NULL,
  `Pol_ID` smallint DEFAULT NULL,
  `Dsl_Sulfur_Schedule` varchar(15) DEFAULT NULL,
  `Fuel_CF_DSL` double DEFAULT NULL
)
```

## `fuel_cf_data_gas`  (from fuel_cf_data_gas.sql.zip)
```sql
CREATE TABLE `fuel_cf_data_gas` (
`Tech_Group_ID` smallint DEFAULT NULL,
  `Pol_ID` smallint DEFAULT NULL,
  `RFG_Phase` smallint DEFAULT NULL,
  `FUEL_CF_GAS` double DEFAULT NULL
)
```

## `fuel_conversion_factor`  (from fuel_conversion_factor.sql.zip)
```sql
CREATE TABLE `fuel_conversion_factor` (
`Fuel_ID` tinyint(3) DEFAULT NULL,
  `Pol_ID` tinyint(3) DEFAULT NULL,
  `Factor` double DEFAULT NULL
)
```

## `fuel_mix_parameters`  (from fuel_mix_parameters.sql.zip)
```sql
CREATE TABLE `fuel_mix_parameters` (
`calyr` int NOT NULL,
  `fuel` varchar(255) CHARACTER SET utf8mb3 COLLATE utf8mb3_unicode_ci NOT NULL,
  `fuel_id` int DEFAULT NULL,
  `fuel_component` varchar(255) CHARACTER SET utf8mb3 COLLATE utf8mb3_unicode_ci NOT NULL,
  `fuel_mix_fraction` double DEFAULT NULL,
  `fuel_CO2_er` double DEFAULT NULL,
  `fuel_heat_content` double DEFAULT NULL,
  PRIMARY KEY (`calyr`,`fuel`,`fuel_component`)
)
```

## `fuel_use`  (from fuel_use.sql.zip)
```sql
CREATE TABLE `fuel_use` (
`cal_year` int NOT NULL,
  `cdtfa_diesel_sales` double DEFAULT NULL,
  `cdtfa_gasoline_sales` double DEFAULT NULL,
  `cdtfa_aviation_gas_sales` double DEFAULT NULL,
  `offroad_gasoline` double DEFAULT NULL,
  `onroad_gasoline` double DEFAULT NULL,
  `ubus_gasoline_use` double DEFAULT NULL,
  `unscaled_emfac_gas_use` double DEFAULT NULL,
  `ld_fuel_matching_scalar` double DEFAULT NULL,
  `hd_fuel_matching_scalar` double DEFAULT NULL,
  PRIMARY KEY (`cal_year`)
)
```

## `gas_pm_reduction`  (from gas_pm_reduction.sql.zip)
```sql
CREATE TABLE `gas_pm_reduction` (
`Model_Year` double DEFAULT NULL,
  `Red_Fac` double DEFAULT NULL,
  KEY `Index` (`Model_Year`)
)
```

## `geographic_regions`  (from geographic_regions.sql.zip)
```sql
CREATE TABLE `geographic_regions` (
`GAI` int(11) DEFAULT NULL,
  `Area` varchar(255) DEFAULT NULL,
  `County_Code` int(11) DEFAULT NULL,
  `County_Name` varchar(255) DEFAULT NULL,
  `Air_Basin_Code` varchar(50) DEFAULT NULL,
  `Air_Basin_Code_AB` varchar(50) DEFAULT NULL,
  `Air_Basin_Name` varchar(255) DEFAULT NULL,
  `Air_District_Code` varchar(255) DEFAULT NULL,
  `Air_District_Name` varchar(255) DEFAULT NULL,
  `FCF_area` varchar(50) DEFAULT NULL
)
```

## `gwp_ipcc`  (from gwp_ipcc.sql.zip)
```sql
CREATE TABLE `gwp_ipcc` (
`Pol_ID` tinyint(4) NOT NULL,
  `GHG_Name` varchar(5) DEFAULT NULL,
  `GWP` double DEFAULT NULL,
  `Horizon_Years` tinyint(4) NOT NULL DEFAULT '100',
  `Reference` enum('IPCC AR4') DEFAULT NULL,
  PRIMARY KEY (`Pol_ID`,`Horizon_Years`)
)
```

## `h2_conversion_factor_hd`  (from h2_conversion_factor_hd.sql.zip)
```sql
CREATE TABLE `h2_conversion_factor_hd` (
`speed_bin` int NOT NULL,
  `kg_h2_per_mile` double DEFAULT NULL,
  PRIMARY KEY (`speed_bin`)
)
```

## `hc_evap_gas_spec`  (from hc_evap_gas_spec.sql.zip)
```sql
CREATE TABLE `hc_evap_gas_spec` (
`cal_year` year(4) DEFAULT NULL,
  `process_ID` tinyint(3) DEFAULT NULL,
  `pol_ID` int(1) NOT NULL DEFAULT '0',
  `factor` double DEFAULT NULL,
  KEY `idx` (`process_ID`,`pol_ID`),
  KEY `idx_hc_evap_gas_spec` (`cal_year`,`process_ID`)
)
```

## `hc_exh_dsl_spec`  (from hc_exh_dsl_spec.sql.zip)
```sql
CREATE TABLE `hc_exh_dsl_spec` (
`Pol_ID` double DEFAULT NULL,
  `factor` double DEFAULT NULL
)
```

## `hc_exh_gas_spec`  (from hc_exh_gas_spec.sql.zip)
```sql
CREATE TABLE `hc_exh_gas_spec` (
`cal_year` year(4) DEFAULT NULL,
  `process_ID` tinyint(3) DEFAULT NULL,
  `cat_id` tinyint(3) DEFAULT NULL,
  `pol_ID` int(1) NOT NULL DEFAULT '0',
  `factor` double DEFAULT NULL,
  KEY `idx` (`cal_year`,`process_ID`,`cat_id`,`pol_ID`)
)
```

## `hd_accrual_deter`  (from hd_accrual_deter.sql.zip)
```sql
CREATE TABLE `hd_accrual_deter` (
`age` tinyint(4) NOT NULL,
  `veh_class_deterioration` varchar(50) NOT NULL,
  `odometer` double DEFAULT NULL,
  `veh_class_er` varchar(2) NOT NULL,
  PRIMARY KEY (`age`,`veh_class_deterioration`)
)
```

## `hd_activity_total_acf_public_only`  (from hd_activity_total_acf_public_only.sql.zip)
```sql
CREATE TABLE `hd_activity_total_acf_public_only` (
`cy` year NOT NULL,
  `gai` tinyint NOT NULL,
  `fleet` varchar(50) CHARACTER SET latin1 COLLATE latin1_swedish_ci NOT NULL,
  `emfac_fuel` varchar(1) CHARACTER SET latin1 COLLATE latin1_swedish_ci NOT NULL,
  `age` tinyint NOT NULL,
  `my` int unsigned NOT NULL,
  `pop` double DEFAULT NULL,
  `vmt` double DEFAULT NULL,
  `pm_control` double NOT NULL,
  PRIMARY KEY (`cy`,`gai`,`fleet`,`emfac_fuel`,`age`,`my`,`pm_control`)
)
```

## `hd_area_speed_frac`  (from hd_area_speed_frac.sql.zip)
```sql
CREATE TABLE `hd_area_speed_frac` (
`veh_vocation` varchar(20) NOT NULL,
  `hour` int(11) NOT NULL DEFAULT '0',
  `speed_bin` int(11) NOT NULL DEFAULT '0',
  `area_speed_fraction` double DEFAULT NULL,
  PRIMARY KEY (`veh_vocation`,`speed_bin`,`hour`),
  KEY `idx` (`veh_vocation`,`hour`),
  KEY `idx_spd` (`veh_vocation`,`speed_bin`)
)
```

## `hd_base_emission_factor`  (from hd_base_emission_factor.sql.zip)
```sql
CREATE TABLE `hd_base_emission_factor` (
`veh_class_er` varchar(2) CHARACTER SET latin1 COLLATE latin1_swedish_ci NOT NULL,
  `fuel_id` smallint NOT NULL,
  `my_range_hd` varchar(10) CHARACTER SET latin1 COLLATE latin1_swedish_ci NOT NULL,
  `hc_zm` double DEFAULT NULL,
  `co_zm` double DEFAULT NULL,
  `nox_zm` double DEFAULT NULL,
  `pm_zm` double DEFAULT NULL,
  `co2_zm` double DEFAULT NULL,
  `hc_dr` double DEFAULT NULL,
  `co_dr` double DEFAULT NULL,
  `nox_dr` double DEFAULT NULL,
  `pm_dr` double DEFAULT NULL,
  `co2_dr` double DEFAULT NULL,
  PRIMARY KEY (`my_range_hd`,`veh_class_er`,`fuel_id`)
)
```

## `hd_base_emission_factor_dsl_swcv`  (from hd_base_emission_factor_dsl_swcv.sql.zip)
```sql
CREATE TABLE `hd_base_emission_factor_dsl_swcv` (
`veh_Class_deterioration` varchar(12) CHARACTER SET latin1 DEFAULT NULL,
  `Fuel_ID` tinyint NOT NULL,
  `Model_Year` year NOT NULL,
  `Model_Year_Range` varchar(12) CHARACTER SET latin1 DEFAULT NULL,
  `HC` double DEFAULT NULL,
  `CO` double DEFAULT NULL,
  `NOx` double DEFAULT NULL,
  `PM` double DEFAULT NULL,
  `CO2` double DEFAULT NULL
)
```

## `hd_base_emission_factor_ng_swcv`  (from hd_base_emission_factor_ng_swcv.sql.zip)
```sql
CREATE TABLE `hd_base_emission_factor_ng_swcv` (
`vcc` int DEFAULT NULL,
  `model_year` int NOT NULL,
  `model_year_range` varchar(12) DEFAULT NULL,
  `hc` double DEFAULT NULL,
  `co` double DEFAULT NULL,
  `nox` double DEFAULT NULL,
  `pm` double DEFAULT NULL,
  `co2` double DEFAULT NULL,
  PRIMARY KEY (`model_year`)
)
```

## `hd_bw_scf`  (from hd_bw_scf.sql.zip)
```sql
CREATE TABLE `hd_bw_scf` (
`veh_class_brakewear` varchar(50) NOT NULL,
  `my_range_hd_bw` varchar(50) NOT NULL,
  `speed_bin` int(11) NOT NULL,
  `pm_scf` double DEFAULT NULL,
  PRIMARY KEY (`veh_class_brakewear`,`my_range_hd_bw`,`speed_bin`),
  KEY `speed_bin_index` (`speed_bin`)
)
```

## `hd_bw_zmr`  (from hd_bw_zmr.sql.zip)
```sql
CREATE TABLE `hd_bw_zmr` (
`veh_class_brakewear` varchar(50) NOT NULL,
  `my_range_hd_bw` varchar(10) NOT NULL,
  `pm_zm` double DEFAULT NULL,
  PRIMARY KEY (`veh_class_brakewear`,`my_range_hd_bw`)
)
```

## `hd_dsl_fcf`  (from hd_dsl_fcf.sql.zip)
```sql
CREATE TABLE `hd_dsl_fcf` (
`Fuel` varchar(5) CHARACTER SET latin1 DEFAULT NULL,
  `Cyr_Sulfur_Schedule` varchar(5) CHARACTER SET latin1 NOT NULL,
  `Model_Year` varchar(12) CHARACTER SET latin1 NOT NULL,
  `NOx_FCF` decimal(12,2) DEFAULT NULL,
  `CO_FCF` int DEFAULT NULL,
  `HC_FCF` decimal(12,2) DEFAULT NULL,
  `PM_FCF` double DEFAULT NULL,
  `CO2_FCF` int DEFAULT NULL
)
```

## `hd_econs`  (from hd_econs.sql.zip)
```sql
CREATE TABLE `hd_econs` (
`category` varchar(5) CHARACTER SET utf8 COLLATE utf8_general_ci NOT NULL,
  `econs_per_mile` double DEFAULT NULL,
  PRIMARY KEY (`category`)
)
```

## `hd_econs_scf`  (from hd_econs_scf.sql.zip)
```sql
CREATE TABLE `hd_econs_scf` (
`category` varchar(5) NOT NULL,
  `speed_bin` int NOT NULL,
  `scf` double DEFAULT NULL,
  PRIMARY KEY (`category`,`speed_bin`)
)
```

## `hd_eir2013plus`  (from hd_eir2013plus.sql.zip)
```sql
CREATE TABLE `hd_eir2013plus` (
`eir_nox_base` double NOT NULL,
  `a` double DEFAULT NULL,
  `b` double DEFAULT NULL
)
```

## `hd_high_idle_summer`  (from hd_high_idle_summer.sql.zip)
```sql
CREATE TABLE `hd_high_idle_summer` (
`Veh_Class_ER` varchar(2) CHARACTER SET latin1 NOT NULL,
  `MY_Range_Idle` varchar(9) CHARACTER SET latin1 NOT NULL,
  `Season_ID` int DEFAULT NULL,
  `HC_summer` double DEFAULT NULL,
  `CO_summer` double DEFAULT NULL,
  `Nox_summer` double DEFAULT NULL,
  `PM_summer` double DEFAULT NULL,
  `CO2_summer` double DEFAULT NULL
)
```

## `hd_high_idle_winter`  (from hd_high_idle_winter.sql.zip)
```sql
CREATE TABLE `hd_high_idle_winter` (
`Veh_Class_ER` varchar(2) CHARACTER SET latin1 NOT NULL,
  `MY_Range_Idle` varchar(9) CHARACTER SET latin1 NOT NULL,
  `Season_ID` int DEFAULT NULL,
  `HC_winter` double DEFAULT NULL,
  `CO_winter` double DEFAULT NULL,
  `Nox_winter` double DEFAULT NULL,
  `PM_winter` double DEFAULT NULL,
  `CO2_winter` double DEFAULT NULL
)
```

## `hd_idle_aps_emission_factor`  (from hd_idle_aps_emission_factor.sql.zip)
```sql
CREATE TABLE `hd_idle_aps_emission_factor` (
`MY_Range_Idle_Aps` varchar(9) DEFAULT NULL,
  `HC` double DEFAULT NULL,
  `CO` double DEFAULT NULL,
  `NOx` double DEFAULT NULL,
  `PM` double DEFAULT NULL,
  `CO2` double DEFAULT NULL
)
```

## `hd_idle_emission_factor`  (from hd_idle_emission_factor.sql.zip)
```sql
CREATE TABLE `hd_idle_emission_factor` (
`Veh_Class_ER` varchar(2) CHARACTER SET latin1 NOT NULL,
  `MY_Range_Idle` varchar(9) CHARACTER SET latin1 NOT NULL,
  `HC_Idle` double DEFAULT NULL,
  `CO_Idle` double DEFAULT NULL,
  `NOx_Idle` double DEFAULT NULL,
  `PM_Idle` double DEFAULT NULL,
  `CO2_Idle` double DEFAULT NULL
)
```

## `hd_idle_hour`  (from hd_idle_hour.sql.zip)
```sql
CREATE TABLE `hd_idle_hour` (
`veh_class_idle` varchar(50) NOT NULL,
  `hr` double DEFAULT NULL,
  PRIMARY KEY (`veh_class_idle`)
)
```

## `hd_idle_hour_t7`  (from hd_idle_hour_t7.sql.zip)
```sql
CREATE TABLE `hd_idle_hour_t7` (
`Veh_Class_Idle` varchar(50) NOT NULL,
  `CY_Range_Idle_T7` varchar(9) NOT NULL,
  `MY_Range_Idle_T7` varchar(9) NOT NULL,
  `Hr_Avg` double DEFAULT NULL,
  PRIMARY KEY (`Veh_Class_Idle`,`CY_Range_Idle_T7`,`MY_Range_Idle_T7`)
)
```

## `hd_idle_temporal`  (from hd_idle_temporal.sql.zip)
```sql
CREATE TABLE `hd_idle_temporal` (
`hour` tinyint unsigned NOT NULL,
  `veh_class_idle` varchar(25) NOT NULL,
  `fraction` double DEFAULT NULL,
  PRIMARY KEY (`hour`,`veh_class_idle`)
)
```

## `hd_im_factors`  (from hd_im_factors.sql.zip)
```sql
CREATE TABLE `hd_im_factors` (
`area` varchar(255) CHARACTER SET utf8mb3 COLLATE utf8mb3_unicode_ci NOT NULL,
  `calendar_year` int NOT NULL,
  `model_year` year NOT NULL,
  `emfac_hd_category` varchar(50) CHARACTER SET utf8mb3 COLLATE utf8mb3_unicode_ci NOT NULL,
  `nox_dr_ratio` double DEFAULT NULL,
  `pm_dr_ratio` double DEFAULT NULL,
  `er_ratio_nox` double DEFAULT NULL,
  `er_ratio_pm` double DEFAULT NULL,
  PRIMARY KEY (`area`,`calendar_year`,`model_year`,`emfac_hd_category`)
)
```

## `hd_opacity_scalar`  (from hd_opacity_scalar.sql.zip)
```sql
CREATE TABLE `hd_opacity_scalar` (
`my_range_opacity` varchar(12) NOT NULL,
  `cy` int(11) NOT NULL,
  `dr_s` double DEFAULT NULL,
  PRIMARY KEY (`my_range_opacity`,`cy`),
  KEY `CY_index` (`cy`)
)
```

## `hd_phase3`  (from hd_phase3.sql.zip)
```sql
CREATE TABLE `hd_phase3` (
`veh_category_id` tinyint NOT NULL,
  `model_year` year NOT NULL,
  `phase3_ze_frac` double DEFAULT NULL,
  `phase3_ze_frac_off` double DEFAULT NULL,
  PRIMARY KEY (`veh_category_id`,`model_year`)
)
```

## `hd_reflash_diff`  (from hd_reflash_diff.sql.zip)
```sql
CREATE TABLE `hd_reflash_diff` (
`Speed_Bin` tinyint(3) unsigned DEFAULT NULL,
  `HC` double DEFAULT NULL,
  `CO` double DEFAULT NULL,
  `NOx` double DEFAULT NULL,
  `PM` double DEFAULT NULL,
  `CO2` double DEFAULT NULL
)
```

## `hd_reflash_phase_in_rate`  (from hd_reflash_phase_in_rate.sql.zip)
```sql
CREATE TABLE `hd_reflash_phase_in_rate` (
`CalYr` year(4) DEFAULT NULL,
  `Reflash_Rate` double DEFAULT NULL
)
```

## `hd_reflashable_fraction`  (from hd_reflashable_fraction.sql.zip)
```sql
CREATE TABLE `hd_reflashable_fraction` (
`Veh_Class_ER` varchar(2) DEFAULT NULL,
  `Model_Year` year(4) DEFAULT NULL,
  `Reflashable_Fraction` double DEFAULT NULL
)
```

## `hd_spd_cf`  (from hd_spd_cf.sql.zip)
```sql
CREATE TABLE `hd_spd_cf` (
`veh_class_er` varchar(2) CHARACTER SET latin1 NOT NULL,
  `model_year` year NOT NULL,
  `my_range` varchar(9) CHARACTER SET latin1 DEFAULT NULL,
  `speed_bin` tinyint NOT NULL,
  `hd_speed_bin_mp` decimal(10,1) DEFAULT NULL,
  `hc_scf` double DEFAULT NULL,
  `co_scf` double DEFAULT NULL,
  `nox_scf` double DEFAULT NULL,
  `pm_scf` double DEFAULT NULL,
  `co2_scf` double DEFAULT NULL
)
```

## `hd_spd_cf_ng`  (from hd_spd_cf_ng.sql.zip)
```sql
CREATE TABLE `hd_spd_cf_ng` (
`vcc` int DEFAULT NULL,
  `my_range` varchar(10) NOT NULL,
  `speed_bin` tinyint NOT NULL,
  `hd_speed_bin_mp` decimal(12,2) DEFAULT NULL,
  `hc_scf` double DEFAULT NULL,
  `co_scf` double DEFAULT NULL,
  `nox_scf` double DEFAULT NULL,
  `pm_scf` double DEFAULT NULL,
  `co2_scf` double DEFAULT NULL,
  PRIMARY KEY (`my_range`,`speed_bin`),
  KEY `idx_speed` (`speed_bin`)
)
```

## `hd_start_emission_factor`  (from hd_start_emission_factor.sql.zip)
```sql
CREATE TABLE `hd_start_emission_factor` (
`veh_class_er` varchar(2) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `model_year` int NOT NULL,
  `time_off` int NOT NULL,
  `nox_hd_strex` double DEFAULT NULL,
  PRIMARY KEY (`veh_class_er`,`time_off`,`model_year`)
)
```

## `hd_start_hour_freq`  (from hd_start_hour_freq.sql.zip)
```sql
CREATE TABLE `hd_start_hour_freq` (
`veh_vocation` varchar(20) DEFAULT NULL,
  `hour` int NOT NULL DEFAULT '0',
  `start_freq` double DEFAULT NULL
)
```

## `hd_starts_per_day_vocation`  (from hd_starts_per_day_vocation.sql.zip)
```sql
CREATE TABLE `hd_starts_per_day_vocation` (
`veh_vocation` varchar(20) NOT NULL,
  `starts_per_day` double DEFAULT NULL,
  PRIMARY KEY (`veh_vocation`)
)
```

## `hd_t7_sleeper`  (from hd_t7_sleeper.sql.zip)
```sql
CREATE TABLE `hd_t7_sleeper` (
`Veh_Class_Idle` varchar(50) DEFAULT NULL,
  `CY_Range_Idle_T7_Sleeper` varchar(9) DEFAULT NULL,
  `Non_sleeper` double DEFAULT NULL,
  `Sleeper` double DEFAULT NULL,
  `Non_sleeper_compliance` double DEFAULT NULL,
  `Sleeper_compliance` double DEFAULT NULL
)
```

## `hd_time_in_ca`  (from hd_time_in_ca.sql.zip)
```sql
CREATE TABLE `hd_time_in_ca` (
`veh_category_ID` tinyint(3) unsigned NOT NULL,
  `fraction_in_ca` double NOT NULL,
  PRIMARY KEY (`veh_category_ID`)
)
```

## `hd_time_off_freq_by_hour`  (from hd_time_off_freq_by_hour.sql.zip)
```sql
CREATE TABLE `hd_time_off_freq_by_hour` (
`veh_vocation` varchar(20) DEFAULT NULL,
  `hour` int NOT NULL DEFAULT '0',
  `time_off` int NOT NULL DEFAULT '0',
  `time_off_freq` double DEFAULT NULL,
  KEY `idx` (`veh_vocation`,`hour`)
)
```

## `hd_tw_emission_factor`  (from hd_tw_emission_factor.sql.zip)
```sql
CREATE TABLE `hd_tw_emission_factor` (
`Veh_Class_Tirewear` varchar(50) DEFAULT NULL,
  `PM` double DEFAULT NULL
)
```

## `highidle_cf_data`  (from highidle_cf_data.sql.zip)
```sql
CREATE TABLE `highidle_cf_data` (
`Season_ID` tinyint(4) DEFAULT NULL,
  `Pol_ID` smallint(6) DEFAULT NULL,
  `High_Idle_CF` double DEFAULT NULL
)
```

## `human_pop`  (from human_pop.sql.zip)
```sql
CREATE TABLE `human_pop` (
`county` text,
  `cyr` int DEFAULT NULL,
  `pop` int DEFAULT NULL
)
```

## `idle_frac`  (from idle_frac.sql.zip)
```sql
CREATE TABLE `idle_frac` (
`veh_class_id` int DEFAULT NULL,
  `fuel_id` int DEFAULT NULL,
  `vcc` int NOT NULL,
  `idle_frac` double DEFAULT NULL,
  PRIMARY KEY (`vcc`),
  KEY `idle_frac_veh_class_id_IDX` (`veh_class_id`,`idle_frac`) USING BTREE
)
```

## `ld_activity_baseline_sg`  (from ld_activity_baseline_sg.sql.zip)
```sql
CREATE TABLE `ld_activity_baseline_sg` (
`cyr` year NOT NULL,
  `gai` tinyint NOT NULL,
  `veh_class_id` tinyint DEFAULT NULL,
  `model_year` year NOT NULL,
  `fuel_id` tinyint DEFAULT NULL,
  `vcc` int NOT NULL,
  `total_pop` double DEFAULT NULL,
  `vmt` double DEFAULT NULL,
  PRIMARY KEY (`cyr`,`gai`,`vcc`,`model_year`),
  KEY `cyr` (`cyr`,`gai`,`veh_class_id`,`model_year`),
  KEY `model_year` (`model_year`)
)
```

## `ld_activity_wrule_cec2025`  (from ld_activity_wrule_cec2025.sql.zip)
```sql
CREATE TABLE `ld_activity_wrule_cec2025` (
`cyr` year NOT NULL,
  `gai` tinyint NOT NULL,
  `veh_class_id` tinyint DEFAULT NULL,
  `model_year` year NOT NULL,
  `fuel_id` tinyint DEFAULT NULL,
  `vcc` int NOT NULL,
  `total_pop` double DEFAULT NULL,
  `vmt` double DEFAULT NULL,
  PRIMARY KEY (`cyr`,`gai`,`vcc`,`model_year`),
  KEY `cyr` (`cyr`,`gai`,`veh_class_id`,`model_year`),
  KEY `model_year` (`model_year`)
)
```

## `ld_new_vehicle_sales_forecast`  (from ld_new_vehicle_sales_forecast.sql.zip)
```sql
CREATE TABLE `ld_new_vehicle_sales_forecast` (
`cyr` year NOT NULL,
  `new_sales_f` double DEFAULT NULL,
  PRIMARY KEY (`cyr`)
)
```

## `ld_new_vehicle_sales_forecast_noacc2`  (from ld_new_vehicle_sales_forecast_noacc2.sql.zip)
```sql
CREATE TABLE `ld_new_vehicle_sales_forecast_noacc2` (
`cyr` year NOT NULL,
  `new_sales_f` double DEFAULT NULL,
  PRIMARY KEY (`cyr`)
)
```

## `lhd_activity_total_acf_no_act`  (from lhd_activity_total_acf_no_act.sql.zip)
```sql
CREATE TABLE `lhd_activity_total_acf_no_act` (
`cyr` year NOT NULL,
  `gai` tinyint NOT NULL,
  `veh_class_id` tinyint DEFAULT NULL,
  `model_year` year NOT NULL,
  `fuel_id` tinyint DEFAULT NULL,
  `vcc` int NOT NULL,
  `total_pop` double DEFAULT NULL,
  `vmt` double DEFAULT NULL,
  PRIMARY KEY (`cyr`,`gai`,`model_year`,`vcc`),
  KEY `cyr` (`cyr`,`gai`,`veh_class_id`,`model_year`)
)
```

## `lhdt_public_ratio`  (from lhdt_public_ratio.sql.zip)
```sql
CREATE TABLE `lhdt_public_ratio` (
`gai_reference` tinyint NOT NULL,
  `cal_year` year NOT NULL,
  `veh_class_id` tinyint DEFAULT NULL,
  `model_year` year NOT NULL,
  `fuel_id` tinyint DEFAULT NULL,
  `vcc_reference` int NOT NULL,
  `public_ratio` double DEFAULT NULL,
  `nonpublic_ratio` double DEFAULT NULL,
  PRIMARY KEY (`gai_reference`,`vcc_reference`,`cal_year`,`model_year`)
)
```

## `low_nox_sales_frac`  (from low_nox_sales_frac.sql.zip)
```sql
CREATE TABLE `low_nox_sales_frac` (
`Model_Year` int(11) NOT NULL,
  `frac` double DEFAULT NULL,
  PRIMARY KEY (`Model_Year`)
)
```

## `lownox_zmr_dr_sf`  (from lownox_zmr_dr_sf.sql.zip)
```sql
CREATE TABLE `lownox_zmr_dr_sf` (
`my_begin` int NOT NULL,
  `my_end` int NOT NULL,
  `zmr_scaling` double DEFAULT NULL,
  `dr_scaling` double DEFAULT NULL,
  `zmr_scaling_fed` double DEFAULT NULL,
  PRIMARY KEY (`my_begin`),
  KEY `my_end_index` (`my_end`)
)
```

## `natural_gas_heavy_duty_truck_forecast`  (from natural_gas_heavy_duty_truck_forecast.sql.zip)
```sql
CREATE TABLE `natural_gas_heavy_duty_truck_forecast` (
`air_district_no` int NOT NULL,
  `vcc` int DEFAULT NULL,
  `vcc_dsl_reference` int NOT NULL,
  `intercept` double DEFAULT NULL,
  `slope` double DEFAULT NULL,
  `prediction_class` varchar(25) DEFAULT NULL,
  `emfac_202x` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`air_district_no`,`vcc_dsl_reference`)
)
```

## `ncat_split`  (from ncat_split.sql.zip)
```sql
CREATE TABLE `ncat_split` (
`Veh_Class_ID` tinyint(3) unsigned DEFAULT NULL,
  `VCC` int(5) unsigned DEFAULT NULL,
  `Model_Year` year(4) DEFAULT NULL,
  `Pol_ID` tinyint(3) unsigned DEFAULT NULL,
  `Percent_NCAT` double DEFAULT NULL,
  KEY `idx` (`VCC`,`Model_Year`,`Pol_ID`),
  KEY `idx2` (`Veh_Class_ID`,`Model_Year`),
  KEY `idx3` (`Pol_ID`)
)
```

## `ng_frac_hist`  (from ng_frac_hist.sql.zip)
```sql
CREATE TABLE `ng_frac_hist` (
`district` varchar(50) NOT NULL,
  `emfac202x` varchar(50) NOT NULL,
  `fleet type` varchar(50) DEFAULT NULL,
  `air_district_no` int NOT NULL,
  `fraction` double DEFAULT NULL,
  `model_year` int NOT NULL,
  `vcc` int DEFAULT NULL,
  `vcc_dsl_reference` int DEFAULT NULL,
  PRIMARY KEY (`air_district_no`,`model_year`,`emfac202x`,`district`)
)
```

## `ng_idle_er`  (from ng_idle_er.sql.zip)
```sql
CREATE TABLE `ng_idle_er` (
`veh_rank` varchar(10) NOT NULL,
  `co2_2010` double DEFAULT NULL,
  `nox_2010` double DEFAULT NULL,
  `hc_2010` double DEFAULT NULL,
  `co_2010` double DEFAULT NULL,
  `pm_2010` double DEFAULT NULL,
  `co2_low` double DEFAULT NULL,
  `nox_low` double DEFAULT NULL,
  `hc_low` double DEFAULT NULL,
  `co_low` double DEFAULT NULL,
  `pm_low` double DEFAULT NULL,
  PRIMARY KEY (`veh_rank`)
)
```

## `ng_swcv_penetration`  (from ng_swcv_penetration.sql.zip)
```sql
CREATE TABLE `ng_swcv_penetration` (
`model_year` int NOT NULL,
  `air_district_code` varchar(5) NOT NULL,
  `frac` double DEFAULT NULL,
  `air_district_name` varchar(50) DEFAULT NULL,
  PRIMARY KEY (`model_year`,`air_district_code`)
)
```

## `ntad_vmt_frac`  (from ntad_vmt_frac.sql.zip)
```sql
CREATE TABLE `ntad_vmt_frac` (
`GAI` int(11) DEFAULT NULL,
  `NTAD_VMT_Frac` double DEFAULT NULL,
  KEY `1` (`GAI`)
)
```

## `odometer`  (from odometer.sql.zip)
```sql
CREATE TABLE `odometer` (
`veh_class_id` smallint(6) NOT NULL,
  `age` smallint(6) NOT NULL,
  `fuel_id` smallint(6) NOT NULL,
  `vcc` int(11) NOT NULL,
  `odometer` double DEFAULT NULL,
  PRIMARY KEY (`veh_class_id`,`age`,`fuel_id`)
)
```

## `phev_exhaust_ber`  (from phev_exhaust_ber.sql.zip)
```sql
CREATE TABLE `phev_exhaust_ber` (
`Pol_ID` int DEFAULT NULL,
  `Mode_ID` int DEFAULT NULL,
  `Blended` varchar(50) DEFAULT NULL,
  `VCC` int DEFAULT NULL,
  `Veh_Class_ID` int DEFAULT NULL,
  `Fuel_ID` int DEFAULT NULL,
  `Model_Year_First` int DEFAULT NULL,
  `Model_Year_Last` int DEFAULT NULL,
  `Source` text,
  `Reg_Type` text,
  `X_Axis` text,
  `Degree` int DEFAULT NULL,
  `Scalar` int DEFAULT NULL,
  `X0` double DEFAULT NULL,
  `X1` text,
  `X2` text,
  `X3` text,
  `X4` text,
  `X5` text,
  `X6` text
)
```

## `phev_fuf_blendfrac3`  (from phev_fuf_blendfrac3.sql.zip)
```sql
CREATE TABLE `phev_fuf_blendfrac3` (
`Model_Year` int(11) DEFAULT NULL,
  `veh_class_id` int(11) DEFAULT NULL,
  `UF_Blended` double DEFAULT NULL,
  `UF_Nonblended` double DEFAULT NULL,
  `BlendFrac` double DEFAULT NULL
)
```

## `phev_gai_pop_dist`  (from phev_gai_pop_dist.sql.zip)
```sql
CREATE TABLE `phev_gai_pop_dist` (
`veh_class_id` int NOT NULL,
  `model_year` int NOT NULL,
  `gai` tinyint NOT NULL,
  `fuel_id` int NOT NULL,
  `fraction` double DEFAULT NULL,
  `vcc` int NOT NULL,
  PRIMARY KEY (`veh_class_id`,`model_year`,`gai`,`fuel_id`)
)
```

## `phev_gai_pop_dist_cec2025`  (from phev_gai_pop_dist_cec2025.sql.zip)
```sql
CREATE TABLE `phev_gai_pop_dist_cec2025` (
`veh_class_id` int NOT NULL,
  `model_year` int NOT NULL,
  `gai` tinyint NOT NULL,
  `fuel_id` int NOT NULL,
  `fraction` double DEFAULT NULL,
  `vcc` int NOT NULL,
  PRIMARY KEY (`veh_class_id`,`model_year`,`gai`,`fuel_id`)
)
```

## `phev_pop_dist`  (from phev_pop_dist.sql.zip)
```sql
CREATE TABLE `phev_pop_dist` (
`veh_class_id` int(11) NOT NULL,
  `vcc` int(11) NOT NULL,
  `model_year` int(11) NOT NULL,
  `fuel_id` int(11) DEFAULT NULL,
  `fraction` double DEFAULT NULL,
  PRIMARY KEY (`model_year`,`veh_class_id`)
)
```

## `phev_pop_dist_baseline`  (from phev_pop_dist_baseline.sql.zip)
```sql
CREATE TABLE `phev_pop_dist_baseline` (
`Veh_Class_ID` int(11) DEFAULT NULL,
  `VCC` int(11) NOT NULL,
  `Model_Year` int(11) NOT NULL,
  `Fuel_ID` int(11) DEFAULT NULL,
  `Fraction` double DEFAULT NULL,
  PRIMARY KEY (`VCC`,`Model_Year`)
)
```

## `phev_scf_data_5mph`  (from phev_scf_data_5mph.sql.zip)
```sql
CREATE TABLE `phev_scf_data_5mph` (
`veh_class_id` int(11) DEFAULT NULL,
  `vcc` int(11) DEFAULT NULL,
  `fuel_id` int(11) DEFAULT NULL,
  `pol_id` int(11) DEFAULT NULL,
  `mode_id` int(11) DEFAULT NULL,
  `speed_bin` int(11) DEFAULT NULL,
  `scf` double DEFAULT NULL,
  KEY `veh_class_id_vcc_mode_id_pol_id` (`veh_class_id`,`vcc`,`mode_id`,`pol_id`)
)
```

## `phev_soakcf_coefficients`  (from phev_soakcf_coefficients.sql.zip)
```sql
CREATE TABLE `phev_soakcf_coefficients` (
`Veh_Class_ID` int(11) DEFAULT NULL,
  `Pol_ID` int(11) DEFAULT NULL,
  `Blended` varchar(50) DEFAULT NULL,
  `HighLow_ID` int(11) DEFAULT NULL,
  `bound` int(11) DEFAULT NULL,
  `a0` double DEFAULT NULL,
  `a1` double DEFAULT NULL,
  `a2` text
)
```

## `phev_start_hour_distribution`  (from phev_start_hour_distribution.sql.zip)
```sql
CREATE TABLE `phev_start_hour_distribution` (
`VCC` int DEFAULT NULL,
  `Blended` varchar(50) DEFAULT NULL,
  `FirstStart` varchar(50) DEFAULT NULL,
  `Hour` int DEFAULT NULL,
  `Start_Run_Freq` double DEFAULT NULL
)
```

## `phev_time_off_freq`  (from phev_time_off_freq.sql.zip)
```sql
CREATE TABLE `phev_time_off_freq` (
`Veh_Class_ID` int DEFAULT NULL,
  `Fuel_ID` int DEFAULT NULL,
  `Blended` varchar(50) DEFAULT NULL,
  `FirstStart` varchar(50) DEFAULT NULL,
  `Hour` int DEFAULT NULL,
  `Time_Off_ID` int DEFAULT NULL,
  `Time_Off_Freq` double DEFAULT NULL,
  `Time_Off` int DEFAULT NULL
)
```

## `phev_veh_start`  (from phev_veh_start.sql.zip)
```sql
CREATE TABLE `phev_veh_start` (
`Veh_Class_ID` int DEFAULT NULL,
  `VCC` int DEFAULT NULL,
  `Fuel_ID` int DEFAULT NULL,
  `Blended` varchar(50) DEFAULT NULL,
  `FirstStart` varchar(50) DEFAULT NULL,
  `Vehicle_Start` double DEFAULT NULL
)
```

## `pm_control_pfi_update`  (from pm_control_pfi_update.sql.zip)
```sql
CREATE TABLE `pm_control_pfi_update` (
`Model_Year` int(11) DEFAULT NULL,
  `runex_factor` double DEFAULT NULL,
  `strex_factor` double DEFAULT NULL,
  KEY `idx` (`Model_Year`)
)
```

## `pm_frac`  (from pm_frac.sql.zip)
```sql
CREATE TABLE `pm_frac` (
`cat_ncat` varchar(7) NOT NULL,
  `process_id` tinyint(3) NOT NULL,
  `pm30` double DEFAULT NULL,
  `pm10` double DEFAULT NULL,
  `pm2_5` double DEFAULT NULL,
  PRIMARY KEY (`cat_ncat`,`process_id`),
  KEY `idx` (`cat_ncat`,`process_id`),
  KEY `idx2` (`process_id`)
)
```

## `rebound_scenario_lev3`  (from rebound_scenario_lev3.sql.zip)
```sql
CREATE TABLE `rebound_scenario_lev3` (
`Scenario` varchar(255) DEFAULT NULL,
  `CYr` int(11) DEFAULT NULL,
  `Veh_Class_ID` int(11) DEFAULT NULL,
  `Fuel_ID` int(11) DEFAULT NULL,
  `VCC` int(11) DEFAULT NULL,
  `Age` int(11) DEFAULT NULL,
  `Model_Year` int(11) DEFAULT NULL,
  `Rebound` double DEFAULT NULL,
  KEY `1` (`CYr`,`VCC`,`Age`)
)
```

## `recession_factor`  (from recession_factor.sql.zip)
```sql
CREATE TABLE `recession_factor` (
`CYr` int(11) DEFAULT NULL,
  `f_recession` double DEFAULT NULL,
  `f_normal` double DEFAULT NULL
)
```

## `regression_coeff`  (from regression_coeff.sql.zip)
```sql
CREATE TABLE `regression_coeff` (
`reg_type` text,
  `c_gas_price` double DEFAULT NULL,
  `c_ur` double DEFAULT NULL,
  `c_cons` double DEFAULT NULL,
  `c_dis_inc` double DEFAULT NULL,
  `c_l2_hs_strt` double DEFAULT NULL
)
```

## `rhcf_data_mclass_htest`  (from rhcf_data_mclass_htest.sql.zip)
```sql
CREATE TABLE `rhcf_data_mclass_htest` (
`Tech_Group_ID` smallint DEFAULT NULL,
  `Mode_ID` smallint DEFAULT NULL,
  `Htest` double DEFAULT NULL,
  `Mclass` double DEFAULT NULL
)
```

## `rhcf_data_mclass_htest_web`  (from rhcf_data_mclass_htest_web.sql.zip)
```sql
CREATE TABLE `rhcf_data_mclass_htest_web` (
`vcc` int NOT NULL,
  `htest` int DEFAULT NULL,
  `mclass` double DEFAULT NULL,
  PRIMARY KEY (`vcc`)
)
```

## `rvp`  (from rvp.sql.zip)
```sql
CREATE TABLE `rvp` (
`GAI` int(11) DEFAULT NULL,
  `Cyr` int(11) DEFAULT NULL,
  `Month` int(11) DEFAULT NULL,
  `RVP` double DEFAULT NULL
)
```

## `scf_data_5mph`  (from scf_data_5mph.sql.zip)
```sql
CREATE TABLE `scf_data_5mph` (
`veh_class_id` smallint NOT NULL,
  `tech_group_id` int NOT NULL,
  `fuel_id` smallint NOT NULL,
  `pol_id` smallint NOT NULL,
  `mode_id` smallint NOT NULL,
  `speed_bin` smallint NOT NULL,
  `scf` double NOT NULL,
  PRIMARY KEY (`veh_class_id`,`tech_group_id`,`fuel_id`,`pol_id`,`mode_id`,`speed_bin`),
  KEY `veh_class_id_speed_bin` (`veh_class_id`,`speed_bin`),
  KEY `veh_class_id_fuel_id` (`veh_class_id`,`fuel_id`),
  KEY `fuel_id` (`fuel_id`)
)
```

## `soakcf_bound`  (from soakcf_bound.sql.zip)
```sql
CREATE TABLE `soakcf_bound` (
`Pollutant` varchar(5) NOT NULL,
  `Catalyst_Soak_Group` varchar(12) DEFAULT NULL,
  `SOAK_CAT` int(11) NOT NULL,
  `BOUND` int(11) DEFAULT NULL,
  PRIMARY KEY (`Pollutant`,`SOAK_CAT`)
)
```

## `soakcf_cat_group`  (from soakcf_cat_group.sql.zip)
```sql
CREATE TABLE `soakcf_cat_group` (
`TG_CAT` varchar(4) DEFAULT NULL,
  `SOAK_CAT` int(11) DEFAULT NULL,
  `Soak_Catalyst_Desc` varchar(50) DEFAULT NULL
)
```

## `soakcf_coefficients`  (from soakcf_coefficients.sql.zip)
```sql
CREATE TABLE `soakcf_coefficients` (
`pol_id` tinyint NOT NULL,
  `soak_cat` tinyint NOT NULL,
  `highlow_id` tinyint NOT NULL,
  `a0` double NOT NULL,
  `a1` double NOT NULL,
  `a2` double NOT NULL,
  `pollutant` varchar(10) NOT NULL,
  `highlow` varchar(4) NOT NULL,
  KEY `index1` (`pollutant`,`soak_cat`)
)
```

## `soakcf_coefficients_rev_2016`  (from soakcf_coefficients_rev_2016.sql.zip)
```sql
CREATE TABLE `soakcf_coefficients_rev_2016` (
`Tech_Group_ID` int(11) NOT NULL,
  `Soak_Group` varchar(12) NOT NULL,
  `Pol_ID` int(11) NOT NULL,
  `HighLow_ID` int(11) NOT NULL,
  `bound` decimal(12,2) DEFAULT NULL,
  `a2` double DEFAULT NULL,
  `a1` double DEFAULT NULL,
  `a0` double DEFAULT NULL,
  KEY `idx` (`Tech_Group_ID`,`Pol_ID`,`HighLow_ID`)
)
```

## `soakcf_coefficients_rev_acc2`  (from soakcf_coefficients_rev_acc2.sql.zip)
```sql
CREATE TABLE `soakcf_coefficients_rev_acc2` (
`Tech_Group_ID` int(11) DEFAULT NULL,
  `Soak_Group` text,
  `Pol_ID` int(11) DEFAULT NULL,
  `HighLow_ID` int(11) DEFAULT NULL,
  `bound` int(11) DEFAULT NULL,
  `a2` double DEFAULT NULL,
  `a1` double DEFAULT NULL,
  `a0` double DEFAULT NULL
)
```

## `start_base_cf_cat_group`  (from start_base_cf_cat_group.sql.zip)
```sql
CREATE TABLE `start_base_cf_cat_group` (
`CYCLE` varchar(25) DEFAULT NULL,
  `TG_CAT` varchar(4) DEFAULT NULL,
  `Catalyst_Start_Group` varchar(255) DEFAULT NULL,
  `BASE_CF_CAT` int(11) DEFAULT NULL
)
```

## `start_hour_distribution`  (from start_hour_distribution.sql.zip)
```sql
CREATE TABLE `start_hour_distribution` (
`VCC` int DEFAULT NULL,
  `Hour` tinyint DEFAULT NULL,
  `Start_Run_Freq` double DEFAULT NULL,
  KEY `vcc` (`VCC`,`Hour`)
)
```

## `start_hour_distribution_sg`  (from start_hour_distribution_sg.sql.zip)
```sql
CREATE TABLE `start_hour_distribution_sg` (
`VCC` int DEFAULT NULL,
  `Hour` tinyint DEFAULT NULL,
  `Start_Run_Freq` double DEFAULT NULL,
  KEY `vcc` (`VCC`,`Hour`)
)
```

## `startcf_variables`  (from startcf_variables.sql.zip)
```sql
CREATE TABLE `startcf_variables` (
`Pollutant` varchar(10) DEFAULT NULL,
  `BASE_CF_CAT` tinyint(4) DEFAULT NULL,
  `CYCLE` varchar(3) DEFAULT NULL,
  `BASE_START_CF` double DEFAULT NULL,
  `TCF_BOUND` smallint(6) DEFAULT NULL
)
```

## `stdratio`  (from stdratio.sql.zip)
```sql
CREATE TABLE `stdratio` (
`tech_group_id` int NOT NULL,
  `veh_class_id` int NOT NULL,
  `model_year` int NOT NULL,
  `pol_id` int NOT NULL,
  `stdratio` double NOT NULL,
  PRIMARY KEY (`veh_class_id`,`model_year`,`pol_id`,`tech_group_id`)
)
```

## `sulfur_content`  (from sulfur_content.sql.zip)
```sql
CREATE TABLE `sulfur_content` (
`CY_sulfur` varchar(7) DEFAULT NULL,
  `fcf_area` varchar(20) DEFAULT NULL,
  `sulfur_ppm` double DEFAULT NULL
)
```

## `survival_rates`  (from survival_rates.sql.zip)
```sql
CREATE TABLE `survival_rates` (
`gai` int DEFAULT NULL,
  `veh_class_id` int DEFAULT NULL,
  `fuel_id` int DEFAULT NULL,
  `vcc` int DEFAULT NULL,
  `age` int DEFAULT NULL,
  `survival_rate_normal` double DEFAULT NULL,
  `ef2011_veh_tech` varchar(45) DEFAULT NULL,
  `basis` varchar(255) DEFAULT NULL,
  KEY `1` (`gai`,`vcc`,`age`)
)
```

## `t6_t7_cng_er`  (from t6_t7_cng_er.sql.zip)
```sql
CREATE TABLE `t6_t7_cng_er` (
`vehicle_rank` varchar(4) NOT NULL,
  `co2_2010` double DEFAULT NULL,
  `nox_2010` double DEFAULT NULL,
  `hc_2010` double DEFAULT NULL,
  `co_2010` double DEFAULT NULL,
  `pm_2010` double DEFAULT NULL,
  `co2_low` double DEFAULT NULL,
  `nox_low` double DEFAULT NULL,
  `hc_low` double DEFAULT NULL,
  `co_low` double DEFAULT NULL,
  `pm_low` double DEFAULT NULL,
  PRIMARY KEY (`vehicle_rank`)
)
```

## `t6_t7_cng_scf`  (from t6_t7_cng_scf.sql.zip)
```sql
CREATE TABLE `t6_t7_cng_scf` (
`vehicle_rank` varchar(4) NOT NULL,
  `speed_bin` int NOT NULL,
  `veh_category_id` tinyint unsigned NOT NULL,
  `veh_vocation` varchar(20) DEFAULT NULL,
  `co2_2010` double DEFAULT NULL,
  `nox_2010` double DEFAULT NULL,
  `hc_2010` double DEFAULT NULL,
  `co_2010` double DEFAULT NULL,
  `pm_2010` double DEFAULT NULL,
  `co2_low` double DEFAULT NULL,
  `nox_low` double DEFAULT NULL,
  `hc_low` double DEFAULT NULL,
  `co_low` double DEFAULT NULL,
  `pm_low` double DEFAULT NULL,
  PRIMARY KEY (`vehicle_rank`,`speed_bin`,`veh_category_id`)
)
```

## `t6_temp_table`  (from hd_start_emission_factor.sql.zip)
```sql
CREATE TABLE `t6_temp_table` (
`veh_class_er` varchar(2) CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci NOT NULL,
  `model_year` int NOT NULL,
  `time_off` int NOT NULL,
  `nox_hd_strex` double DEFAULT NULL
)
```

## `tcf_coef`  (from tcf_coef.sql.zip)
```sql
CREATE TABLE `tcf_coef` (
`Tech_Group_ID` smallint(6) DEFAULT NULL,
  `Pol_ID` smallint(6) DEFAULT NULL,
  `Mode_ID` smallint(6) DEFAULT NULL,
  `A` double DEFAULT NULL,
  `B` double DEFAULT NULL,
  `C` double DEFAULT NULL,
  KEY `idx_tcf_coef` (`Tech_Group_ID`,`Pol_ID`,`Mode_ID`)
)
```

## `temp_rhum`  (from temp_rhum.sql.zip)
```sql
CREATE TABLE `temp_rhum` (
`hour` tinyint(3) NOT NULL,
  `month` tinyint(3) NOT NULL,
  `gai` tinyint(3) NOT NULL,
  `temperature` double DEFAULT NULL,
  `rhum` double DEFAULT NULL,
  PRIMARY KEY (`gai`,`month`,`hour`)
)
```

## `time_off_freq`  (from time_off_freq.sql.zip)
```sql
CREATE TABLE `time_off_freq` (
`veh_class_id` smallint NOT NULL,
  `fuel_id` tinyint NOT NULL,
  `hour` int NOT NULL,
  `time_off_id` tinyint NOT NULL,
  `time_off_freq` double DEFAULT NULL,
  `time_off` int DEFAULT NULL,
  PRIMARY KEY (`veh_class_id`,`fuel_id`,`hour`,`time_off_id`)
)
```

## `time_on_freq`  (from time_on_freq.sql.zip)
```sql
CREATE TABLE `time_on_freq` (
`time_on_id` int NOT NULL,
  `time_on` int DEFAULT NULL,
  `hour` int NOT NULL,
  `vcc` int NOT NULL,
  `veh_class_id` int DEFAULT NULL,
  `fuel_id` double DEFAULT NULL,
  `time_on_freq` double DEFAULT NULL,
  PRIMARY KEY (`vcc`,`hour`,`time_on_id`)
)
```

## `time_on_idle_freq`  (from time_on_idle_freq.sql.zip)
```sql
CREATE TABLE `time_on_idle_freq` (
`hour` int NOT NULL,
  `veh_class_id` int DEFAULT NULL,
  `fuel_id` int DEFAULT NULL,
  `vcc` int NOT NULL,
  `time_idle` int NOT NULL,
  `time_on_idle_freq` double DEFAULT NULL,
  `idle_time` double DEFAULT NULL,
  PRIMARY KEY (`vcc`,`hour`,`time_idle`)
)
```

## `ubus_activity_ict`  (from ubus_activity_ict.sql.zip)
```sql
CREATE TABLE `ubus_activity_ict` (
`cal_year` bigint NOT NULL,
  `gai` bigint NOT NULL,
  `fuel_type` varchar(25) NOT NULL,
  `rank_ubus` varchar(25) NOT NULL,
  `act_veh_type` varchar(25) NOT NULL DEFAULT '',
  `model_year` bigint NOT NULL,
  `pop` double DEFAULT NULL,
  `vmt` double DEFAULT NULL,
  PRIMARY KEY (`cal_year`,`gai`,`fuel_type`,`rank_ubus`,`act_veh_type`,`model_year`)
)
```

## `ubus_er_hd`  (from ubus_er_hd.sql.zip)
```sql
CREATE TABLE `ubus_er_hd` (
`rank_ubus` varchar(5) NOT NULL,
  `fuel_type_er_heavy` varchar(12) NOT NULL,
  `model_year_group` varchar(12) NOT NULL,
  `hc_zm` double DEFAULT NULL,
  `co_zm` double DEFAULT NULL,
  `nox_zm` double DEFAULT NULL,
  `pm_zm` double DEFAULT NULL,
  `co2_zm` double DEFAULT NULL,
  PRIMARY KEY (`rank_ubus`,`fuel_type_er_heavy`,`model_year_group`)
)
```

## `ubus_fuel_type`  (from ubus_fuel_type.sql.zip)
```sql
CREATE TABLE `ubus_fuel_type` (
`fuel_type_id` int DEFAULT NULL,
  `fuel_type` varchar(12) DEFAULT NULL,
  `fuel_type_EMFAC2014` varchar(5) DEFAULT NULL,
  `fuel_type_ICT2017` varchar(5) DEFAULT NULL,
  `fuel_type_er_heavy` varchar(12) DEFAULT NULL,
  `fuel_type_er_light` varchar(12) DEFAULT NULL,
  `VCC` int DEFAULT NULL,
  `er_light_vcc` int DEFAULT NULL,
  KEY `idx` (`fuel_type`)
)
```

## `ubus_model_year_group`  (from ubus_model_year_group.sql.zip)
```sql
CREATE TABLE `ubus_model_year_group` (
`model_year` int(11) DEFAULT NULL,
  `fuel_type_er_heavy` varchar(12) NOT NULL,
  `model_year_group` varchar(12) NOT NULL,
  KEY `idx` (`fuel_type_er_heavy`,`model_year`)
)
```

## `ubus_scf_hd`  (from ubus_scf_hd.sql.zip)
```sql
CREATE TABLE `ubus_scf_hd` (
`fuel_type_er_heavy` varchar(12) NOT NULL,
  `model_year_group` varchar(12) NOT NULL,
  `speed_bin` int NOT NULL,
  `hc_scf` double DEFAULT NULL,
  `co_scf` double DEFAULT NULL,
  `nox_scf` double DEFAULT NULL,
  `pm_scf` double DEFAULT NULL,
  `co2_scf` double DEFAULT NULL,
  PRIMARY KEY (`fuel_type_er_heavy`,`model_year_group`,`speed_bin`),
  KEY `idx_speed_bin` (`speed_bin`)
)
```

## `veh_start`  (from veh_start.sql.zip)
```sql
CREATE TABLE `veh_start` (
`GAI` tinyint DEFAULT NULL,
  `Veh_Class_ID` tinyint DEFAULT NULL,
  `Fuel_ID` tinyint DEFAULT NULL,
  `VCC` int DEFAULT NULL,
  `Age` tinyint DEFAULT NULL,
  `Vehicle_Start` double DEFAULT NULL,
  KEY `1` (`GAI`,`VCC`,`Age`),
  KEY `VCCGAI` (`VCC`,`GAI`)
)
```

## `veh_start_adjustment`  (from veh_start_adjustment.sql.zip)
```sql
CREATE TABLE `veh_start_adjustment` (
`cyr` int NOT NULL,
  `veh_class_id` int NOT NULL,
  `adjustment_scalar` double DEFAULT NULL,
  PRIMARY KEY (`cyr`,`veh_class_id`)
)
```

## `vmt_fuel_conversion_factor_new`  (from vmt_fuel_conversion_factor_new.sql.zip)
```sql
CREATE TABLE `vmt_fuel_conversion_factor_new` (
`Veh_Class_ID` int DEFAULT NULL,
  `Age` int DEFAULT NULL,
  `Fuel_ID` int DEFAULT NULL,
  `VCC` int DEFAULT NULL,
  `Conversion_Factor` double DEFAULT NULL
)
```

## `vmt_hour_distribution`  (from vmt_hour_distribution.sql.zip)
```sql
CREATE TABLE `vmt_hour_distribution` (
`vcc` int NOT NULL,
  `hour` tinyint NOT NULL,
  `vmt_run_freq` double DEFAULT NULL,
  PRIMARY KEY (`vcc`,`hour`)
)
```

## `warranty_mileage`  (from warranty_mileage.sql.zip)
```sql
CREATE TABLE `warranty_mileage` (
`veh_category_ID` tinyint NOT NULL,
  `my_range_start` int NOT NULL,
  `my_range_end` int NOT NULL,
  `warranty_current` double DEFAULT NULL,
  `warranty_new` double DEFAULT NULL,
  `warranty_current_fed` double DEFAULT NULL,
  `warranty_new_fed` double DEFAULT NULL,
  PRIMARY KEY (`veh_category_ID`,`my_range_start`)
)
```

