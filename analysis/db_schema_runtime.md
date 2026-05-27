# EMFAC2025 Runtime-Generated Table Templates
Tables created at runtime by EMFAC code (in addition to the 197 statically-loaded tables).

Each entry shows the function that creates the table along with the literal CREATE TABLE
string fragments found in that function's code object. Table names are often interpolated
via f-strings/.format() so the literal here is a template with placeholders.

> See [`FINDINGS.md`](FINDINGS.md) for hand-written addenda. This file is
> regenerated from the bundle; do not edit by hand. The runtime tables
> here become the "scratch namespace" surface in PORT_PLAN.md §2 / §3.

---

### `acc_er_module.pyc`

#### `<module>.acc_er_pre(mySQL, myScen, cyr)`

```sql
acc_er_module.acc_er_pre
---
.emission_rate_exh
---
%s.acc_techgroup_er
---
b.speed_bin,
---

                CREATE TABLE 
---
.acc_techgroup_er AS SELECT
                a.Tech_Group_ID_new AS Tech_Group_ID,b.Model_Year,b.Veh_Class_ID,
                a.Fuel_ID,a.Pol_ID,b.Process_ID,b.Hour, 
---

                b.BER*a.Ratio AS BER
                FROM 
---
.acc_exh_new_tech_groups a
                    INNER JOIN 
---
.emission_rate_exh b
                        ON (a.Tech_Group_ID_ex = b.Tech_Group_ID)
                            AND (a.Pol_ID = b.Pol_ID)
                            AND (a.Process_ID=b.Process_ID);
---
INSERT INTO 
---
.emission_rate_exh SELECT * FROM 
---
.acc_techgroup_er;
---
```

#### `<module>.emrate_acc_er_pre(mySQL, myScen)`

```sql
acc_er_module.emrate_acc_er_pre
---

                        ALTER TABLE %s.emission_rate_exh
                        ADD INDEX `acc_er_pre_1` (`Tech_Group_ID` ASC, `Pol_ID` ASC, `Process_ID` ASC);
                        
---
%s.acc_exh_new_tech_groups
---
acc_er_pre_1
---
%s.acc_techgroup_er
---
CREATE TABLE 
---
.acc_techgroup_er AS SELECT
                    a.Tech_Group_ID_new AS Tech_Group_ID,b.Model_Year,b.Veh_Class_ID,
                    a.Fuel_ID,a.Pol_ID,b.Process_ID,b.PID, b.speed_time,
                    b.BER*a.Ratio AS BER
                    FROM 
---
.acc_exh_new_tech_groups a INNER JOIN 
---
.emission_rate_exh b
                    ON  (a.Tech_Group_ID_ex = b.Tech_Group_ID)
                    AND (a.Pol_ID = b.Pol_ID)
                    AND (a.Process_ID=b.Process_ID);
---
INSERT INTO 
---
.emission_rate_exh SELECT * FROM 
---
.acc_techgroup_er;
---
%s.emission_rate_exh
---
idx_er_ex
---
Tech_Group_ID
---
Pol_ID
---
```

### `activity_emission_calc.pyc`

#### `<module>.activity_emission_calc(mySQL, myScen, calyr)`

```sql
activity_emission_calc.activity_emission_calc
---
.activity_temp
---
 speed_bin TINYINT, 
---
 a.speed_bin,
---
 -1 AS speed_bin,
---
speed_bin,
---
CREATE TABLE 
---
.activity_temp (
        vcc SMALLINT UNSIGNED NOT NULL,
        model_year SMALLINT NOT NULL,
        hour TINYINT UNSIGNED NOT NULL,
        
---

        process_id TINYINT(3) NULL,
        activity DOUBLE NOT NULL,
        INDEX idx (vcc, process_id, hour, 
---
 model_year))
---
INSERT INTO 
---
.activity_temp
        SELECT a.VCC, a.Model_Year, a.Hour,
---
 1 AS process_id, a.VMT AS activity
        FROM 
---
activity_vmt_spd
---
activity_vmt
---
 a
        
---
.activity_temp
            SELECT a.vcc, a.model_year, a.hour,
---
 2 AS process_id, a.idle_hours as activity
            FROM 
---
.activity_idle_hours a
            
---
 3 AS process_id, a.Trips AS activity
        FROM 
---
.activity_trips a
        
---
 13 AS process_id, a.VMT AS activity
        FROM 
---
.activity_vmt a
        
---
 14 AS process_id, a.VMT AS activity
        FROM 
---
```

#### `<module>.emrate_activity(mySQL, myScen)`

```sql
activity_emission_calc.emrate_activity
---
.activity_temp
---

        CREATE TABLE 
---
.activity_temp (
        vcc SMALLINT UNSIGNED NOT NULL,
        model_year YEAR NOT NULL,
        process_id TINYINT UNSIGNED NOT NULL,
        activity DOUBLE NOT NULL,
        PRIMARY KEY (vcc, process_id, model_year))
        
---
.activity_temp_hour (
        vcc SMALLINT UNSIGNED NOT NULL,
        model_year YEAR NOT NULL,
        pid TINYINT UNSIGNED NOT NULL,
        process_id TINYINT UNSIGNED NOT NULL,
        activity DOUBLE NOT NULL,
        PRIMARY KEY (vcc, process_id, model_year, pid))
        
---
INSERT INTO 
---
.activity_temp
                    SELECT a.VCC, a.Model_Year, 1 AS process_id, SUM(a.VMT) AS activity
                    FROM 
---
.activity_vmt a
                    GROUP BY a.VCC,a.Model_Year
---
.activity_temp
                    SELECT a.VCC, a.Model_Year, 3 AS process_id, SUM(a.Trips) AS activity
                    FROM 
---
.activity_trips a
                    GROUP BY a.VCC,a.Model_Year
---
.activity_temp
                        SELECT a.VCC, a.Model_Year, 2 AS process_id, SUM(a.Idle_Hours) AS activity
                        FROM 
---
.activity_idle_hours a
                        GROUP BY a.VCC,a.Model_Year
---
.activity_temp
                    SELECT a.VCC, a.Model_Year, 14 AS process_id, SUM(a.VMT) AS activity
                    FROM 
---
.activity_temp
                    SELECT a.VCC, a.Model_Year, 13 AS process_id, SUM(a.VMT) AS activity
                    FROM 
---
```

#### `<module>.emrate_activity_agg(mySQL, myScen)`

```sql
activity_emission_calc.emrate.activity_agg
---
 AND a.model_year IN (
---
, a.model_year
---
model_year YEAR(4) NOT NULL,
---
, model_year
---
.cat_ncat_split_activity
---

            CREATE TABLE 
---
.cat_ncat_split_activity
                (PRIMARY KEY (vcc, model_year, cat_id))
            SELECT a.vcc, a.model_year, b.cat_id, sum(a.frac) as frac
            FROM 
---
 a
            INNER JOIN 
---
.def_tech_group_ex b
                USING (tech_group_id)
            GROUP BY b.vcc, a.model_year, b.cat_id;
---
cat_id TINYINT(3) NOT NULL,
---
, b.cat_id
---
, cat_id
---
*b.Frac
---
 INNER JOIN 
---
.cat_ncat_split_activity b USING (vcc, model_year)
---
, 1 AS cat_id
---
.activity_agg
---
CREATE TABLE 
---
.activity_agg (
                    cal_year year(4) NOT NULL,
                    gai TINYINT(3) NOT NULL,
                    vcc SMALLINT UNSIGNED NOT NULL,
                    process_id TINYINT(3) NOT NULL,
                    
---

                    
---

                    activity DOUBLE NOT NULL,
                    PRIMARY KEY (cal_year, gai, vcc, process_id 
---
),
                    KEY (vcc))
---
INSERT INTO 
---
.activity_agg
                        SELECT a.CYr AS cal_year, a.GAI AS gai, a.VCC, 1 AS process_id 
---
 , SUM(a.VMT 
---
) AS activity
                        FROM 
---
.activity_vmt a 
---

                        WHERE a.vcc NOT IN (15100, 25100, 25200, 25300)
                        GROUP BY a.CYr,a.GAI,a.VCC 
---
;
                        
---
.activity_agg
                        SELECT a.CYr AS cal_year, a.GAI AS gai, a.VCC, 3 AS process_id 
---
 , SUM(a.Trips 
---
.activity_trips a 
---

                INSERT INTO 
---
.activity_agg
                SELECT a.cyr AS cal_year, a.gai AS gai, a.vcc, 2 AS process_id
                    
---
,
                    SUM(a.idle_hours 
---
) AS activity
                FROM 
---
.activity_idle_hours a 
---

                GROUP BY a.cyr, a.gai, a.vcc 
---

                
---
.activity_agg
                        SELECT a.CYr AS cal_year, a.GAI AS gai, a.VCC, 14 AS process_id 
---
, SUM(a.VMT 
---

                        
---
.activity_agg
                        SELECT a.CYr AS cal_year, a.GAI AS gai, a.VCC, 13 AS process_id 
---
.activity_agg
                SELECT a.cyr AS cal_year, a.gai, a.vcc, 1 AS process_id 
---
,
                SUM(a.gvmt + a.evmt) AS activity FROM 
---
.phev_vmt a
                WHERE a.cyr IN (
---
) AND a.gai IN (
---
) AND a.veh_class_id IN (
---
)
                
---

                GROUP BY cal_year, gai, vcc 
---
;
                
---
.activity_agg
                SELECT a.cyr AS cal_year, a.gai, a.vcc, b.process_id 
---
,
                    SUM(a.trips / ((1 - b.uf_blended) * b.blendfrac + (1 - b.uf_nonblended) * (1 - b.blendfrac))) AS activity
                FROM 
---
.phev_trips a
                INNER JOIN 
---
.phev_fuf_blendfrac3 b USING (model_year)
                INNER JOIN (
                    SELECT 3 AS process_id
                    UNION
                    SELECT 5 AS process_id
                ) b
                WHERE a.cyr IN (
---

                GROUP BY cal_year, a.gai, a.vcc, b.process_id 
---
.activity_agg
                SELECT a.cyr AS cal_year, a.gai, a.vcc, 14 AS process_id
                    
---
, SUM(a.gvmt + a.evmt) AS activity
                FROM 
---
.activity_agg
                SELECT a.cyr AS cal_year, a.gai, a.vcc, 13 AS process_id 
---
,
                    SUM(a.gvmt + a.evmt) AS activity FROM 
---
,3 AS cat_id
---
.activity_agg
                        SELECT a.CYr AS cal_year, a.GAI AS gai, a.VCC, 1 AS process_ID 
---
, SUM(a.VMT) AS activity
                        FROM 
---
.hd_activity_daily  a
                        GROUP BY a.CYr,a.GAI,a.VCC 
---

                        ON DUPLICATE KEY UPDATE activity = activity + VALUES(activity);
---
.activity_agg
                        SELECT a.cyr AS cal_year, a.gai AS gai, a.vcc, 3 AS process_id 
---
, SUM(a.pop*s.starts_per_day) AS activity
                        FROM 
---
.hd_activity_daily  a
                        INNER JOIN 
---
.def_veh_class_hd b USING (Veh_Category_ID)
                        INNER JOIN 
---
.hd_starts_per_day_vocation s ON b.veh_vocation=s.veh_vocation
                        GROUP BY a.cyr,a.gai,a.vcc 
---
.activity_agg
                            SELECT a.CYr AS cal_year, a.GAI AS gai, a.VCC, 2 AS process_ID 
---
, SUM(a.Pop*c.hr) AS activity
                            FROM (
---
.hd_activity_daily a INNER JOIN 
---
.def_veh_class_hd b USING (Veh_Category_ID))
                            INNER JOIN 
---
.hd_idle_hour c USING (Veh_Class_Idle)
                            GROUP BY a.cyr,a.gai,a.vcc 
---
.hd_t7_idle_hours
---
.hd_t7_idle_hours (INDEX (Veh_Category_ID))
                            SELECT c.CalYr AS CYr,v.GAI,d.Veh_Category_ID, v.VCC, v.Model_Year, SUM(v.pop*h.Hr_avg) As idle_hour
                            FROM 
---
.def_veh_class_hd d INNER JOIN 
---
.hd_activity_daily v USING (Veh_Category_ID)
                            INNER JOIN 
---
.def_model_year m USING (Model_Year)
                            INNER JOIN 
---
.hd_idle_hour_t7 h USING (Veh_Class_Idle,MY_Range_Idle_T7)
                            INNER JOIN 
---
.def_calyr c ON (c.CY_Range_Idle_T7=h.CY_Range_Idle_T7 AND c.CalYr=v.CYr)
                            Group by c.CalYr, v.GAI, Veh_Category_ID, VCC, Model_Year
---
, SUM(a.idle_hour) AS activity
                            FROM 
---
.hd_t7_idle_hours  a
                            GROUP BY a.cyr,a.gai,a.vcc 
---
.activity_agg
                        SELECT a.CYr AS cal_year, a.GAI AS gai, a.VCC, 14 AS process_ID  
---
.hd_activity_daily  a
                        GROUP BY a.cyr,a.gai,a.vcc 
---
.activity_agg
                        SELECT a.CYr AS cal_year, a.GAI AS gai, a.VCC, 13 AS process_ID 
---

            DELETE a.*
            FROM 
---
.activity_agg a
            INNER JOIN 
---
.def_veh_classification_code b USING (vcc)
            WHERE b.fuel_abbrev = 'BEV' AND a.process_id NOT IN (13, 14)
            
---
```

### `activity_output.pyc`

#### `<module>.create_final_activity_tables(mySQL, myScen, include_model_year)`

```sql
activity_output.create_final_activity_tables
---
.activity_template
---

        CREATE TABLE 
---
.activity_template (
            `cal_year` YEAR(4) DEFAULT NULL,
            `gai` TINYINt(4) DEFAULT NULL,
            `vcc` INT(11) DEFAULT NULL,
            `model_year` YEAR(4) DEFAULT NULL,
            `hour` TINYINt(4) DEFAULT NULL,
            `speed_bin` TINYint(4) DEFAULT NULL,
            `cat_id` TINYINt(4) DEFAULT NULL,
            `vmt` DOUBLE DEFAULT NULL,
            `population` DOUBLE DEFAULT NULL,
            `trips` DOUBLE DEFAULT NULL
        )
        
---
cal_year
---
model_year
---
speed_bin
---
.final_activity_
---

            CREATE TABLE 
---

                (PRIMARY KEY (
---
))
            SELECT 
---

            FROM 
---
.activity_template;
---
```

#### `<module>.insert_ldv_activity_output(mySQL, myScen, include_model_year)`

```sql
activity_output.insert_ldv_activity_output
---
a.model_year
---
b.cat_id
---

        INNER JOIN 
---
.cat_ncat_split_activity b
            USING (vcc, model_year)
        
---
.cat_ncat_split_activity
---

            CREATE TABLE 
---
.cat_ncat_split_activity
                (PRIMARY KEY (vcc, model_year, cat_id))
            SELECT a.vcc, a.model_year, b.cat_id, SUM(a.frac) AS frac
            FROM 
---
 a
            INNER JOIN 
---
.def_tech_group_ex b
                USING (tech_group_id)
            GROUP BY vcc, a.model_year, b.cat_id;
---

            INSERT INTO 
---
.cat_ncat_split_activity
            SELECT (vcc + 1) AS vcc, model_year, cat_id, frac
            FROM 
---
.cat_ncat_split_activity
            WHERE vcc IN (21400, 21500, 22400, 22500)
            
---
UPDATE 
---
.cat_ncat_split_activity
            SET cat_id = -1
            WHERE VCC IN (13100, 23100, 23200, 23300)
---
.cat_ncat_split_activity
            SELECT (vcc + 2000) AS vcc, model_year, -1 AS cat_id, 1.0 AS frac
            FROM 
---
.cat_ncat_split_activity
            WHERE vcc = 31025
            
---
.cat_ncat_split_activity
            SELECT (vcc + 2000) AS vcc, model_year, 1 AS cat_id, frac
            FROM 
---
.cat_ncat_split_activity
            WHERE vcc = 32025
            
---
.cat_ncat_split_activity
            SELECT (vcc + 4000) AS vcc, model_year, 1 AS cat_id, 1.0 AS frac
            FROM 
---
.cat_ncat_split_activity
            WHERE VCC IN (11100, 21100, 21200, 21300) AND model_year > 2000
            
---
.cat_ncat_split_activity
            WHERE vcc IN (31026, 31028, 21600, 21700, 21400, 21500, 21401,
                21501) AND model_year > 2000
            
---
a.hour
---
a.speed_bin
---
.activity_vmt_spd a
---
.activity_vmt a
---

    INSERT INTO 
---
.final_activity_vmt
    SELECT 
---
,
    SUM(vmt
---
 * b.frac
---
) AS vmt
    FROM 
---

        
---

    GROUP BY 
---
.final_activity_pop
    SELECT 
---
,
        SUM(total_pop 
---
) AS population
    FROM  
---
.activity_population a
        
---

    HAVING SUM(total_pop) > 0;
    
---
.final_activity_trip
    SELECT 
---
,
        SUM(trips 
---
) AS trips
    FROM 
---
.activity_trips a
        
---
;
    
---
```

#### `<module>.split_bev_fcev_activity(mySQL, vmt_table, population_table, trips_table)`

```sql
activity_output.bev_fcev_activity_split
---
.bev_activity_
---

                CREATE TABLE 
---

                LIKE 
---

                INSERT INTO 
---

                SELECT *
                FROM 
---

                WHERE MOD(vcc DIV 1000, 10) = 3 and model_year >= 2024
                
---

                DELETE FROM 
---
.fcev_activity_
---

                SELECT *
                FROM  
---

                
---

                UPDATE 
---

                SET vcc = vcc + 3000
                
---
 AS act
                INNER JOIN 
---
.bev_fcev_split AS fac
                ON act.vcc = fac.vcc_bev_reference AND act.model_year
                BETWEEN fac.my_range_start AND fac.my_range_end
                SET act.
---
 = act.
---
  * (1 - fac.fcev_frac)
                
---
.bev_fcev_split AS fac
                ON act.vcc = fac.vcc AND act.model_year
                BETWEEN fac.my_range_start AND fac.my_range_end
                SET act.
---
  * fac.fcev_frac
                
---

                    UPDATE 
---
 AS act
                    INNER JOIN 
---
.bev_fcev_split AS fac
                    ON act.vcc = fac.vcc_bev_reference AND act.model_year
                    BETWEEN fac.my_range_start AND fac.my_range_end
                    SET act.energy_cons = act.energy_cons  * (1 - fac.fcev_frac)
                    
---
.bev_fcev_split AS fac
                    ON act.vcc = fac.vcc AND act.model_year
                    BETWEEN fac.my_range_start AND fac.my_range_end
                    SET act.energy_cons = act.energy_cons  * 0
                    
---
 bev
                WHERE bev.
---
 > 0
                
---
 fcev
                WHERE fcev.
---
```

#### `<module>.generate_all_activities(mySQL, myScen, sg_use_preprocessed, sg_preprocess, include_model_year)`

```sql

    Generate all activities. Note that model_year is needed in most cases except
    for sg template generation or sg activity preprocessing
    
---
activity_output.generate_all_activities
---
_sb375
---
Use Preprocessed activity for 
---
SUM(cvmt) AS cvmt, SUM(evmt) AS evmt, SUM(energy_cons) AS energy_cons
---
SUM(cvmt + evmt)
---
.final_activity_
---

                CREATE TABLE 
---

                SELECT 
---

                FROM 
---

                WHERE gai IN (
---
) AND
                        cal_year IN (
---
)
                GROUP BY 
---

                HAVING 
---
 > 0
                
---
Generating Activity for GAI 
---
 and Calendar Year 
---
.final_activity_vmt
---
```

#### `<module>.preprocess_activity_output(mySQL, myScen, master_mySQL_info, lock, check_master)`

```sql
preprocess vmt, trip, pop tables for a given myScen for SG
---
_sb375
---

                    CREATE TABLE 
---

                    LIKE 
---
.final_activity_
---

                    
---
cal_year
---

                INSERT INTO 
---

                SELECT *
                FROM 
---

                
---
RENAME TABLE 
---
--no-data
---
--no-create-info
---
```

### `age45_plus.pyc`

#### `<module>.add_age45plus_pop(mySQL, baseyear)`

```sql

    This function adds the GAI-distributed population for
    age >45  ldv vehicles to the processed population table.
    
---
.age45plus_temp
---

    CREATE TABLE 
---
.age45plus_temp
    SELECT a.cy AS cyr, b.gai AS gai, 46 AS age, b.veh_class_id AS veh_class_id,
        1 AS fuel_id, c.vcc AS vcc, a.pop * b.percent / 100 AS total_pop
    FROM 
---
.age45plus_pop a
    CROSS JOIN 
---
.age45_gai_vehclass_dist b
    JOIN 
---
.def_veh_classification_code c
        ON b.veh_class_id = c.veh_class_id AND c.fuel_id = 1;
    
---

    INSERT INTO 
---
.computed_population_multiyear
    SELECT * FROM 
---
.age45plus_temp
    WHERE cyr > 
---
;
    
---
.baseyear_pop
    SELECT * FROM 
---
.age45plus_temp
    WHERE cyr = 
---
.historical_pop
    SELECT * FROM 
---
.age45plus_temp
    WHERE cyr < 
---
```

#### `<module>.age45plus_activity(mySQL, calyr, myScen)`

```sql
.activity_temp_age45
---

        CREATE TABLE 
---
.activity_temp_age45
        SELECT * FROM 
---
.activity_temp
        WHERE (
---
 - model_year) > 44
        
---

        DELETE FROM 
---
.activity_temp_age45_by_age
---
.activity_temp_age45_by_age
        SELECT a.vcc, 
---
 - b.age AS model_year, a.hour,
            a.process_id, a.activity * b.fraction AS activity
        FROM 
---
.activity_temp_age45 a
        CROSS JOIN 
---
.age45_age_dist b
        WHERE 
---
 - b.age > 1965
        
---

        INSERT INTO 
---
.activity_temp_age45_by_age
        SELECT a.vcc, 1965 AS model_year, a.hour,
            a.process_id, SUM(a.activity * b.fraction) AS activity
        FROM 
---
 - b.age <= 1965
        GROUP BY vcc, hour, process_id
        
---
.activity_temp_age45_final
---

            CREATE TABLE 
---
.activity_temp_age45_final
            SELECT vcc, model_year, hour, -1 AS speed_bin, process_id,
                activity
            FROM 
---
.activity_temp_age45_by_age
            WHERE process_id NOT IN (1, 14)
            
---

            INSERT INTO 
---
.activity_temp_age45_final
            SELECT a.vcc, model_year, a.hour, speed_bin, process_id,
                activity * area_speed_fraction / 100 AS activity
            FROM 
---
.activity_temp_age45_by_age a
            INNER JOIN 
---
.def_veh_classification_code b
                USING (vcc)
            INNER JOIN 
---
.computed_area_speed_frac_ld c
                USING (veh_class_id, hour)
            WHERE process_id IN (1, 14)
            
---

            RENAME TABLE 
---
.activity_temp_age45_by_age
                TO 
---
.activity_temp_age45_final
            
---
```

### `area_spd_frac.pyc`

#### `<module>.area_speed_frac_calc(mySQL, myScen, is_ld)`

```sql
get area_speed_frac
---
area_spd_frac.area_speed_frac_calc
---
veh_to_tdm before replacing H for D in some GAIs: 
---
veh_to_tdm: 
---
tdm_to_veh: 
---
tdm, vids: 
---
area_speed_frac
---
run_mpo
---
area_speed_frac_mpo
---

        SELECT speed_cyr
        FROM 
---

        WHERE gai = 
---
 AND
            speed_cyr >= 
---
 AND
            veh_type_tdm = '
---
'
        ORDER BY speed_cyr
        LIMIT 1
        
---

        SELECT period_code, speed_bin, area_speed_fraction
        FROM 
---
 AND
            speed_cyr = 
---
'
        
---
speed_cyr, tdm, period_code, speed_bin: 
---

        SELECT DISTINCT period_code
        FROM 
---
' AND
            speed_cyr = 
---

        ORDER BY period_code
        
---
tdm, hour_list: 
---
hour_c: 
---
computed_area_speed_frac_
---
veh_class_id
---
veh_category_id
---

    CREATE TABLE 
---
 (
        `
---
` TINYINT UNSIGNED NOT NULL,
        `hour` TINYINT NOT NULL,
        `speed_bin` TINYINT NOT NULL,
        `area_speed_fraction` double DEFAULT NULL,
        PRIMARY KEY (`
---
`, `hour`, `speed_bin`),
        INDEX (`
---
`, `speed_bin`),
        INDEX (`hour`),
        INDEX (`speed_bin`)
    )
    
---

    INSERT INTO 
---

        (
---
, hour, speed_bin, area_speed_fraction)
    VALUES (
---
)
    
---
```

### `calc_ammonia.pyc`

#### `<module>.calc_ammonia(mySQL, myScen, ammonia_vmt_table)`

```sql
calc_ammonia.calc_ammonia
---
process_id
---
.final_emission_summary
---
emission
---
.ammonia_emissions
---

    CREATE TABLE 
---
.ammonia_emissions
        (INDEX idx (cal_year, month, gai, pol_id))
    SELECT v.cal_year, 
---
 AS month, v.gai,
        16 AS pol_id, 1 AS process_id, 
---
,
        SUM(e.x0 * v.cvmt / 907185) AS emission
    FROM 
---
 v,
         
---
.exhaust_ber_ammonia e
    WHERE e.vcc = v.vcc AND
        e.model_year_first <= v.model_year AND
        e.model_year_last > v.model_year
    GROUP BY 
---
, cal_year, gai
    
---

    INSERT INTO 
---
.final_emission_summary
        (
---
, emission)
    SELECT 
---
, emission
    FROM 
---
.ammonia_emissions
    
---
```

### `calc_average.pyc`

#### `<module>.month_accumulate(mySQL, run_mode)`

```sql

    Computed the average correction factors of 12 months when annual average emissions are modeled.
    
---
calc_average.month_accumulate
---
Emissions
---
.computed_tcf_temp
---

            CREATE TABLE 
---
.computed_tcf_temp
                (INDEX idx(mode_id, tech_group_id, pid, pol_id))
            SELECT * FROM 
---
.computed_tcf;
            
---

            INSERT INTO 
---
.computed_tcf_temp
            SELECT * FROM 
---
.computed_rhcf_temp
---
.computed_rhcf_temp
                (INDEX idx(mode_id, tech_group_id, pid, pol_id))
            SELECT * FROM 
---
.computed_rhcf;
            
---
.computed_rhcf_temp
            SELECT * FROM 
---
.computed_accf_temp
---
.computed_accf_temp
                (INDEX idx(veh_class_id, model_year, pol_id, pid))
            SELECT * FROM 
---
.computed_accf;
            
---
.computed_accf_temp
            SELECT * FROM 
---
.computed_fcf_gas_temp
---

        CREATE TABLE 
---
.computed_fcf_gas_temp
             (INDEX (tech_group_id, pol_id))
        SELECT * FROM 
---
.computed_fcf_gas;
        
---

        INSERT INTO 
---
.computed_fcf_gas_temp
        SELECT * FROM 
---
.computed_hicf_temp
---
.computed_hicf_temp
             (INDEX (pol_id))
        SELECT * FROM 
---
.computed_hicf;
        
---
.computed_hicf_temp
        SELECT * FROM 
---
```

#### `<module>.month_average(mySQL, run_mode)`

```sql
calc_average.month_average
---
Emissions
---
.computed_tcf
---

        CREATE TABLE 
---
.computed_tcf
            (PRIMARY KEY (mode_id, tech_group_id, pid, pol_id))
        SELECT tech_group_id, pol_id, pid, mode_id, AVG(tcf) AS tcf
        FROM 
---
.computed_tcf_temp
        GROUP BY tech_group_id, mode_id, pol_id, pid;
        
---
.computed_rhcf
---
.computed_rhcf 
            (PRIMARY KEY (mode_id, tech_group_id, pid, pol_id))
        SELECT tech_group_id, pol_id, pid, mode_id, AVG(rhcf) AS rhcf
        FROM 
---
.computed_rhcf_temp
        GROUP BY tech_group_id, pol_id, pid, mode_id;
        
---
.computed_accf
---
.computed_accf
            (PRIMARY KEY (veh_class_id, model_year, pol_id, pid))
        SELECT veh_class_id, model_year, age, pol_id, pid,
            AVG(accf) AS accf, AVG(acftemp) AS acftemp
        FROM 
---
.computed_accf_temp
        GROUP BY veh_class_id, model_year, age, pol_id, pid;
        
---
.computed_fcf_gas
---

    CREATE TABLE 
---
.computed_fcf_gas
        (PRIMARY KEY (tech_group_id, pol_id))
    SELECT tech_group_id, pol_id, AVG(fuel_cf_gas) AS fuel_cf_gas
    FROM 
---
.computed_fcf_gas_temp
    GROUP BY tech_group_id, pol_id;
---
.computed_hicf
---
.computed_hicf 
        (PRIMARY KEY (pol_id))
    SELECT pol_id, AVG(high_idle_cf) AS high_idle_cf
    FROM 
---
.computed_hicf_temp
    GROUP BY pol_id;
---
```

### `calc_ber_cf.pyc`

#### `<module>.exhcf_temp(mySQL)`

```sql

    exhcf_temp() computes temperature correction factors and save in table computed_tcf
    and applies the CFs to the base emission rate table in the worker database.

    We use four different equation forms, inherited from EMFAC7G.
    1)  For catalyst equipped gasoline light-duty vehicles (LDA,LDT,MDV), except PM :
        TCF = 1 + A * (TEMP-75) + B * (TEMP-75)**2 + C * (TEMP-75)***3
    2)  For all other vehicles and all pollutants except PM, if temperature <75 F
        TCF = EXP [ A * (TEMP-75) ]
        if temperature >= 75 F
        TCF = EXP [ B * (TEMP-75) ]
    3)  For PM-Particular matter
        TCF = A + B * TEMP + C * TEMP*TEMP

    Input: EFMySQL object
    output: none
    
---
calc_ber_cf.exhcf_temp
---
.computed_tcf
---
.TG_TCF_EQN_Class
---
CREATE TABLE 
---
.TG_TCF_EQN_Class
    SELECT tg.Tech_Group_ID, tg.TG_VClass_LMDV, tg.TG_CAT, tg.TG_Fuel,
    IF((tg.TG_VClass_LMDV = 'T') And (tg.TG_CAT <>'NONE') And (tg.TG_Fuel='G'), 1, 0)
    AS TG_TCF_EQN_ID FROM 
---
.def_tech_group_ex AS tg;
---
Tech_Group_ID
---
TG_TCF_EQN_ID
---

    CREATE TABLE 
---
 (INDEX (tcf)) AS
    SELECT t.PID, t.Temperature,
        tg.Tech_Group_ID, f.Pol_ID, f.Mode_ID,
        1+f.A*(t.Temperature-75)+f.B*POWER((t.Temperature-75),2)+f.C*POWER((t.Temperature-75),3) AS TCF
    FROM 
---
.run_temp_rhum as t, 
---
.TG_TCF_EQN_Class as tg inner join 
---
.tcf_coef as f
    ON tg.Tech_Group_ID = f.Tech_Group_ID
    WHERE (tg.TG_TCF_EQN_ID = 1) and (f.Pol_ID<>6); 
---
INSERT INTO 
---
 SELECT t.PID, t.Temperature,
    tg.Tech_Group_ID, f.Pol_ID,f.Mode_ID,
    Exp(f.A*(t.Temperature-75)) AS TCF
    FROM 
---
.tcf_coef as f
    ON tg.Tech_Group_ID = f.Tech_Group_ID
    WHERE (tg.TG_TCF_EQN_ID = 0) and (t.Temperature<75) and (f.Pol_ID<>6); 
---
 SELECT t.PID, t.Temperature,
    tg.Tech_Group_ID, f.Pol_ID,f.Mode_ID,
    Exp(f.B*(t.Temperature-75)) AS TCF
    FROM 
---
.tcf_coef as f
    ON tg.Tech_Group_ID = f.Tech_Group_ID
    WHERE (tg.TG_TCF_EQN_ID = 0) and (t.Temperature>=75) and (f.Pol_ID<>6); 
---
 SELECT t.PID, t.Temperature,
    tg.Tech_Group_ID, f.Pol_ID,f.Mode_ID,
    f.A+f.B*t.Temperature+f.C*POWER(t.Temperature,2) AS TCF
    FROM 
---
.tcf_coef as f
    ON tg.Tech_Group_ID = f.Tech_Group_ID
    WHERE (f.Pol_ID=6); 
---
UPDATE %s.computed_tcf SET TCF=1 where TCF<0.00001;
---
```

#### `<module>.exhcf_rh(mySQL)`

```sql
Compute Abs humidity from temperature and relative humidity
        'The absolute humidity is derived from the relative humidity and temperature
        'based on the following equation:
        ' H = RH * (A + B * T + C * T**2 + D * T**3)
        ' where:
        ' H       = scenario humidity (grains/lb)
        ' T       = scenario temperature (deg F)


    JH: major impact on NOx. Why?
    
---
calc_ber_cf.exhcf_rh
---
.computed_rhcf
---
%s.run_abs_humidity
---
Create table 
---
.run_abs_humidity as SELECT t.PID, t.Temperature,
    If(t.Temperature>=40,t.RHum*((-0.09132)+(0.01594)*t.Temperature+(-0.00029)*pow(t.Temperature,2)
    +(0.00000437)*pow(t.Temperature,3)),t.RHum*0.36196)
    AS AHum FROM 
---
.run_temp_rhum AS t;
---
UPDATE %s.run_abs_humidity AS h SET h.AHum = 200 WHERE (((h.AHum)>200));
---
%s.computed_rhcf
---
.computed_rhcf SELECT r.PID,
    d.Tech_Group_ID, 3 as Pol_ID, d.Mode_ID,
    (1+(-0.0047)*(d.Htest-75))*(1+(d.Mclass)*(r.AHum-75))/(1+d.Mclass*(d.Htest-75)) AS RHCF
    FROM 
---
.run_abs_humidity as r, 
---
.rhcf_data_mclass_htest AS d;
---
Update %s.computed_rhcf as r SET r.RHCF = 1.0 WHERE r.RHCF<0.001;
---
```

#### `<module>.exhcf_ac(mySQL, calyr, preprocess)`

```sql

    exhcf_ac() computes air condition correction factors and save in table computed_tcf
    and applies the CFs to the base emission rate table in the run database.
    The AC correction factors are applied to HC, CO, NOx AND CO2 for vehicle
    classes 1-4 (LDA, LDT1, LDT2, MDV), gasoline fuel, and only to running exhaust.

    These factors are derived from an ARB memo dated 8/26/98.
    The basic form of the correction factor is derived as follows:
        BERadj  = (ACon) * (m * BER + C) + (1 - ACon) * BER
    where:
        ERadj  = base emission rate adjusted for A/C usage
        ACon    = air conditioning activity factor
        m       = slope of regression equation
        BER     = base emission rate
        C       = constant from regression equation

    The above equation is transformed to

        BERadj  = (BER + C2) * AC_CF
    where:
        AC_CF    = ACon * (m-1) +1
        C2      = ACon * C / AC_CF

    The A/C activity factor, ACon, is calculated as follows:

        ACon    = ACfrac * ACfunc * COMPon
    where:
        ACfrac  = Fraction of vehicles equipped with A/C units
        ACfunc  = Fraction of A/C units functional
        COMPon  = Factor representing compressor activity as a function of temperature and humidity.

     The values for ACfrac are taken from an array developed from a table provided by ARB.
     The values for ACfunc are calculated, based on vehicle age, from a table provided by ARB.
     The value of COMPon is calculated as foll
-- (truncated)
---
calc_ber_cf.exhcf_ac
---
select temperature from 
---
.run_temp_rhum
---
select rhum from 
---
%s.run_comp_on
---
Create TABLE %s.run_comp_on (`autoSeqNum` INT PRIMARY KEY AUTO_INCREMENT,
     Comp_On double DEFAULT NULL) ;
---
INSERT INTO 
---
.run_comp_on (Comp_On) VALUES (
---
%s.run_temp_rhum_compon
---
CREATE table 
---
.run_temp_rhum_compon SELECT a.PID, b.Comp_On
    FROM (
        SELECT @n:= @n + 1 as RowNumber, t.*
    from (select @n:=0) r, 
---
.run_temp_rhum as t) as a
    INNER JOIN 
---
.run_comp_on b
    ON a.RowNumber = b.autoSeqNum; 
---
%s.run_acon
---

    CREATE TABLE 
---
.run_acon
        (INDEX (veh_class_id))
    SELECT a.model_year, v.veh_class_id, a.ac_frac, b.age,
        b.ac_func, c.pid, c.comp_on, a.ac_frac * b.ac_func * c.comp_on AS acon
    FROM 
---
.ac_frac AS a
        INNER JOIN 
---
.def_veh_class_ldv as v
            USING (veh_class),
        
---
.ac_func_age_only AS b,
        
---
.run_temp_rhum_compon AS c
    WHERE a.model_year = 
---
 - b.age + 1;;
---
.computed_accf
---
.computed_accf
    SELECT a.pid, a.veh_class_id, a.model_year, a.age, a.acon, b.pol_id,
        b.ac_constant, (a.acon * (b.ac_slope - 1) + 1) AS accf,
        CAST(0 AS DOUBLE) AS acftemp
    FROM 
---
.ac_cf_data as b
    INNER JOIN 
---
.run_acon AS a
        USING (veh_class_id);
---

    UPDATE 
---
.computed_accf
    SET acftemp = acon * ac_constant / accf
    WHERE accf > 0.001;
    
---
.computed_accf
    SET accf = 1
    WHERE accf <= 0.001;
    
---
.computed_accf_preprocessed
---

                CREATE TABLE 
---
.computed_accf_preprocessed LIKE 
---
.computed_accf
                
---

            INSERT INTO 
---
.computed_accf_preprocessed
            SELECT * FROM 
---
.computed_accf
            
---
```

#### `<module>.exhcf_fuel(mySQL, gai, calyr, month)`

```sql

    exhcf_fuel() computes fuel correction factors for gas and diesel
    respectively, and save in table computed_fcf.

    Input: EFMySQL object, calendar year.
    Output: none

    Starting calendar year 2000 and later, gasoline FCFs depend on pollutant,
    tech group, and fuel regulation, and diesel FCFs depends on driving mode,
    pollutant, tech group and fuel regulation. Calendar year affects the FCF in
    terms of fuel regulations. In previous version of EMFAC, diesel FCF also
    very by region (SC+Ventura vs the rest of the state for calendar year prior
    to 1994.

    Gasoline FCF in previous version of EMFAC also vary by season, however,
    starting Calendar year 1996, the Gasoline FCF for summer fuel and winter
    fuel are the same despite the difference in RVP.

    Refer to EMFAC2007 FCF memo:
    http://www.arb.ca.gov/msei/onroad/techmemo/onroad_emissions_invntry_fuel_corr_factors.pdf

    
---
calc_ber_cf.exhcf_fuel
---
%s.computed_fcf_dsl
---
Create table 
---
.computed_fcf_dsl SELECT a.*
    FROM 
---
.fuel_cf_data_dsl a
    INNER JOIN 
---
.def_calyr y
    ON a.Dsl_Sulfur_Schedule = y.Dsl_Sulfur_Schedule
    WHERE y.CalYr = 
---
%s.computed_fcf_gas
---
.computed_fcf_gas
    SELECT a.Tech_Group_ID,a.Pol_ID,a.Fuel_CF_GAS
    FROM 
---
.fuel_cf_data_gas a
    where RFG_Phase=
---
;
    
---
%s.computed_hicf
---
.computed_hicf
    SELECT a.Season_ID,a.Pol_ID, (0.61+0.39*a.High_Idle_CF) as High_Idle_CF
    FROM 
---
.highidle_cf_data a
    INNER JOIN 
---
.def_area_season s
    ON a.Season_ID = s.Season_ID
    WHERE s.GAI=
---
 and s.month = 
---
.computed_fcf_dsl
---
```

### `calc_emissions.pyc`

#### `<module>.calc_emissions(mySQL, calyr, gai, myScen)`

```sql

    Function to calculate emissions for Burden mode
    
---
calc_emissions.calc_emissions
---
cat_id
---
, a.speed_bin
---
, speed_bin 
---
AND a.speed_bin = b.speed_bin 
---
.emission_temp
---
a.process_id
---

        CASE
            WHEN a.process_id IN (101, 104, 107) THEN 12
            WHEN a.process_id IN (102, 105, 108) THEN 5
            WHEN a.process_id IN (103, 106, 109) THEN 6
            ELSE a.process_id
        END AS process_id
        
---

        SET TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;
        START TRANSACTION;

        CREATE TABLE 
---
.emission_temp (INDEX idx (
---
))
        SELECT 
---
 AS cal_year, 
---
 AS month, 
---
 AS gai,
            a.veh_class_id, a.fuel_id, a.vcc, a.model_year, a.hour 
---
,
            
---
, a.pol_id, a.er * b.activity / 907184.74 AS emission
        FROM 
---
.emission_rate_temp a
        INNER JOIN 
---
.activity_temp b
            USING (vcc, process_id, hour, model_year 
---
)
        WHERE a.vcc NOT IN (31025, 32025, 33025, 34025, 15100, 25100, 25200, 25300) OR
              a.process_id BETWEEN 101 AND 109;

        COMMIT;
        
---
.emission_temp_age45
---

            CREATE TABLE 
---
.emission_temp_age45
            SELECT 
---
 AS gai,
                a.veh_class_id, a.fuel_id, a.vcc, a.model_year, a.hour
                
---
, a.pol_id, a.er * b.activity /
                907184.74 AS emission
            FROM 
---
.emission_rate_temp a
            INNER JOIN 
---
.activity_temp_age45_final b
                USING (vcc, model_year, hour, process_id 
---
)
            
---
UPDATE 
---
.emission_temp_age45
            SET model_year = 
---
.emission_temp_age45_final
---
.emission_temp_age45_final
            SELECT cal_year, month, gai,veh_class_id, fuel_id, vcc, model_year,
                hour 
---
, process_id, pol_id, SUM(emission) AS emission
            FROM 
---
.emission_temp_age45 a
            GROUP BY cal_year, month, gai,veh_class_id, fuel_id, vcc,
                model_year, hour 
---
,
            process_id, pol_id;
---
INSERT INTO 
---
.emission_temp
            SELECT * FROM 
---
.emission_temp_age45_final;
---

        SET TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;
        START TRANSACTION;

        INSERT INTO 
---
.emission_temp
        SELECT 
---
 AS gai,
            b.veh_class_id, 3 as fuel_id, a.vcc, a.model_year, a.hour
            
---
, b.pol_id,
            b.er * 0.5 * a.activity / 907184.74 AS emission
        FROM 
---
.activity_temp a
        INNER JOIN 
---
.def_veh_classification_code c
            ON a.vcc = c.vcc
        INNER JOIN 
---
.emission_rate_temp b
            ON b.veh_class_id = c.veh_class_id
                AND a.process_id = b.process_id
                AND a.hour = b.hour
                AND a.model_year = b.model_year
                
---

        WHERE a.vcc IN (23400, 23401, 23500, 23501) AND
        a.process_id = 14 AND b.vcc in (21401, 21501);

        COMMIT;
        
---
, b.pol_id,
            b.er * a.activity / 907184.74 AS emission
        FROM 
---
.emission_rate_temp b
            ON  b.veh_class_id = c.veh_class_id
                AND a.process_id = b.process_id
                AND a.hour = b.hour
                AND a.model_year = b.model_year
                
---

                AND b.fuel_id = 1
        WHERE a.vcc IN (23400, 23401, 23500, 23501, 23600, 23700, 33026, 33028)
            AND a.process_id = 13
            AND b.vcc IN (21401, 21501, 21600, 21700, 31026, 31028);

        COMMIT;
        
---

            ALTER TABLE 
---
.emission_temp
            ADD COLUMN `cat_id` TINYINT(3) NOT NULL DEFAULT '1' AFTER `pol_id`
            
---
fuel_id
---

            UPDATE 
---
.emission_temp
            SET cat_id = 3
            WHERE fuel_id = 2
            
---
.emission_temp
            SET cat_id = -1
            WHERE fuel_id = 3
            
---

            SET TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;
            START TRANSACTION;

            INSERT INTO 
---
.emission_temp
            SELECT a.cal_year, a.month, a.gai, a.veh_class_id, a.fuel_id,
                a.vcc, a.model_year, a.hour 
---
, a.process_id, a.pol_id,
                2 AS cat_id, a.emission * b.percent_ncat AS emission
            FROM 
---
.emission_temp a
            INNER JOIN 
---
.ncat_split b
                USING (vcc, model_year, pol_id);

            COMMIT;
            
---

            SET TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;
            START TRANSACTION;

            UPDATE 
---
.ncat_split b
                USING (vcc, model_year, pol_id)
            SET a.emission = a.emission * (1 - b.percent_ncat)
            WHERE cat_id = 1;

            COMMIT;
            
---
d.LCFS_Corr
---
, a.cat_id
---
.emission_temp
            SELECT a.cal_year, a.month, a.gai, a.veh_class_id, a.fuel_id, a.vcc,
                a.model_year, a.hour 
---
, a.process_id, 14 AS pol_id
                
---
, SUM(a.emission * b.factor * IF(a.fuel_id = 1,
                
---
, 0.090) / IF(a.pol_id = 10, 
---
, 1))
                AS emission
            FROM 
---
.co2_lcfs_corr d
                INNER JOIN (
                    
---
.emission_temp a
                    INNER JOIN 
---
.fuel_conversion_factor b
                        USING (fuel_id, pol_id)
                ) USING (cal_year)
            WHERE a.process_id < 4 AND a.pol_id IN (1, 2, 10)
            GROUP BY a.cal_year, a.month, a.gai, a.veh_class_id,
                a.fuel_id, a.vcc, a.model_year, a.hour 
---
,
                a.process_id 
---
;

            COMMIT;
            
---
, a.process_id, 5 as pol_id
                
---
, a.emission * IF(a.fuel_id = 2, 
---
,
                
---
) AS emission
            FROM 
---
.emission_temp a
            WHERE a.pol_id = 14 AND a.process_id < 4 AND a.fuel_id <> 4;

            COMMIT;
            
---
.final_emission_summary
        SELECT cal_year, month, gai, 
---
, pol_id,
            SUM(emission) AS emission
        FROM 
---
.emission_temp
        WHERE pol_id IN (
---
)
        GROUP BY cal_year, month, gai, 
---
, pol_id;

        COMMIT;
        
---
```

#### `<module>.emrate_calc_emission(mySQL, calyr, gai, myScen)`

```sql

    Function to calculate emissions for PL
    
---
calc_emissions.emrate_calc_emission
---
cat_id
---
a.process_id
---

        CASE
            WHEN a.process_id IN (101, 104, 107) THEN 12
            WHEN a.process_id IN (102, 105, 108) THEN 5
            WHEN a.process_id IN (103, 106, 109) THEN 6
            ELSE a.process_id
        END AS process_id
        
---
%s.emission_temp
---
CREATE TABLE 
---
.emission_temp (INDEX idx(
---
))
        SELECT a.cal_year, a.month, a.gai, a.veh_class_id, a.fuel_id, a.vcc,
            a.model_year, a.pid, a.speed_time, a.process_id, a.pol_id,
            (a.er * b.activity) AS emission
        FROM 
---
.emission_rate_temp a
            INNER JOIN 
---
.activity_temp b
                USING (vcc, process_id, model_year)
        WHERE a.vcc NOT IN (31025, 32025, 33025, 34025, 15100, 25100, 25200, 25300)
        
---
INSERT INTO 
---
.emission_temp
        SELECT b.cal_year, b.month, b.gai, b.veh_class_id, 3 as fuel_id, a.vcc,
            a.model_year, b.pid, b.speed_time, b.process_id, b.pol_id,
            b.er * 0.5* a.activity AS emission
        FROM 
---
.activity_temp a
        INNER JOIN 
---
.def_veh_classification_code c ON (a.vcc = c.vcc)
        INNER JOIN 
---
.emission_rate_temp b
            ON  b.veh_class_id = c.veh_class_id
                AND a.process_id = b.process_id
                AND a.model_year = b.model_year
        WHERE a.vcc IN (23400, 23401, 23500, 23501) AND
        a.process_id = 14 AND b.vcc in (21401, 21501);
        
---
.emission_temp
        SELECT b.cal_year, b.month, b.gai, b.veh_class_id, 3 as fuel_id, a.vcc,
            a.model_year, b.pid, b.speed_time, b.process_id, b.pol_id,
            b.er * a.activity AS emission
        FROM 
---
.emission_rate_temp b
            ON  b.veh_class_id = c.veh_class_id
                AND a.process_id = b.process_id
                AND a.model_year = b.model_year
        WHERE a.vcc IN (23400, 23401, 23500, 23501, 23600, 23700, 33026, 33028)
            AND a.process_id = 13
            AND b.vcc IN (21401, 21501, 21600, 21700, 31026, 31028);
        
---
.emission_temp
        SELECT a.cal_year, a.month, a.gai, a.veh_class_id, a.fuel_id, a.vcc,
            a.model_year, 0 AS pid, a.speed_time, 
---
, a.pol_id,
            SUM(a.er * b.activity) AS emission
        FROM 
---
.activity_temp_hour b
                USING (vcc, process_id, model_year, pid)
        WHERE a.process_id BETWEEN 101 AND 109
        GROUP BY a.cal_year, a.month, a.gai, a.veh_class_id, a.fuel_id, a.vcc,
            a.model_year, a.speed_time, process_id, a.pol_id;
        
---
ALTER TABLE 
---
.emission_temp
            ADD COLUMN `cat_id` TINYINT(3) NOT NULL AFTER `pol_id`
---
.emission_temp
---
UPDATE 
---
.emission_temp
            SET cat_id = IF(fuel_id = 2, 3, IF(fuel_id = 3, -1, 1))
---
.emission_temp
            SELECT a.cal_year, a.month, a.gai, a.veh_class_id, a.fuel_id,
                a.vcc, a.model_year, a.pid , a.speed_time , a.process_id,
                a.pol_id, 2 AS cat_id, a.emission * b.percent_ncat AS emission
            FROM 
---
.emission_temp a
                INNER JOIN 
---
.ncat_split b
                    USING (vcc, model_year, pol_id)
---
.emission_temp a
            INNER JOIN 
---
.ncat_split b
                USING (vcc,model_year,pol_ID)
            SET a.emission = a.emission * (1 - b.percent_ncat)
            WHERE cat_id = 1;
---
, a.cat_id
---
d.LCFS_Corr
---
.emission_temp
            SELECT a.cal_year, a.month, a.gai, a.veh_class_id, a.fuel_id,
                a.vcc, a.model_year, a.pid, a.speed_time , a.process_id, 14 AS
                pol_id 
---
, SUM((1 / 907184.74) * a.emission * b.factor
                * IF(a.fuel_id = 1, 
---
, 90) / IF(a.pol_ID =
                10, 
---
, 1)) AS emission
            FROM 
---
.co2_lcfs_corr d
            INNER JOIN (
                
---
.fuel_conversion_factor b USING (fuel_id, pol_id)
            ) USING (cal_year)
            WHERE a.process_id < 4 AND a.pol_id IN (1, 2, 10) AND a.fuel_id <> 4
            GROUP BY a.cal_year, a.month, a.gai, a.veh_class_id,
                a.fuel_id, a.vcc, a.model_year, a.pid,
                a.speed_time, a.process_id 
---
.emission_temp
            SELECT a.cal_year, a.month, a.gai, a.veh_class_id, a.fuel_id,
                a.vcc, a.model_year, a.pid, a.speed_time, a.process_id, 5 AS
                pol_Id 
---
, a.emission * IF(a.fuel_id = 2,
                
---
) AS emission
            FROM 
---
.emission_temp a
            WHERE a.pol_id = 14 AND a.process_id < 4 AND a.fuel_id <> 4
---
.er_emission
        SELECT a.cal_year, a.month, a.gai, a.vcc, a.model_year, a.PID,
            a.speed_time, a.process_id, a.pol_id 
---
,
            a.emission AS emission
        FROM 
---
.emission_temp a
        WHERE a.pol_id IN (
---
```

### `calc_emissions_hd.pyc`

#### `<module>.hd_activity_hr_spd(mySQL, myScen, cyr, gai, veh_list, my_sql)`

```sql
calc_emissions_hd.hd_activity_hr_spd
---
.hd_activity_hr
---

        CREATE TABLE 
---
.hd_activity_hr
        SELECT a.veh_category_id, a.model_year, a.vcc, v.hour, a.pop
            * s.starts_per_day * f.start_freq / 100 AS starts, a.vmt
            * IF(v.vmt_run_freq = 0,
                 
---
,
                 v.vmt_run_freq)
            / 100 AS vmt, a.pm_control
        FROM 
---
.vmt_hour_distribution v
        INNER JOIN 
---
.hd_activity_selected a
            USING (vcc)
        INNER JOIN 
---
.def_veh_class_hd d
            USING (veh_category_id)
        LEFT JOIN 
---
.hd_starts_per_day_vocation s
            ON d.veh_vocation = s.veh_vocation
        LEFT JOIN 
---
.hd_start_hour_freq f
            ON f.veh_vocation = d.veh_vocation AND f.hour = v.hour
        
---
veh_category_id
---
.hd_activity_hr_spd
---

                CREATE TABLE 
---
.hd_activity_hr_spd
                SELECT a.veh_category_id, a.model_year,a.vcc, a.hour,
                    b.speed_bin, a.vmt * b.area_speed_fraction / 100 AS vmt,
                    a.pm_control
                FROM  
---
.hd_activity_hr a
                INNER JOIN 
---
.computed_area_speed_frac_hd b
                    USING (veh_category_id, hour)
                
---
.hd_activity_hr_spd
                SELECT a.veh_category_id, a.model_year, a.vcc, a.hour,
                    b.speed_bin, a.vmt * b.area_speed_fraction / 100 AS vmt,
                    a.pm_control
                FROM  
---
.def_veh_class_hd d
                    USING (veh_category_id)
                INNER JOIN 
---
.hd_area_speed_frac b
                    ON (d.veh_vocation = b.veh_vocation AND a.hour = b.hour)
                
---
CREATE TABLE 
---
.hd_activity_hr_spd 
---
INSERT INTO 
---

            
---

            SELECT veh_category_id, model_year, vcc, hour, 20 AS speed_bin,
                vmt, pm_control
            FROM 
---
.hd_activity_hr
            WHERE veh_category_id = 36;
            
---
.ng_activity_hr
---

            CREATE TABLE 
---
.ng_activity_hr
            SELECT
                a.vcc, a.vcc_dsl_reference, a.veh_category_id, a.model_year,
                v.hour, a.pop
                * IF(v.vmt_run_freq = 0,
                     
---
,
                     v.vmt_run_freq) / 100 AS pop, a.vmt
                * IF(v.vmt_run_freq = 0,
                     
---
,
                     v.vmt_run_freq) / 100 AS vmt
            FROM 
---
.ng_activity_selected a
            INNER JOIN 
---
.vmt_hour_distribution v
                ON a.vcc_dsl_reference=v.vcc;
            
---
.ng_activity_hr_spd
---

                        CREATE TABLE 
---
.ng_activity_hr_spd
                        SELECT
                            a.vcc, a.veh_category_id, a.model_year, a.hour,
                            b.speed_bin, a.vmt * b.area_speed_fraction / 100 AS vmt
                        FROM  
---
.ng_activity_hr a
                        INNER JOIN 
---
.def_veh_class_hd c
                            ON a.vcc_dsl_reference=c.vcc
                        INNER JOIN 
---
.computed_area_speed_frac_hd b
                            ON a.veh_category_id = b.veh_category_id AND a.hour = b.hour
                        
---

                    CREATE TABLE 
---
.ng_activity_hr_spd
                    SELECT
                        a.vcc,a.veh_category_id,a.model_year, a.hour,
                        b.speed_bin, a.vmt * b.area_speed_fraction / 100 AS vmt
                    FROM 
---
.ng_activity_hr a
                    INNER JOIN 
---
.def_veh_class_hd d
                        USING (veh_category_id)
                    INNER JOIN 
---
.hd_area_speed_frac b
                        ON d.veh_vocation = b.veh_vocation AND a.hour = b.hour;
                    
---
%s.ng_swcv_activity_hr
---
.ng_swcv_activity_hr
            SELECT
                a.veh_category_id,a.model_year, v.hour,
                a.pop
                * IF(v.vmt_run_freq = 0,
                     
---
,
                     v.vmt_run_freq) / 100 AS pop,
                a.vmt
                * IF(v.vmt_run_freq = 0,
                     
---
.ng_swcv_activity_selected a,
                
---
.vmt_hour_distribution v
            WHERE v.vcc = 22714;
            
---
model_year
---
%s.ng_swcv_activity_hr_spd
---
.ng_swcv_activity_hr_spd
                    SELECT
                        a.veh_category_id,a.model_year, a.hour, b.speed_bin,
                        a.vmt*b.area_speed_fraction/100 AS vmt
                    FROM  
---
.ng_swcv_activity_hr a
                    INNER JOIN 
---
.computed_area_speed_frac_hd b
                        USING (hour)
                    WHERE b.veh_category_id = 48;
                    
---
.hd_area_speed_frac b
                        USING (veh_vocation, hour)
                    WHERE d.veh_category_id = 48;
                    
---
.ng_swcv_activity_hr_spd
---
```

#### `<module>.hd_runex_ei(mySQL, by_speed)`

```sql
calc_emissions_hd.hd_runex_ei
---
%s.hd_runex_ei_temp1
---
%s.hd_runex_ei_temp2
---
%s.hd_ei_temp
---
, speed_bin
---
, a.speed_bin
---
AND a.speed_bin = e.speed_bin
---
.hd_activity_hr_spd
---
.hd_activity_hr
---

            CREATE TABLE 
---
.hd_runex_ei_temp1
            SELECT a.Veh_Category_ID, a.Model_Year,
            a.vcc, a.Hour
---
,
            a.PM_Control, a.VMT AS vmt,
            if(b.fuel_id = 2, a.VMT*e.HC * IF(a.pm_control=0.15, 0.15, 1), 0) as HC,
            if(b.fuel_id = 2, a.VMT*e.CO * IF(a.pm_control=0.15, 0.15, 1), 0) as CO,
            if(fuel_id = 2, a.VMT*e.Nox, 0) as NOx,
            if (fuel_id = 2, a.VMT*e.PM*a.pm_control,0) as PM,
            if(fuel_id = 2, a.VMT*e.CO2* IF(a.pm_control=0.15, 1.02, 1), 0) as CO2
            FROM 
---
 as a
            INNER JOIN 
---
.def_veh_classification_code b USING(vcc)
            INNER JOIN 
---
.hd_running_er e ON
                (a.Veh_Category_ID = e.Veh_Category_ID
                AND a.Model_Year = e.Model_year
                AND a.Hour = e.hour 
---
);
          
---
.hd_running_er
---
ALTER TABLE %s.`hd_runex_ei_temp1`
                CHANGE COLUMN `speed_bin` `speed_bin` INT(11) NULL DEFAULT '0' ;
                
---
.hd_runex_ei_temp2
            SELECT a.Veh_Category_ID, a.VCC, a.Model_Year, 1 as Process_ID,a.Hour 
---
,
            sum(HC)/907184.74 as HC,
            sum(CO)/907184.74 as CO,
            sum(NOx)/907184.74 as NOx,
            sum(PM)/907184.74 as PM,
            sum(CO2)/907184.74 as CO2
            FROM 
---
.hd_runex_ei_temp1 as a
            GROUP BY a.Veh_Category_ID,a.VCC,a.Model_Year,Process_ID,a.Hour 
---
;
          
---

    CREATE TABLE 
---
.hd_ei_temp
    SELECT a.veh_category_id, a.vcc, a.model_year, process_id, a.hour 
---
,
        1 AS pol_id, a.hc AS emission
    FROM 
---
.hd_runex_ei_temp2 AS a;
    
---

            INSERT INTO 
---
.hd_ei_temp
            SELECT a.Veh_Category_ID, a.VCC, a.Model_Year, Process_ID,a.Hour 
---
,
            2 as Pol_ID, a.CO as Emission
            FROM 
---
.hd_runex_ei_temp2 as a;
        
---
,
            3 as Pol_ID, a.NOx as Emission
            FROM 
---
,
            6 as Pol_ID, a.PM as Emission
            FROM 
---
,
            10 as Pol_ID, a.CO2 as Emission
            FROM 
---
```

#### `<module>.hd_idlex_ei(mySQL, by_speed, cyr, myScen, gai)`

```sql
calc_emissions_hd.hd_idlex_ei
---
%s.hd_idlex_ei_temp1
---
%s.hd_idlex_ei_temp2
---

        CREATE TABLE 
---
.hd_idlex_ei_temp1
        select d.Veh_Category_ID, v.vcc, e.Model_Year,
        if(b.fuel_id = 2,
            sum(HC*hr*v.pop/907184.74 *IF(v.pm_control=0.15, 0.15, 1)),0) as HC,
        if(b.fuel_id = 2,
            sum(CO*hr*v.pop/907184.74 *IF(v.pm_control=0.15, 0.15, 1)),0) as CO,
        if(b.fuel_id = 2,
            sum(NOx*hr*v.pop/907184.74),0) as NOx,
        if(b.fuel_id =2,
            sum(PM*hr*v.pop/907184.74 *pm_control), 0) as PM,
        if(b.fuel_id = 2,
            sum(CO2*hr*v.pop/907184.74 *IF(v.pm_control=0.15,1.02,1)),0) as CO2
        FROM 
---
.hd_idle_er e
        INNER JOIN 
---
.def_veh_class_hd d USING (Veh_Class_ER)
        INNER JOIN 
---
.hd_idle_hour h USING (Veh_Class_Idle)
        INNER JOIN 
---
.hd_activity_selected v
            ON (d.Veh_Category_ID = v.Veh_Category_ID AND e.Model_Year = v.Model_year)
        INNER JOIN 
---
.def_veh_classification_code b ON (v.vcc = b.vcc)
        Group by Veh_Category_ID, vcc, Model_Year;
        
---

            Insert into 
---
.hd_idlex_ei_temp1
            select d.Veh_Category_ID, v.vcc, e.Model_Year,
            if(b.fuel_id = 2,
                sum(HC*Hr_Avg*v.pop/907184.74*IF(v.pm_control=0.15, 0.15, 1)),0) as HC,
            if(b.fuel_id = 2,
                sum(CO*Hr_Avg*v.pop/907184.74 *IF(v.pm_control=0.15, 0.15, 1)), 0) as CO,
            if(b.fuel_id =2,
                sum(NOx*Hr_Avg*v.pop/907184.74),0) as NOx,
            if(b.fuel_id = 2,
                sum(PM* Hr_Avg*v.pop/907184.74 *pm_control),0) as PM,
            if(b.fuel_id = 2,
                sum(CO2*Hr_Avg*v.pop/907184.74 *IF(v.pm_control=0.15, 1.02, 1)),0) as CO2
            FROM 
---
.hd_idle_er e
            INNER JOIN 
---
.def_veh_class_hd d USING (Veh_Class_ER)
            INNER JOIN 
---
.hd_activity_selected v
            ON (d.Veh_Category_ID = v.Veh_Category_ID AND e.Model_Year = v.Model_Year)
            INNER JOIN 
---
.def_veh_classification_code b ON (v.vcc = b.vcc)
            INNER JOIN 
---
.def_model_year m ON (e.Model_Year = m.Model_Year)
            INNER JOIN 
---
.hd_idle_hour_t7 h USING (Veh_Class_Idle,MY_Range_Idle_T7)
            INNER JOIN 
---
.def_calyr c USING (CY_Range_Idle_T7)
            WHERE c.Calyr = 
---

            Group by Veh_Category_ID, vcc, Model_Year;
          
---
%s.sleeper_pop
---

            CREATE TABLE 
---
.sleeper_pop
            SELECT v.Veh_Category_ID,v.Model_Year,
            v.Pop *s.Sleeper*s.Sleeper_compliance as aps_pop, PM_Control
            FROM 
---
.hd_activity_selected v
            INNER JOIN 
---
.def_veh_class_hd d USING (Veh_Category_ID)
            INNER JOIN 
---
.hd_t7_sleeper s USING (Veh_Class_Idle)
            WHERE s.CY_Range_Idle_T7_Sleeper = '2008+';
            
---
%s.aps_ei
---
.aps_ei
            select v.Veh_Category_ID, v.Model_Year,
            sum(HC*6*v.aps_pop/907184.74 *IF(v.pm_control=0.15, 0.15, 1)) as HC,
            sum(CO*6*v.aps_pop/907184.74 *IF(v.pm_control=0.15, 0.15, 1)) as CO,
            sum(NOx*6*v.aps_pop/907184.74) as NOx,
            sum(PM* 6*v.aps_pop/907184.74 *pm_control) as PM,
            sum(CO2*6*v.aps_pop/907184.74*IF(v.pm_control=0.15, 1.02, 1)) as CO2
            FROM 
---
.sleeper_pop v
            INNER JOIN 
---
.def_model_year m USING (Model_Year)
            INNER JOIN 
---
.hd_idle_aps_emission_factor e USING (MY_Range_Idle_Aps)
            WHERE m.MY_Range_Idle_T7 = 'pre 2008'
            Group by Veh_Category_ID, Model_Year;
            
---
.hd_idlex_ei_temp1
---
Veh_Category_ID
---
Model_Year
---

            UPDATE 
---
.hd_idlex_ei_temp1 a
            INNER JOIN 
---
.aps_ei b USING  (Veh_Category_ID, Model_Year)
            INNER JOIN 
---
.def_veh_classification_code c ON (a.vcc = c.vcc)
            SET a.HC=a.HC+b.HC, a.CO=a.CO+b.CO, a.NOx=a.NOx+b.NOx,a.PM=a.PM+b.PM,a.CO2=a.CO2+b.CO2
            WHERE c.fuel_ID = 2;
            
---
, -1 AS Speed_Bin
---
.hd_idlex_ei_temp2
        SELECT a.veh_category_id, a.vcc, a.model_year, 2 as process_id, t.hour,
        HC*fraction as HC,
        CO*fraction as CO,
        NOx*fraction as NOx,
        PM*fraction as PM,
        CO2*fraction as CO2
        FROM 
---
.hd_idlex_ei_temp1 a
        INNER JOIN 
---
.def_veh_classification_code b USING (vcc)
        INNER JOIN 
---
.hd_idle_temporal t ON (b.hd_veh_class_idle = t.veh_class_idle);
        
---

            INSERT INTO 
---
.hd_ei_temp
            SELECT a.Veh_Category_ID, a.VCC, a.Model_Year, Process_ID,a.Hour 
---
,
            1 as Pol_ID, a.HC as Emission
            FROM 
---
.hd_idlex_ei_temp2 as a;
        
---
,
            2 as Pol_ID, a.CO as Emission
            FROM 
---
,
            3 as Pol_ID, a.NOx as Emission
            FROM 
---
. hd_idlex_ei_temp2 as a;
        
---
,
            6 as Pol_ID, a.PM as Emission
            FROM 
---
,
            10 as Pol_ID, a.CO2 as Emission
            FROM 
---
```

#### `<module>.insert_result(mySQL, myScen, cyr, gai, output_table)`

```sql
calc_emissions_hd.insert_result
---
, speed_bin
---
,cat_id
---
, IF (MOD(vcc DIV 1000, 10) = 2, 3, -1) AS cat_id
---
%s.hd_ei_temp
---
Pol_ID
---
Process_ID
---
frac_elec_acf
---
reduction_acf_adj
---
frac_elec_acfpublic_act_100ze
---
reduction_act_adj
---
frac_elec_acfpublic_only
---
reduction
---
frac_elec
---
phase3_ze_frac
---
phase3_ze_frac_off
---
.firstsold_temp
---
CREATE TABLE 
---
.firstsold_temp
        (INDEX idx(VCC, Model_Year))
        SELECT DISTINCT a.VCC, a.Model_Year,
            (f.Frac_FirstSold - d.
---
*f.Frac_FirstSold)/
            (f.Frac_FirstSold - d.
---
*f.Frac_FirstSold +
            (1-f.Frac_FirstSold)*(1-g.
---
)) AS frac_firstsold_ACT_adjusted
        FROM 
---
.hd_ei_temp a
        INNER JOIN 
---
.def_veh_classification_code b USING (VCC)
        INNER JOIN 
---
.ca_cert_fractions f
            ON (b.hd_firstsold_class = f.hd_firstsold_class
            AND (
---
 - cast(a.model_year AS signed)) = f.Age)
        INNER JOIN 
---
.elec_heavy_duty_truck_frac d
            ON (a.vcc = d.vcc_ice_reference) AND a.model_year
            BETWEEN d.MY_Range_Start AND d.MY_Range_End
        INNER JOIN 
---
.hd_phase3 g
            ON (b.veh_category_id = g.veh_category_id) AND
            (a.model_year = g.model_year)

        
---
.hd_ei_temp
---
UPDATE 
---
 c
            ON (b.hd_firstsold_class = c.hd_firstsold_class
            AND a.model_year = c.model_year)
        INNER JOIN 
---
.firstsold_temp d
            ON (a.vcc = d.vcc AND a.model_year = d.model_year)
        SET a.Emission=d.frac_firstsold_ACT_adjusted*a.Emission*c.
---

            + (1-d.frac_firstsold_ACT_adjusted)*a.Emission*c.reduction
        where Process_ID<=4 and a.Pol_ID=10 and c.Fuel_ID=2
        AND b.Veh_Category_ID NOT IN (30,31,32,33,39,40) AND
        a.model_year >= 2024;
        
---
 c
            ON (c.hd_firstsold_class =
                if(a.Veh_Category_ID IN (30,31,32),'Class 4_6 Nontractor',
                if(a.Veh_Category_ID = 33,'Class 7 Tractor',
                if(a.Veh_Category_id IN (39,40),'Class 8 Tractor',b.hd_firstsold_class
                )))
            AND a.model_year = c.model_year)
        SET a.Emission= a.Emission*c.reduction
        where Process_ID<=4 and a.Pol_ID=10 and c.Fuel_ID=2
        AND (b.Veh_Category_ID IN (30,31,32,33,39,40)
        OR a.model_year < 2024);
        
---
 c
            ON (c.hd_firstsold_class =
                if(a.Veh_Category_ID IN (30,31,32),'Class 4_6 Nontractor',
                if(a.Veh_Category_ID = 33,'Class 7 Tractor',
                if(a.Veh_Category_id IN (39,40),'Class 8 Tractor',b.hd_firstsold_class
                )))
            AND a.model_year = c.model_year)
        SET a.Emission= a.Emission*c.reduction
        where Process_ID<=4 and a.Pol_ID=10 and c.Fuel_ID=2
        ;
---

            INSERT INTO 
---
.hd_ei_temp
            SELECT Veh_Category_ID, VCC,Model_Year, a.Process_ID,  Hour 
---
,
            12 as Pol_ID,
            a.Emission*f.PM10 as Emission
            FROM 
---
.hd_ei_temp a
            INNER JOIN 
---
.pm_frac f ON (a.Process_ID = f.Process_ID)
            WHERE a.Pol_ID=6 and f.CAT_NCAT = 'DSL';
            
---
,
            13 as Pol_ID,
            a.Emission*f.PM2_5 as Emission
            FROM 
---
.cy_gai_ei_summary
---

    CREATE TABLE 
---
.cy_gai_ei_summary
    SELECT 
---
, pol_id, SUM(Emission) AS emission
    FROM 
---
.hd_ei_temp a
    GROUP BY 
---
, pol_id;
    
---
pol_id
---
.cy_gai_ei_summary
            SELECT 
---
,
            5 as Pol_ID,
            a.Emission/3.1445*s.sulfur_ppm/1000000*2 as Emission
            from 
---
.cy_gai_ei_summary a,
            
---
.sulfur_content s
            INNER JOIN 
---
.geographic_regions g ON s.fcf_area = g.FCF_area
            INNER JOIN 
---
.def_calyr y ON (s.CY_sulfur = y.Sulfur_CY)
            WHERE a.Pol_ID=10 and y.CalYr=
---
 and g.gai=
---
;
            
---
,
            8 as Pol_ID,
            a.Emission*1.4417 as Emission
            from 
---
.cy_gai_ei_summary a
            WHERE a.Pol_ID=1;
            
---
,
            9 as Pol_ID,
            a.Emission*1.2664 as Emission
            from 
---
,
            11 as Pol_ID,
            a.Emission*0.058821 as Emission
            from 
---
,
            14 as Pol_ID,
            a.Emission*0.09 as Emission
            FROM 
---
.cy_gai_ei_summary a
            WHERE a.Pol_ID=10;
            
---

            UPDATE 
---
.cy_gai_ei_summary a INNER JOIN 
---
.co2_lcfs_corr b
            SET Emission=Emission*b.LCFS_Corr
            WHERE a.Pol_ID=10 and b.Cal_Year=
---

        INSERT INTO 
---

        SELECT 
---
 AS cal_year, 
---
 AS month, 
---
 AS gai,
            
---
, pol_id, emission
        FROM 
---
.cy_gai_ei_summary
        WHERE pol_id IN (
---
)
        ON DUPLICATE KEY UPDATE emission = 
---
.emission + VALUES(emission);
        
---
```

#### `<module>.select_temp_rhum(mySQL, myGai, myMonth)`

```sql
calc_emissions_hd.select_temp_rhum
---
%s.run_temp_rhum
---

            Create Table 
---
.run_temp_rhum like 
---
.temp_rhum;
          
---

            INSERT INTO 
---
.run_temp_rhum
            SELECT d.* FROM 
---
.temp_rhum d
            WHERE d.GAI = 
---
 and d.month <= 12;
            
---
 and d.month = 
---
;
            
---
```

### `calc_emissions_hd_emrate.pyc`

#### `<module>.create_hd_activity_table(mySQL)`

```sql
calc_emissions_hd_emrate.create_hd_activity_table
---
%s.hd_activity_daily
---

            CREATE TABLE %s.hd_activity_daily (
                CYr YEAR NOT NULL,
                GAI TINYINT UNSIGNED NOT NULL,
                Veh_Category_ID TINYINT UNSIGNED NOT NULL,
                VCC INT NOT NULL,
                Model_Year YEAR NOT NULL,
                Pop double,
                VMT double
            )
            
---
```

#### `<module>.hd_runex_ei(mySQL, scen_spd)`

```sql
calc_emissions_hd_emrate.hd_runex_ei
---
%s.hd_runex_ei_temp1
---
%s.hd_runex_ei_temp2
---
%s.hd_ei_temp
---
, Speed_Bin
---
%s.hd_activity_selected
---

            CREATE TABLE 
---
.hd_runex_ei_temp1
            SELECT a.Veh_Category_ID, a.Model_Year,
            a.vcc, e.PID
---
,
            a.PM_Control, a.VMT AS vmt,
            if(b.fuel_id = 2, a.VMT*e.HC * IF(a.pm_control=0.15, 0.15, 1), 0) as HC,
            if(b.fuel_id = 2, a.VMT*e.CO * IF(a.pm_control=0.15, 0.15, 1), 0) as CO,
            if(b.fuel_id = 2, a.VMT*e.Nox, 0) as NOx,
            if (b.fuel_id = 2, a.VMT*e.PM*a.pm_control,0) as PM,
            if(b.fuel_id = 2, a.VMT*e.CO2* IF(a.pm_control=0.15, 1.02, 1), 0) as CO2
            FROM 
---
 as a
            INNER JOIN 
---
.def_veh_classification_code b USING(vcc)
            INNER JOIN 
---
.hd_running_er e ON
                (a.Veh_Category_ID = e.Veh_Category_ID
                AND a.Model_Year = e.Model_year);
          
---
.hd_running_er
---
.hd_runex_ei_temp2
            SELECT a.Veh_Category_ID, a.VCC, a.Model_Year, 1 as Process_ID, a.PID 
---
,
            sum(HC) as HC,
            sum(CO) as CO,
            sum(NOx) as NOx,
            sum(PM) as PM,
            sum(CO2) as CO2
            FROM 
---
.hd_runex_ei_temp1 as a
            GROUP BY Veh_Category_ID, a.VCC, a.Model_Year, a.PID 
---
;
          
---

            CREATE TABLE %s.hd_ei_temp (
            `Veh_Category_ID` TINYINT(3) unsigned NOT NULL,
            `vcc` INT NOT NULL,
            `Model_Year` YEAR NOT NULL,
            `Process_ID` TINYINT NOT NULL,
            `PID` SMALLINT,
            `Speed_Bin` SMALLINT,
            `Pol_ID` TINYINT NOT NULL,
            `Emission` DOUBLE)
        
---

            INSERT INTO 
---
.hd_ei_temp
            SELECT a.Veh_Category_ID, a.VCC, a.Model_Year, Process_ID,a.PID 
---
,
            1 as Pol_ID, a.HC as Emission
            FROM 
---
.hd_runex_ei_temp2 as a;
        
---
,
            2 as Pol_ID, a.CO as Emission
            FROM 
---
,
            3 as Pol_ID, a.NOx as Emission
            FROM 
---
,
            6 as Pol_ID, a.PM as Emission
            FROM 
---
,
            10 as Pol_ID, a.CO2 as Emission
            FROM 
---
```

#### `<module>.hd_idlex_ei(mySQL, scen_spd, run_type, cyr, myScen, gai)`

```sql
calc_emissions_hd_emrate.hd_idlex_ei
---
%s.hd_idlex_ei_temp1
---
%s.hd_idlex_ei_temp2
---

        CREATE TABLE 
---
.hd_idlex_ei_temp1
        select distinct d.Veh_Category_ID, v.vcc, e.Model_Year,
        if(b.fuel_id = 2,
            sum(HC*hr*v.pop *IF(v.pm_control=0.15, 0.15, 1)),0) as HC,
        if(b.fuel_id = 2,
            sum(CO*hr*v.pop *IF(v.pm_control=0.15, 0.15, 1)),0) as CO,
        if(b.fuel_id = 2,
            sum(NOx*hr*v.pop),0) as NOx,
        if(b.fuel_id =2,
            sum(PM*hr*v.pop *pm_control), 0) as PM,
        if(b.fuel_id = 2,
            sum(CO2*hr*v.pop *IF(v.pm_control=0.15,1.02,1)),0) as CO2
        FROM 
---
.hd_idle_er e
        INNER JOIN 
---
.def_veh_class_hd d USING (Veh_Class_ER)
        INNER JOIN 
---
.hd_idle_hour h USING (Veh_Class_Idle)
        INNER JOIN 
---
.hd_activity_selected v USING (Veh_Category_ID,Model_Year)
        INNER JOIN 
---
.def_veh_classification_code b ON (v.vcc = b.vcc)
        Group by Veh_Category_ID, vcc, Model_Year;
          
---

            Insert into 
---
.hd_idlex_ei_temp1
            select d.Veh_Category_ID, v.vcc, e.Model_Year,
            if(b.fuel_id = 2,
                sum(HC*Hr_Avg*v.pop
                *IF(v.pm_control=0.15, 0.15, 1)),0) as HC,
            if(b.fuel_id = 2,
                sum(CO*Hr_Avg*v.pop
                *IF(v.pm_control=0.15, 0.15, 1)), 0) as CO,
            if(b.fuel_id =2,
                sum(NOx*Hr_Avg*v.pop),0) as NOx,
            if(b.fuel_id = 2,
                sum(PM* Hr_Avg*v.pop *pm_control),0) as PM,
            if(b.fuel_id = 2,
                sum(CO2*Hr_Avg*v.pop
                *IF(v.pm_control=0.15, 1.02, 1)),0) as CO2
            FROM 
---
.hd_idle_er e
            INNER JOIN 
---
.def_veh_class_hd d USING (Veh_Class_ER)
            INNER JOIN 
---
.hd_activity_selected v
            ON (d.Veh_Category_ID = v.Veh_Category_ID AND e.Model_Year = v.Model_Year)
            INNER JOIN 
---
.def_veh_classification_code b ON (v.vcc = b.vcc)
            INNER JOIN 
---
.def_model_year m ON (e.model_year = m.model_year)
            INNER JOIN 
---
.hd_idle_hour_t7 h USING (Veh_Class_Idle,MY_Range_Idle_T7)
            INNER JOIN 
---
.def_calyr c USING (CY_Range_Idle_T7)
            WHERE c.`Calyr` = 
---

            GROUP BY veh_category_id, vcc, model_year;
          
---
, -1 AS Speed_Bin
---

            CREATE TABLE 
---
.hd_idlex_ei_temp2
            SELECT a.Veh_Category_ID, a.VCC, a.Model_Year, 2 as Process_ID,
            HC,
            CO,
            NOx,
            PM,
            CO2
            FROM 
---
.hd_idlex_ei_temp1 a
            INNER JOIN 
---
.def_veh_classification_code b USING (VCC)
            
---

            INSERT INTO 
---
.hd_ei_temp
            SELECT a.Veh_Category_ID, a.VCC, a.Model_Year, Process_ID,0 as PID 
---
,
            1 as Pol_ID, a.HC as Emission
            FROM 
---
.hd_idlex_ei_temp2 as a;
        
---
,
            2 as Pol_ID, a.CO as Emission
            FROM 
---
,
            3 as Pol_ID, a.NOx as Emission
            FROM 
---
,
            6 as Pol_ID, a.PM as Emission
            FROM 
---
,
            10 as Pol_ID, a.CO2 as Emission
            FROM 
---
```

#### `<module>.insert_result(mySQL, myScen, cyr, gai, output_table)`

```sql
calc_emissions_hd_emrate.insert_result
---
, speed_bin
---
vcc, model_year, pid, speed_bin, process_id
---
, IF (MOD(vcc DIV 1000, 10) = 2, 3, -1) AS cat_id
---
.hd_ei_temp
---
Pol_ID
---
Process_ID
---
frac_elec_acf
---
reduction_acf_adj
---
frac_elec_acfpublic_act_100ze
---
reduction_act_adj
---
frac_elec_acfpublic_only
---
reduction
---
frac_elec
---
phase3_ze_frac
---
phase3_ze_frac_off
---
.firstsold_temp
---
CREATE TABLE 
---
.firstsold_temp
        (INDEX idx(VCC, Model_Year))
        SELECT DISTINCT a.VCC, a.Model_Year,
            (f.Frac_FirstSold - d.
---
*f.Frac_FirstSold)/
            (f.Frac_FirstSold - d.
---
*f.Frac_FirstSold +
            (1-f.Frac_FirstSold)*(1-g.
---
)) AS frac_firstsold_ACT_adjusted
        FROM 
---
.hd_ei_temp a
        INNER JOIN 
---
.def_veh_classification_code b USING (VCC)
        INNER JOIN 
---
.ca_cert_fractions f
            ON (b.hd_firstsold_class = f.hd_firstsold_class
            AND (
---
 - cast(a.model_year AS signed)) = f.Age)
        INNER JOIN 
---
.elec_heavy_duty_truck_frac d
            ON (a.vcc = d.vcc_ice_reference) AND a.model_year
            BETWEEN d.MY_Range_Start AND d.MY_Range_End
        INNER JOIN 
---
.hd_phase3 g
            ON (b.veh_category_id = g.veh_category_id) AND
            (a.model_year = g.model_year)

        
---
UPDATE 
---
 c
            ON (b.hd_firstsold_class = c.hd_firstsold_class
            AND a.model_year = c.model_year)
        INNER JOIN 
---
.firstsold_temp d
            ON (a.vcc = d.vcc AND a.model_year = d.model_year)
        SET a.Emission=d.frac_firstsold_ACT_adjusted*a.Emission*c.
---

            + (1-d.frac_firstsold_ACT_adjusted)*a.Emission*c.reduction
        where Process_ID<=4 and a.Pol_ID=10 and c.Fuel_ID=2
        AND b.Veh_Category_ID NOT IN (30,31,32,33,39,40) AND
        a.model_year >= 2024;
        
---
 c
            ON (c.hd_firstsold_class =
                if(a.Veh_Category_ID IN (30,31,32),'Class 4_6 Nontractor',
                if(a.Veh_Category_ID = 33,'Class 7 Tractor',
                if(a.Veh_Category_id IN (39,40),'Class 8 Tractor',b.hd_firstsold_class
                )))
            AND a.model_year = c.model_year)
        SET a.Emission= a.Emission*c.reduction
        where Process_ID<=4 and a.Pol_ID=10 and c.Fuel_ID=2
        AND (b.Veh_Category_ID IN (30,31,32,33,39,40)
        OR a.model_year < 2024);
        
---
 c
            ON (b.hd_firstsold_class = c.hd_firstsold_class
            AND a.model_year = c.model_year)
        SET a.Emission= a.Emission*c.reduction
        where Process_ID<=4 and a.Pol_ID=10 and c.Fuel_ID=2
        ;
---

            INSERT INTO 
---
.hd_ei_temp
            SELECT Veh_Category_ID, VCC,Model_Year, a.Process_ID, a.PID 
---
,
            12 as Pol_ID,
            a.Emission*f.PM10 as Emission
            FROM 
---
.hd_ei_temp a
            INNER JOIN 
---
.pm_frac f ON (a.Process_ID = f.Process_ID)
            WHERE a.Pol_ID=6 and f.CAT_NCAT = 'DSL';
            
---
,
            13 as Pol_ID,
            a.Emission*f.PM2_5 AS Emission
            FROM 
---
%s.cy_gai_ei_summary
---

            CREATE  TABLE 
---
.cy_gai_ei_summary
            SELECT 
---
, Pol_ID, sum(Emission) As Emission
            FROM 
---
.hd_ei_temp
            GROUP BY 
---
,Pol_ID;
            
---
,
            5 as Pol_ID,
            a.Emission/3.1445*s.sulfur_ppm/1000000*2 as Emission
            from 
---
.cy_gai_ei_summary a,
            
---
.sulfur_content s
            INNER JOIN 
---
.geographic_regions g ON s.fcf_area = g.FCF_area
            INNER JOIN 
---
.def_calyr y ON (s.CY_sulfur = y.Sulfur_CY)
            WHERE a.Pol_ID=10 and y.CalYr=
---
 and g.gai=
---
;
            
---
,
            8 as Pol_ID,
            a.Emission*1.4417 as Emission
            from 
---
.cy_gai_ei_summary a
            WHERE a.Pol_ID=1;
            
---
,
            9 as Pol_ID,
            a.Emission*1.2664 as Emission
            from 
---
,
            11 as Pol_ID,
            a.Emission*0.058821 as Emission
            from 
---
,
            14 as Pol_ID,
            a.Emission*90/907184 as Emission
            FROM 
---
.cy_gai_ei_summary a
            WHERE a.Pol_ID=10;
            
---

            UPDATE 
---
.cy_gai_ei_summary a INNER JOIN 
---
.co2_lcfs_corr b
            SET Emission=Emission*b.LCFS_Corr
            WHERE a.Pol_ID=10 and b.Cal_Year=
---
INSERT INTO 
---
 SELECT 
---
 as cal_year,
        
---
 as month, 
---
 as gai,
        
---
, pol_id 
---
, emission
        FROM 
---
.cy_gai_ei_summary a
        WHERE pol_id IN (
---
) AND
            vcc NOT IN (22702, 23702)
        ON DUPLICATE KEY UPDATE emission = 
---
.emission + VALUES(emission);
        
---
 AS cal_year,
        
---
 AS month, 
---
 AS gai,
        
---
) AND
            vcc IN (22702, 23702) AND speed_bin = 20;
        
---
.cy_gai_ei_summary
---
```

### `calc_emissions_ng.pyc`

#### `<module>.ng_runex_ei(mySQL, scen_spd)`

```sql
, speed_bin
---
%s.ng_activity_hr_spd
---
%s.ng_activity_hr
---
calc_emissions_hd.ng_runex_ei
---
%s.ng_runex_ei_temp1
---
%s.ng_runex_ei_temp2
---
%s.ng_ei_temp
---

    CREATE TABLE 
---
.ng_runex_ei_temp1 (
    SELECT
        a.vcc,a.veh_category_id, a.model_year, a.hour 
---
,
        a.vmt AS vmt,
        a.vmt*e.hc AS hc,
        a.vmt*e.co as co,
        a.vmt*e.nox as nox,
        a.vmt*e.pm as pm,
        a.vmt*e.co2 as co2
    FROM 
---
 as a
    INNER JOIN 
---
.ng_runex_er e
        USING (veh_category_id, model_year, hour 
---
));
    
---
.ng_runex_er
---
ALTER TABLE 
---
.ng_runex_ei_temp1 CHANGE COLUMN `speed_bin` `speed_bin` INT(11) NULL DEFAULT '0';
---
.ng_runex_ei_temp2 (
    SELECT
        a.veh_category_id, a.vcc, a.model_year,
        1 AS process_id,a.hour 
---
,
        SUM(hc)/907184.74 AS hc,
        SUM(co)/907184.74 AS co,
        SUM(nox)/907184.74 AS nox,
        SUM(pm)/907184.74 AS pm,
        SUM(co2)/907184.74 AS co2
    FROM 
---
.ng_runex_ei_temp1 AS a
    GROUP BY a.veh_category_id,a.vcc,a.model_year,process_id,a.hour 
---
);
    
---
.ng_ei_temp (
    SELECT
        a.veh_category_id,a.vcc, a.model_year,
        process_id,a.hour 
---
,
        1 AS pol_id, a.hc AS emission
    FROM 
---
.ng_runex_ei_temp2 AS a);
    
---

    INSERT INTO 
---
.ng_ei_temp
    SELECT
        a.veh_category_id,a.vcc, a.model_year,
        process_id,a.hour 
---
,
        2 AS pol_id, a.co AS emission
    FROM 
---
.ng_runex_ei_temp2 AS a;
    
---
,
        3 AS pol_id, a.nox AS emission
    FROM 
---
,
        6 AS pol_id, a.pm AS emission
    FROM 
---
,
        10 AS pol_id, a.co2 AS emission
    FROM 
---
```

#### `<module>.ng_idlex_ei(mySQL, scen_spd, cyr, myScen)`

```sql
calc_emissions_hd.ng_idlex_ei
---
.ng_idlex_ei_temp1
---
.ng_idlex_ei_temp2
---

    CREATE TABLE 
---
.ng_idlex_ei_temp1 (
    SELECT b.veh_category_id,d.vcc,d.vcc_dsl_reference,d.model_year,
    SUM(IF(d.model_year>=2018,co2_low*c.hr*d.pop/907184,co2_2010*c.hr*d.pop/907184)) AS co2,
    SUM(IF(d.model_year>=2018,nox_low*c.hr*d.pop/907184,nox_2010*c.hr*d.pop/907184)) AS nox,
    SUM(IF(d.model_year>=2018,hc_low*c.hr*d.pop/907184,hc_2010*c.hr*d.pop/907184)) AS hc,
    SUM(IF(d.model_year>=2018,co_low*c.hr*d.pop/907184,co_2010*c.hr*d.pop/907184)) AS co,
    SUM(IF(d.model_year>=2018,pm_low*c.hr*d.pop/907184,pm_2010*c.hr*d.pop/907184)) AS pm
    FROM 
---
.ng_idle_er a
    INNER JOIN 
---
.def_veh_class_hd b
        ON a.veh_rank=b.veh_class_er
    INNER JOIN 
---
.hd_idle_hour c
        ON b.veh_class_idle=c.veh_class_idle
    INNER JOIN 
---
.ng_activity_selected d
        ON b.veh_category_id=d.veh_category_id
    GROUP BY b.veh_category_id,d.vcc,d.vcc_dsl_reference,d.model_year);
---

    INSERT INTO 
---
.ng_idlex_ei_temp1
    SELECT d.veh_category_id, d.vcc,d.vcc_dsl_reference, d.model_year,
    SUM(IF(d.model_year>=2018,a.co2_low*h.Hr_Avg*d.pop/907184.74,a.co2_2010*h.Hr_Avg*d.pop/907184.74)) AS co2,
    SUM(IF(d.model_year>=2018,a.nox_low*h.Hr_Avg*d.pop/907184.74,a.nox_2010*h.Hr_Avg*d.pop/907184.74)) AS nox,
    SUM(IF(d.model_year>=2018,a.hc_low*h.Hr_Avg*d.pop/907184.74,a.hc_2010*h.Hr_Avg*d.pop/907184.74)) AS hc,
    SUM(IF(d.model_year>=2018,a.co_low*h.Hr_Avg*d.pop/907184.74,a.co_2010*h.Hr_Avg*d.pop/907184.74)) AS co,
    SUM(IF(d.model_year>=2018,a.pm_low*h.Hr_Avg*d.pop/907184.74,a.pm_2010*h.Hr_Avg*d.pop/907184.74)) AS pm
    FROM 
---
.ng_activity_selected d
        ON b.veh_category_id=d.veh_category_id
    INNER JOIN 
---
.def_veh_classification_code v
        ON (d.vcc_dsl_reference = v.vcc)
    INNER JOIN 
---
.def_model_year m
        ON (d.model_year = m.model_year)
    INNER JOIN 
---
.hd_idle_hour_t7 h
        USING (Veh_Class_Idle,MY_Range_Idle_T7)
    INNER JOIN 
---
.def_calyr c
        USING (CY_Range_Idle_T7)
    WHERE c.Calyr = 
---

    GROUP BY b.veh_category_id,d.vcc,d.vcc_dsl_reference,d.model_year;

---
, -1 AS speed_bin
---
.ng_idlex_ei_temp2 (
    SELECT
        a.veh_category_id,a.vcc,a.vcc_dsl_reference, a.model_year, 2 as process_id, t.hour,
        co2*Fraction as co2,
        nox*Fraction as nox,
        hc*Fraction as hc,
        co*Fraction as co,
        pm*Fraction as pm
    FROM 
---
.ng_idlex_ei_temp1 a
    INNER JOIN 
---
.def_veh_class_hd b
        USING (veh_category_id)
    INNER JOIN 
---
.hd_idle_temporal t
    USING (veh_class_idle));

---
.ng_ei_temp
    SELECT
        a.veh_category_id,a.vcc, a.model_year, process_id,a.hour 
---
,
        1 AS pol_id, a.hc AS emission
    FROM 
---
.ng_idlex_ei_temp2 AS a;
    
---
,
        2 AS pol_id, a.co AS emission
    FROM 
---
,
        3 AS pol_id, a.nox AS emission
    FROM 
---
,
        6 AS pol_id, a.pm AS emission
    FROM 
---
,
        10 AS pol_id, a.co2 AS emission
    FROM 
---
```

#### `<module>.ng_swcv_ei(mySQL, myScen, cyr, gai, output_table)`

```sql

    This module computes the natural gas T7 SWCV exhaust emissions
    
---
calc_emissions_ng.ng_swcv_ei
---
, speed_bin
---
,  -1 AS speed_bin
---
AND a.speed_bin = r.speed_bin
---
%s.ng_swcv_activity_hr_spd
---
%s.ng_swcv_activity_hr
---
cat_id
---
1 AS cat_id
---
%s.ng_swcv_process
---

            CREATE TABLE 
---
.ng_swcv_process
            SELECT  a.veh_category_id, 24714 AS vcc, a.model_year,
                    1 AS process_id, hour 
---
,
                    a.vmt*e.co2/907184.74 AS co2,
                    a.vmt*e.nox/907184.74 AS nox,
                    a.vmt*e.hc/907184.74 AS hc,
                    a.vmt*e.co/907184.74 AS co,
                    a.vmt*e.pm/907184.74 AS pm
            FROM 
---
 AS a
            INNER JOIN 
---
.ng_swcv_runex_er e USING (model_year,hour 
---
);
            
---
ALTER TABLE %s.ng_swcv_process CHANGE COLUMN `speed_bin` `speed_bin` INT(11) NULL DEFAULT '0' ;
---
%s.ng_swcv_idlex
---

    CREATE TABLE 
---
.ng_swcv_idlex
    SELECT  a.veh_category_id, a.model_year,
    IF(a.model_year>2018,b.co2_low*c.hr*a.pop/907184,b.co2_2010*c.hr*a.pop/907184) AS co2,
    IF(a.model_year>2018,b.nox_low*c.hr*a.pop/907184,b.nox_2010*c.hr*a.pop/907184) AS nox,
    IF(a.model_year>2018,b.hc_low*c.hr*a.pop/907184,b.hc_2010*c.hr*a.pop/907184) AS hc,
    IF(a.model_year>2018,b.co_low*c.hr*a.pop/907184,b.co_2010*c.hr*a.pop/907184) AS co,
    IF(a.model_year>2018,b.pm_low*c.hr*a.pop/907184,b.pm_2010*c.hr*a.pop/907184) AS pm
    FROM 
---
.ng_idle_er b
    INNER JOIN 
---
.def_veh_class_hd d
        ON b.veh_rank=d.veh_class_idle
    INNER JOIN 
---
.ng_swcv_activity_selected a
        USING (veh_category_id)
    INNER JOIN 
---
.hd_idle_hour c
    WHERE b.veh_rank='T7 SWCV' AND c.veh_class_idle='T7 SWCV';

---

    INSERT INTO 
---
.ng_swcv_process
    SELECT a.veh_category_id, 24714 AS vcc, a.model_year,
    2 AS process_id, t.hour 
---
,
    a.co2*fraction AS co2,
    a.nox*fraction AS nox,
    a.hc*fraction AS hc,
    a.co*fraction AS co,
    a.pm*fraction AS pm
    From 
---
.ng_swcv_idlex a
    INNER JOIN 
---
.hd_idle_temporal t
    WHERE t.veh_class_idle='T7 SWCV';

---
%s.ng_swcv_ei_temp
---
.ng_swcv_ei_temp
            SELECT a.veh_category_id, a.vcc, a.model_year, process_id,a.hour 
---
,
            1 AS pol_id, a.hc AS emission
            FROM 
---
.ng_swcv_process AS a;
        
---

            INSERT INTO 
---
,
            2 AS pol_id, a.co AS emission
            FROM 
---
,
            3 AS pol_id, a.nox AS emission
            FROM 
---
,
            6 AS pol_id, a.pm AS emission
            FROM 
---

        INSERT INTO 
---
.ng_swcv_ei_temp
        SELECT a.Veh_Category_ID, 24714 as VCC, a.Model_Year, 14 as Process_ID,
        a.Hour 
---
,a.speed_bin
---
, 6 as Pol_ID,
        SUM(r.PM*a.VMT/907184.74) as Emission
        FROM 
---
 as a
        INNER JOIN 
---
.def_veh_class_hd c ON (a.Veh_Category_ID = c.Veh_Category_ID)
        INNER JOIN 
---
.hd_bw_emissionrates_final r
        ON (c.veh_category_id = r.veh_category_id AND
        a.model_year = r.model_year
        
---
AND a.hour = r.hour
---

        
---
)
        GROUP BY a.Veh_Category_ID,VCC,a.Model_Year,Process_ID,a.Hour
        
---
, Pol_ID;
        
---
.ng_swcv_ei_temp
            SELECT a.veh_category_id, 24714 AS vcc, a.model_year,
            13 AS process_id, a.hour 
---
,
            6 AS pol_id,
            r.pm*a.vmt/907184.74 AS emission
            FROM 
---
.ng_swcv_activity_hr AS a
            INNER JOIN 
---
.hd_tw_emission_factor r
            WHERE r.veh_class_tirewear ='T7'
            
---
.ng_swcv_process
---
Model_Year
---
UPDATE 
---
.ng_swcv_process a
        INNER JOIN 
---
.def_veh_classification_code b USING (VCC)
        INNER JOIN 
---
 c
            ON (b.hd_firstsold_class = c.hd_firstsold_class
            AND a.model_year = c.model_year)
        SET a.CO2=a.CO2*c.reduction_acf_adj

        WHERE c.Fuel_ID=2;
        
---
 c
            ON (b.hd_firstsold_class = c.hd_firstsold_class
            AND a.model_year = c.model_year)
        SET a.CO2=a.CO2*c.reduction_act_adj

        WHERE c.Fuel_ID=2;
        
---
 c
            ON (b.hd_firstsold_class = c.hd_firstsold_class
            AND a.model_year = c.model_year)
        SET a.CO2=a.CO2*c.reduction

        WHERE c.Fuel_ID=2;
        
---
 c
            ON (b.hd_firstsold_class = c.hd_firstsold_class
            AND a.model_year = c.model_year)
        SET a.CO2 = a.CO2*c.reduction
        WHERE c.Fuel_ID=2;
        
---
,
            10 AS pol_id, a.co2 AS emission
            FROM 
---
,
            12 AS pol_id, a.emission * f.pm10 AS emission
            FROM 
---
.ng_swcv_ei_temp a
            INNER JOIN 
---
.pm_frac f USING (process_id)
            WHERE f.CAT_NCAT = 'CAT' AND a.pol_id =6;
            
---
,
            13 AS pol_id,
            a.Emission*f.PM2_5 AS Emission
            FROM 
---
,
            8 AS pol_id,
            a.hc*IF(a.model_year>2006,0.998, 1.097) AS emission
            from 
---
.ng_swcv_process a;
            
---
,
            9 AS pol_id,
            a.hc*IF(a.model_year>2006, 0.013972,0.1614) AS emission
            from 
---
,
            11 AS pol_id,
            a.hc*IF(model_year>2006,0.9778817,0.9092082) AS emission
            from 
---
,
            14 AS pol_id,
            a.co2*0.123 AS emission
            from 
---

        SELECT 
---
 AS cal_year, 
---
 AS month, 
---
 AS gai,
        
---
, pol_id, sum(emission) AS emission
        FROM 
---
.ng_swcv_ei_temp
        WHERE pol_id IN (
---
)
        group by 
---
,pol_id;
        
---
```

### `calc_emissions_ng_emrate.pyc`

#### `<module>.ng_runex_ei(mySQL, myScen, scen_spd)`

```sql

    This module computes the natural gas T6, T7 natural gas HD trucks exhaust emissions
    
---
calc_emissions_ng_emrate.ng_runex_ei
---
, speed_bin
---
.ng_activity_selected
---
.ng_runex_ei_temp1
---
.ng_runex_ei_temp2
---
.ng_ei_temp
---

    CREATE TABLE 
---
.ng_runex_ei_temp1 (
    SELECT
        a.vcc,a.veh_category_id, a.model_year, e.PID 
---
,
        a.vmt AS vmt,
        a.vmt*e.hc AS hc,
        a.vmt*e.co as co,
        a.vmt*e.nox as nox,
        a.vmt*e.pm as pm,
        a.vmt*e.co2 as co2
    FROM 
---
 as a
    INNER JOIN 
---
.ng_runex_er e
        USING (veh_category_id,model_year));
    
---
.ng_runex_er
---
ALTER TABLE 
---
.ng_runex_ei_temp1 CHANGE COLUMN `speed_bin` `speed_bin` INT(11) NULL DEFAULT '0';
---
.ng_runex_ei_temp2 (
    SELECT
        a.veh_category_id, a.vcc, a.model_year,
        1 AS process_id,a.PID 
---
,
        SUM(hc) AS hc,
        SUM(co) AS co,
        SUM(nox) AS nox,
        SUM(pm) AS pm,
        SUM(co2) AS co2
    FROM 
---
.ng_runex_ei_temp1 AS a
    GROUP BY a.veh_category_id,a.vcc,a.model_year,process_id,a.PID 
---
);
    
---
.ng_ei_temp (
    SELECT
        a.veh_category_id,a.vcc, a.model_year,
        process_id,a.PID 
---
,
        1 AS pol_id, a.hc AS emission
    FROM 
---
.ng_runex_ei_temp2 AS a);
    
---

    INSERT INTO 
---
.ng_ei_temp
    SELECT
        a.veh_category_id,a.vcc, a.model_year,
        process_id,a.PID 
---
,
        2 AS pol_id, a.co AS emission
    FROM 
---
.ng_runex_ei_temp2 AS a;
    
---
,
        3 AS pol_id, a.nox AS emission
    FROM 
---
,
        6 AS pol_id, a.pm AS emission
    FROM 
---
,
        10 AS pol_id, a.co2 AS emission
    FROM 
---
```

#### `<module>.ng_idlex_ei(mySQL, scen_spd, cyr, myScen)`

```sql
calc_emissions_hd.ng_idlex_ei
---
.ng_idlex_ei_temp1
---
.ng_idlex_ei_temp2
---

    CREATE TABLE 
---
.ng_idlex_ei_temp1 (
    SELECT b.veh_category_id,d.vcc,d.vcc_dsl_reference,d.model_year,
    SUM(IF(d.model_year>=2018,co2_low*c.hr*d.pop,co2_2010*c.hr*d.pop)) AS co2,
    SUM(IF(d.model_year>=2018,nox_low*c.hr*d.pop,nox_2010*c.hr*d.pop)) AS nox,
    SUM(IF(d.model_year>=2018,hc_low*c.hr*d.pop,hc_2010*c.hr*d.pop)) AS hc,
    SUM(IF(d.model_year>=2018,co_low*c.hr*d.pop,co_2010*c.hr*d.pop)) AS co,
    SUM(IF(d.model_year>=2018,pm_low*c.hr*d.pop,pm_2010*c.hr*d.pop)) AS pm
    FROM 
---
.ng_idle_er a
    INNER JOIN 
---
.def_veh_class_hd b
        ON a.veh_rank=b.veh_class_er
    INNER JOIN 
---
.hd_idle_hour c
        ON b.veh_class_idle=c.veh_class_idle
    INNER JOIN 
---
.ng_activity_selected d
        ON b.veh_category_id=d.veh_category_id
    GROUP BY b.veh_category_id,d.vcc,d.vcc_dsl_reference,d.model_year);
---

    INSERT INTO 
---
.ng_idlex_ei_temp1
    SELECT d.veh_category_id, d.vcc,d.vcc_dsl_reference, d.model_year,
    SUM(IF(d.model_year>=2018,a.co2_low*h.Hr_Avg*d.pop,a.co2_2010*h.Hr_Avg*d.pop)) AS co2,
    SUM(IF(d.model_year>=2018,a.nox_low*h.Hr_Avg*d.pop,a.nox_2010*h.Hr_Avg*d.pop)) AS nox,
    SUM(IF(d.model_year>=2018,a.hc_low*h.Hr_Avg*d.pop,a.hc_2010*h.Hr_Avg*d.pop)) AS hc,
    SUM(IF(d.model_year>=2018,a.co_low*h.Hr_Avg*d.pop,a.co_2010*h.Hr_Avg*d.pop)) AS co,
    SUM(IF(d.model_year>=2018,a.pm_low*h.Hr_Avg*d.pop,a.pm_2010*h.Hr_Avg*d.pop)) AS pm
    FROM 
---
.ng_activity_selected d
        ON b.veh_category_id=d.veh_category_id
    INNER JOIN 
---
.def_veh_classification_code v
        ON (d.vcc_dsl_reference = v.vcc)
    INNER JOIN 
---
.def_model_year m
        ON (d.model_year = m.model_year)
    INNER JOIN 
---
.hd_idle_hour_t7 h
        USING (Veh_Class_Idle,MY_Range_Idle_T7)
    INNER JOIN 
---
.def_calyr c
        USING (CY_Range_Idle_T7)
    WHERE c.Calyr = 
---

    GROUP BY b.veh_category_id,d.vcc,d.vcc_dsl_reference,d.model_year;

---
, -1 AS Speed_Bin
---
.ng_idlex_ei_temp2 (
    SELECT
        a.veh_category_id,a.vcc,a.vcc_dsl_reference, a.model_year, 2 as process_id, t.hour,
        co2*Fraction as co2,
        nox*Fraction as nox,
        hc*Fraction as hc,
        co*Fraction as co,
        pm*Fraction as pm
    FROM 
---
.ng_idlex_ei_temp1 a
    INNER JOIN 
---
.def_veh_class_hd b
        USING (veh_category_id)
    INNER JOIN 
---
.hd_idle_temporal t
    USING (veh_class_idle));

---
.ng_ei_temp
    SELECT
        a.veh_category_id,a.vcc, a.model_year, process_id,0 AS PID 
---
,
        1 AS pol_id, a.hc AS emission
    FROM 
---
.ng_idlex_ei_temp2 AS a;
    
---
,
        2 AS pol_id, a.co AS emission
    FROM 
---
,
        3 AS pol_id, a.nox AS emission
    FROM 
---
,
        6 AS pol_id, a.pm AS emission
    FROM 
---
,
        10 AS pol_id, a.co2 AS emission
    FROM 
---
```

#### `<module>.ng_swcv_ei(mySQL, myScen, cyr, gai, output_table)`

```sql

    This module computes the natural gas T7 SWCV exhaust emissions
    
---
calc_emissions_ng_emrate.ng_swcv_ei
---
, Speed_Bin
---
%s.ng_swcv_activity_selected
---
, 1 as cat_id
---
.ng_swcv_process
---

            CREATE TABLE %s.ng_swcv_process (
                    Veh_category_ID TINYINT NOT NULL,
                    VCC INT(5) NOT NULL,
                    Model_Year YEAR NOT NULL,
                    Process_ID INT(1) NOT NULL,
                    PID INT NOT NULL,
                    Speed_Bin TINYINT,
                    CO2 double,
                    NOx double,
                    HC double,
                    CO double,
                    PM double

                    )
                    
---

            INSERT INTO 
---
.ng_swcv_process
            SELECT  a.Veh_category_ID, 24714 as VCC, a.Model_Year,
                    1 as Process_ID, e.PID 
---
,
                    a.VMT*e.CO2 as CO2,
                    a.VMT*e.NOx as NOx,
                    a.VMT*e.HC as HC,
                    a.VMT*e.CO as CO,
                    a.VMT*e.PM as PM

            FROM 
---
 as a
            INNER JOIN 
---
.ng_swcv_runex_er e USING (Model_Year);
            
---

    INSERT INTO 
---
.ng_swcv_process
    SELECT  a.veh_category_id, 24714 AS VCC, a.model_year,
    2 AS process_id, 0 AS pid, -1 AS speed_bin,
    IF(a.model_year>=2018,b.co2_low,b.co2_2010)*c.hr*a.pop AS co2,
    IF(a.model_year>=2018,b.nox_low,b.nox_2010)*c.hr*a.pop AS nox,
    IF(a.model_year>=2018,b.hc_low,b.hc_2010)*c.hr*a.pop AS hc,
    IF(a.model_year>=2018,b.co_low,b.co_2010)*c.hr*a.pop AS co,
    IF(a.model_year>=2018,b.pm_low,b.pm_2010)*c.hr*a.pop AS pm
    FROM 
---
.ng_idle_er b
    INNER JOIN 
---
.def_veh_class_hd d
        ON b.veh_rank=d.veh_class_idle
    INNER JOIN 
---
.ng_swcv_activity_selected a
        USING (veh_category_id)
    INNER JOIN 
---
.hd_idle_hour c
    WHERE b.veh_rank='T7 SWCV' AND c.veh_class_idle='T7 SWCV';

---
%s.ng_swcv_ei_temp
---

            CREATE TABLE 
---
.ng_swcv_ei_temp
            SELECT a.Veh_Category_ID, a.VCC, a.Model_Year, Process_ID,PID
---
,
            1 as Pol_ID, a.HC as Emission
            FROM 
---
.ng_swcv_process as a;
        
---
.ng_swcv_ei_temp
            SELECT a.Veh_Category_ID, a.VCC, a.Model_Year, Process_ID,a.PID 
---
,
            2 as Pol_ID, a.CO as Emission
            FROM 
---
,
            3 as Pol_ID, a.NOx as Emission
            FROM 
---
,
            6 as Pol_ID, a.PM as Emission
            FROM 
---
.ng_swcv_ei_temp
            SELECT a.Veh_Category_ID, 24714 as VCC, a.Model_Year, 14 as Process_ID, 0 as PID
            
---
,
            6 as Pol_ID,
            SUM(r.PM*a.VMT) as Emission
            FROM 
---
.ng_swcv_activity_selected AS a
            INNER JOIN 
---
.def_veh_class_hd c
                ON (a.Veh_Category_ID = c.Veh_Category_ID)
            INNER JOIN 
---
.hd_bw_emissionrates_final r
            ON (c.veh_category_id = r.veh_category_id AND
            a.model_year = r.model_year)
            WHERE a.veh_category_id <>36
            GROUP BY a.Veh_Category_ID,VCC,a.Model_Year,Process_ID
            
---
, Pol_ID;
            
---
.ng_swcv_ei_temp
            select a.Veh_Category_ID, 24714 as VCC, a.Model_Year,
            13 as Process_ID, 0 as PID, -1 AS Speed_Bin,
            6 as Pol_ID,
            r.PM*a.VMT as Emission
            FROM 
---
.ng_swcv_activity_selected as a
            INNER JOIN 
---
.hd_tw_emission_factor r
            WHERE r.Veh_Class_Tirewear ='T7'
            
---
Model_Year
---
UPDATE 
---
.ng_swcv_process a
        INNER JOIN 
---
.def_veh_classification_code b USING (VCC)
        INNER JOIN 
---
 c
            ON (b.hd_firstsold_class = c.hd_firstsold_class
            AND a.model_year = c.model_year)
        SET a.CO2=a.CO2*c.reduction_acf_adj
        WHERE c.Fuel_ID=2;
        
---
 c
            ON (b.hd_firstsold_class = c.hd_firstsold_class
            AND a.model_year = c.model_year)
        SET a.CO2=a.CO2*c.reduction_act_adj
        WHERE c.Fuel_ID=2;
        
---
 c
            ON (b.hd_firstsold_class = c.hd_firstsold_class
            AND a.model_year = c.model_year)
        SET a.CO2=a.CO2*c.reduction
        WHERE c.Fuel_ID=2;
        
---
 c
            ON (b.hd_firstsold_class = c.hd_firstsold_class
            AND a.model_year = c.model_year)
        SET a.CO2 = a.CO2*c.reduction
        WHERE c.Fuel_ID=2;
        
---
,
            10 as Pol_ID, a.CO2 as Emission
            FROM 
---
.ng_swcv_ei_temp
            SELECT Veh_Category_ID, VCC,Model_Year, Process_ID, PID, Speed_Bin,
            12 as Pol_ID, a.Emission * f.PM10 as Emission
            FROM 
---
.ng_swcv_ei_temp a
            INNER JOIN 
---
.pm_frac f USING (Process_ID)
            WHERE f.CAT_NCAT = 'CAT' and a.Pol_ID =6;
            
---
.ng_swcv_ei_temp
            SELECT Veh_Category_ID, VCC,Model_Year, Process_ID, PID, Speed_Bin,
            13 as Pol_ID, a.Emission*f.PM2_5 AS Emission
            FROM 
---
.ng_swcv_ei_temp
            SELECT Veh_Category_ID, VCC,Model_Year, a.Process_ID, PID 
---
,
            8 as Pol_ID,
            a.HC*IF(a.model_year>2006,0.998, 1.097) as Emission
            from 
---
.ng_swcv_process a;
            
---
,
            9 as Pol_ID,
            a.HC*IF(model_year>2006, 0.013972,0.1614) as Emission
            from 
---
,
            11 as Pol_ID,
            a.HC*IF(a.model_year>2006,0.9778817,0.9092082) as Emission
            from 
---
,
            14 as Pol_ID,
            a.Co2*(1/907184.74)*123 as Emission
            from 
---

        INSERT INTO 
---

        SELECT 
---
 as Cal_Year, 
---
 as Month, 
---
 as GAI,
        VCC,Model_Year, PID,speed_bin,Process_ID,Pol_id
---
, Emission
        FROM 
---
.ng_swcv_ei_temp
        WHERE Pol_ID in (
---
);
        
---
%s.ng_swcv_process
---
```

### `calc_exhaust_bers.pyc`

#### `<module>.ex_techgroup_my(mySQL, ex_tg_frac_table)`

```sql
Select what tech groups to run. Tech groups are defined in
    def_tech_group_ex table. They are calculated from certification data, NMOG
    reports from manufacturers.

    
---
calc_exhaust_bers.ex_techgroup_my
---
.ex_techgroups_by_model_year
---

    CREATE TABLE 
---
.ex_techgroups_by_model_year
        (INDEX idx(veh_class_id, fuel_id, tech_group_id, vcc))
    SELECT DISTINCT model_year, tech_group_id, veh_class_id, fuel_id, vcc,
        "N" AS acc_group
    FROM 
---

    UPDATE 
---
.ex_techgroups_by_model_year
    SET acc_group = "Y"
    WHERE tech_group_id IN (
        SELECT DISTINCT tech_group_id_new
        FROM 
---
.acc_exh_new_tech_groups
    )
---
```

#### `<module>.calc_exhaust_bers(mySQL, cal_year, myScen, gai, veh_class_list)`

```sql
calc_exhaust_bers.calc_exhaust_bers
---
.exhaust_ber_regressions
---
Calculating Exhaust BERS using 
---
.emission_rate_temp
---
.acc_techgroup_er
---
.tmp_cy_my
---

    CREATE TABLE 
---
.tmp_cy_my
    SELECT 
---
 AS cal_year, model_year,
        
---
 - CAST(model_year AS SIGNED) AS age
    FROM 
---
.def_model_year
    WHERE (
---
 - CAST(model_year AS SIGNED) >= 0) AND
        (model_year BETWEEN 1965 AND 
---
)
    
---
model_year
---
.tmp_tech_groups
---
'Y','N'
---
.tmp_tech_groups
        (INDEX idx(tech_group_id, model_year, vcc))
    SELECT DISTINCT tech_group_id, vcc, my.model_year, my.age
    FROM 
---
.ex_techgroups_by_model_year tg, 
---
.tmp_cy_my my
    WHERE tg.model_year = my.model_year AND vcc IN (
---
) AND
        tg.acc_group IN (
---

        UPDATE 
---
.tmp_tech_groups SET age = 45 WHERE age > 44;
        
---

    INSERT INTO 
---
.exh_ber
    SELECT 
---
, ber.tech_group_id, tg.model_year,
        ber.veh_class_id, ber.vcc, tg.age, ber.fuel_id, ber.pol_id, ber.mode_id,
        x0 * scalar, x0 * scalar
    FROM 
---
 ber, 
---
.tmp_tech_groups tg
    WHERE
        ber.reg_type = 'flat' AND
        ber.tech_group_id = tg.tech_group_id AND
        ber.vcc = tg.vcc AND
        ber.vcc IN (
---
) AND
        ber.model_year_first <= tg.model_year AND
        tg.model_year <= ber.model_year_last
    
---

        INSERT INTO 
---
.exh_ber
            (cyr, gai, tech_group_id, model_year, veh_class_id, vcc, age,
            fuel_id, pol_id, mode_id, ber_im)
        SELECT 
---
, ber.tech_group_id, tg.model_year,
            ber.veh_class_id, ber.vcc, tg.age, ber.fuel_id, pol_id, mode_id,
            scalar * (x0 + x1 * (age + 1) + x2 * POWER(age + 1, 2) +
                x3 * POWER(age + 1, 3) + x4 * POWER(age + 1, 4) +
                x5 * POWER(age + 1, 5) + x6 * POWER(age + 1, 6))
            AS ber_im
        FROM 
---
.tmp_tech_groups tg
        WHERE
            ber.reg_type = 'poly' AND
            ber.tech_group_id = tg.tech_group_id AND
            ber.vcc = tg.vcc AND
            ber.vcc IN (
---
) AND
            ber.mode_id <> 9 AND
            ber.model_year_first <= tg.model_year AND
            tg.model_year <= ber.model_year_last AND
            tg.model_year < 1976
        
---
, ber.tech_group_id, tg.model_year,
            ber.veh_class_id, ber.vcc, tg.age, ber.fuel_id, pol_id, mode_id,
            scalar * (x0 + x1 * odo.odometer + x2 * POWER(odo.odometer, 2) +
                x3 * POWER(odo.odometer, 3) + x4 * POWER(odo.odometer, 4) +
                x5 * POWER(odo.odometer, 5) + x6 * POWER(odo.odometer, 6))
            AS ber_im
        FROM 
---
.odometer odo,
            
---
.tmp_tech_groups tg
        WHERE
            ber.reg_type = 'poly' AND
            ber.tech_group_id = tg.tech_group_id AND
            ber.vcc = tg.vcc AND
            ber.vcc = odo.vcc AND
            ber.mode_id = 9 AND
            ber.vcc IN (
---
) AND
            ber.model_year_first <= tg.model_year AND
            tg.model_year <= ber.model_year_last AND
            odo.age = tg.age + 1 AND
            tg.model_year < 1976
        
---
.exh_ber
        (cyr, gai, tech_group_id, model_year, veh_class_id, vcc, age, fuel_id,
        pol_id, mode_id, ber_im)
    SELECT 
---
, ber.tech_group_id, tg.model_year,
        ber.veh_class_id, ber.vcc, tg.age, ber.fuel_id, pol_id, mode_id,
        scalar * (x0 + x1 * odo.odometer + x2 * POWER(odo.odometer, 2) +
            x3 * POWER(odo.odometer, 3) + x4 * POWER(odo.odometer, 4) +
            x5 * POWER(odo.odometer, 5) + x6 * POWER(odo.odometer, 6))
        AS ber_im
    FROM 
---
.odometer odo,
        
---
.tmp_tech_groups tg
    WHERE
        ber.reg_type = 'poly' AND
        ber.tech_group_id = tg.tech_group_id AND
        ber.vcc = tg.vcc AND
        ber.vcc = odo.vcc AND
        ber.vcc IN (
---
) AND
        ber.model_year_first <= tg.model_year AND
        tg.model_year <= ber.model_year_last AND
        odo.age = tg.age + 1 AND
        tg.model_year >= 1976
    
---
, ber.tech_group_id, tg.model_year,
        ber.veh_class_id, ber.vcc, tg.age, ber.fuel_id, pol_id, mode_id,
        scalar * (x0 + x1 * LN(odo.odometer)) AS ber_im
    FROM 
---
.tmp_tech_groups tg
    WHERE
        reg_type = 'log linear' AND
        ber.tech_group_id = tg.tech_group_id AND
        ber.vcc = tg.vcc AND
        ber.vcc = odo.vcc AND
        ber.vcc IN (
---
, ber.tech_group_id, tg.model_year,
        ber.veh_class_id, ber.vcc, tg.age, ber.fuel_id, pol_id, mode_id,
        scalar * x1 * exp(x0 * odo.odometer) AS ber_im
    FROM 
---
.tmp_tech_groups tg
    WHERE
        reg_type = 'exponential' AND
        ber.tech_group_id = tg.tech_group_id AND
        ber.vcc = tg.vcc AND
        ber.vcc = odo.vcc AND
        ber.vcc IN (
---

    UPDATE 
---
.exh_ber ber
    JOIN 
---
.def_veh_classification_code vcc
        USING (vcc)
    SET ber.veh_class_id = vcc.veh_class_id,
        ber.fuel_id = vcc.fuel_id
    
---
.exh_ber_final
    SELECT cyr, 
---
 AS month, gai, tech_group_id, model_year,
        veh_class_id, vcc, age, fuel_id, pol_id, mode_id,
        1.0 * ber_im AS ber_no_im,
        1.0 * ber_im AS ber_im
    FROM 
---
.exh_ber
    WHERE ber_im <> 0
    
---
.exh_ber_final
    SET ber_im = 0, ber_no_im = 0
    WHERE ber_im < 0
    
---
.exh_ber_final a
        INNER JOIN 
---
.pm_control_pfi_update b
            USING (Model_Year)
        SET a.ber_no_im = a.ber_no_im  * b.runex_factor,
            a.ber_im = a.ber_im * b.runex_factor
        WHERE a.fuel_id = 1 AND a.pol_id = 6 AND a.mode_id IN (2, 5)
        
---
.pm_control_pfi_update b
            USING (model_year)
        SET a.ber_no_im = a.ber_no_im * b.strex_factor,
            a.ber_im = a.ber_im * b.strex_factor
        WHERE a.fuel_id = 1 AND a.pol_id = 6 AND a.mode_id IN (1, 3, 4, 6)
        
---
DELETE FROM 
---
.exh_ber
---
```

### `calc_hd_emission_rates.pyc`

#### `<module>.hd_running_er(mySQL, myScen, calyr, gai, veh_list, myr_where_sql, myr_sql)`

```sql

    Compute HDT running emission rates.
    This function handle one GAI as selected in the run_temp_rhum table in one run for
    one specified calyr

    April 2022 Update: Major changes to accommodate HD I/M and CTP
    5/19 to do: QA + clean up, add CTP placeholders
    
---
calc_hd_emission_rates.hd_runnng_er
---
(23,29,33,37,39,40,47)
---
(41,42,43)
---
Emission Rates
---
h.month,
---
WHERE speed_bin IN (
---
AND s.speed_bin IN(
---
.emissionrates1_odo
---

        Create Table 
---
.emissionrates1_odo
        SELECT 
---
 as CY, Veh_Class_Deterioration, (
---
-age) as Model_Year,
        Age, Veh_Class_ER, Odometer FROM 
---
.hd_accrual_deter
        WHERE 
---
-age>=1965;
        
---
1-Odometer done
---
.emissionrates2_deterioration
---
.zmr_dr
---

    CREATE TABLE 
---
.zmr_dr
        (INDEX (model_year, veh_class_er)) AS
    SELECT a.*, y.model_year, 
---
-cast(y.model_year as SIGNED) AS age
    FROM 
---
.hd_base_emission_factor a
    INNER JOIN 
---
.def_model_year y USING (my_range_hd);
    
---

    ALTER TABLE 
---
.zmr_dr
    ADD COLUMN `nox_zm_fed` DOUBLE NULL AFTER `nox_zm`,
    ADD COLUMN `nox_zm_baseline` DOUBLE NULL AFTER `nox_zm`,
    ADD COLUMN `eir_nox_ca` DOUBLE NULL AFTER `nox_dr`,
    ADD COLUMN `eir_nox_fed` DOUBLE NULL AFTER `eir_nox_ca`,
    ADD COLUMN `eir_nox_baseline` DOUBLE NULL AFTER `eir_nox_fed`,
    ADD COLUMN `pm_dr_fed` DOUBLE NULL AFTER `pm_dr`,
    ADD COLUMN `pm_dr_baseline` DOUBLE NULL AFTER `pm_dr`;
    
---

    UPDATE 
---
.zmr_dr
    SET pm_dr_baseline = pm_dr;
    
---

        UPDATE 
---
.zmr_dr b
        INNER JOIN 
---
.def_model_year y ON (b.model_year = y.model_year)
        INNER JOIN 
---
.hd_opacity_scalar o ON (y.MY_Range_Opacity = o.MY_Range_Opacity)
        SET b.PM_DR=b.PM_DR*o.DR_S
        WHERE o.CY=
---
;
        
---
.zmr_dr
    CHANGE COLUMN `nox_zm` `nox_zm_ca` DOUBLE NULL DEFAULT NULL,
    CHANGE COLUMN `pm_dr` `pm_dr_ca` DOUBLE NULL DEFAULT NULL;
    
---
.zmr_dr
    SET nox_zm_fed = nox_zm_ca, pm_dr_fed = pm_dr_ca,
    nox_zm_baseline = nox_zm_ca;
    
---
.zmr_dr e
    INNER JOIN 
---
.hd_eir2013plus h
    SET e.eir_nox_ca = h.eir_nox_base,
    e.eir_nox_fed = h.eir_nox_base,
    e.eir_nox_baseline = h.eir_nox_base;
    
---
.zmr_dr_expanded
        (INDEX (veh_category_id)) AS
    SELECT b.*, a.veh_category_id, a.veh_class_deterioration
    FROM 
---
.def_veh_class_hd a
    LEFT JOIN 
---
.zmr_dr b ON a.veh_class_er = b.veh_class_er
    UNION
    SELECT b.*, a.veh_category_id, a.veh_class_deterioration
    FROM 
---
.def_veh_class_hd a
    RIGHT JOIN 
---
.zmr_dr b ON a.veh_class_er = b.veh_class_er;
    
---
.zmr_dr_expanded a
    INNER JOIN 
---
.hd_accrual_deter d USING (age, veh_class_deterioration)
    INNER JOIN 
---
.hd_eir2013plus h
    SET a.eir_nox_ca = a.eir_nox_ca*(if(d.odometer > 0,POWER(d.odometer, h.b)/ POWER(90249, h.b),0)),
    a.eir_nox_baseline = a.eir_nox_baseline*(if(d.odometer > 0,POWER(d.odometer, h.b)/ POWER(90249, h.b),0)),
    a.eir_nox_fed = a.eir_nox_fed*(if(d.odometer > 0,POWER(d.odometer, h.b)/ POWER(90249, h.b),0));
    
---
frac_elec_acf
---
frac_elec_acfpublic_act_100ze
---
frac_elec_acfpublic_only
---
frac_elec
---
phase3_ze_frac
---
phase3_ze_frac_off
---
.firstsold_temp
---
CREATE TABLE 
---
.firstsold_temp
        (INDEX idx(Veh_Category_ID, Model_Year, Age))
        SELECT DISTINCT d.Veh_Category_ID, e.Model_Year, e.Age,
            (o.Frac_FirstSold - b.
---
*o.Frac_FirstSold)/
            (o.Frac_FirstSold - b.
---
*o.Frac_FirstSold +
            (1-o.Frac_FirstSold)*(1-f.
---
)) AS frac_firstsold_ACT_adjusted
        FROM 
---
.zmr_dr_expanded AS e
        INNER JOIN 
---
.def_veh_class_hd as d
            USING (veh_category_id)
        INNER JOIN 
---
.elec_heavy_duty_truck_frac b
            ON (d.vcc = b.vcc_ice_reference) AND e.model_year
            BETWEEN b.MY_Range_Start AND b.MY_Range_End
        INNER JOIN 
---
.ca_cert_fractions o
            ON (e.Age=o.Age) AND (o.hd_firstsold_class = d.hd_firstsold_class)
        INNER JOIN 
---
.hd_phase3 f
            ON (e.veh_category_id = f.veh_category_id) AND
            (e.model_year = f.model_year)
        WHERE e.Veh_Category_ID NOT IN (30,31,32,33,39,40)
        
---
INSERT INTO 
---
.firstsold_temp
        SELECT DISTINCT d.Veh_Category_ID, e.Model_Year, e.Age,
            o.Frac_FirstSold AS frac_firstsold_ACT_adjusted
        FROM 
---
.ca_cert_fractions o
            ON (e.Age=o.Age) AND (o.hd_firstsold_class = d.hd_firstsold_class)
        WHERE d.Veh_Category_ID IN (30,31,32,33,39,40)
        
---
.hd_er_regs_2
    (INDEX (veh_category_id))
    AS SELECT 
---
 as CY, a.veh_category_id, a.veh_class_deterioration, a.age, a.fuel_id, a.my_range_hd, a.model_year, 1 as frac_firstsold,
            a.HC_ZM+e.Odometer/10000*a.HC_DR AS HC_det,
            a.CO_ZM+e.Odometer/10000*a.CO_DR AS CO_det,
            a.nox_zm_ca+e.Odometer/10000*a.NOX_DR AS NOX_det,
            a.PM_ZM+e.Odometer/10000*a.PM_DR_CA AS PM_det,
            a.CO2_ZM+e.Odometer/10000*a.CO2_DR AS CO2_det,
            1.0 AS nox_scaling,
            (a.PM_ZM+e.Odometer/10000*a.PM_DR_CA)/
            (a.PM_ZM+e.Odometer/10000*a.PM_DR_baseline) AS pm_scaling
    FROM 
---
.hd_accrual_deter e USING(veh_class_deterioration, age)
    WHERE a.model_year < 2014;
    
---

    INSERT INTO 
---
.hd_er_regs_2
    SELECT 
---
 as CY, a.veh_category_id, a.veh_class_deterioration,
    a.age, a.fuel_id, a.my_range_hd, a.model_year, o.frac_firstsold,
    a.HC_ZM+e.Odometer/10000*a.HC_DR AS HC_det,
    a.CO_ZM+e.Odometer/10000*a.CO_DR AS CO_det,
    o.frac_firstsold*
        (a.nox_zm_ca+a.nox_zm_baseline*a.eir_nox_ca) +
        (1-o.frac_firstsold)*
        (a.nox_zm_fed+a.nox_zm_baseline*a.eir_nox_fed)
        AS NOX_det,
    o.frac_firstsold*(a.pm_zm+e.odometer/10000*a.pm_dr_ca) +
        (1-o.frac_firstsold)*
        (a.pm_zm+e.odometer/10000*a.pm_dr_fed)
        AS PM_det,
    a.CO2_ZM+e.Odometer/10000*a.CO2_DR AS CO2_det,
    (o.frac_firstsold*
        (a.nox_zm_ca+a.nox_zm_baseline*a.eir_nox_ca) +
        (1-o.frac_firstsold)*
        (a.nox_zm_fed+a.nox_zm_baseline*a.eir_nox_fed))/
        (a.nox_zm_baseline+a.nox_zm_baseline*a.eir_nox_baseline)
        AS nox_scaling,
     (o.frac_firstsold*(a.pm_zm+e.odometer/10000*a.pm_dr_ca) +
        (1-o.frac_firstsold)*
        (a.pm_zm+e.odometer/10000*a.pm_dr_fed))/
        (a.pm_zm+e.odometer/10000*a.pm_dr_baseline)
        AS pm_scaling
    FROM 
---
.def_veh_class_hd as d
            USING (Veh_Category_ID)
    INNER JOIN 
---
.ca_cert_fractions o
            ON (a.Age=o.Age) AND (o.hd_firstsold_class = d.hd_firstsold_class)
    INNER JOIN 
---
.hd_accrual_deter e
        ON (a.Age = e. Age AND a.Veh_Class_Deterioration = e.Veh_Class_Deterioration)
    WHERE a.model_year >=2014 AND a.model_year <2024;
    
---
 as CY, a.veh_category_id, a.veh_class_deterioration,
    a.age, a.fuel_id, a.my_range_hd, a.model_year, b.frac_firstsold_ACT_adjusted,
    a.HC_ZM+e.Odometer/10000*a.HC_DR AS HC_det,
    a.CO_ZM+e.Odometer/10000*a.CO_DR AS CO_det,
    b.frac_firstsold_ACT_adjusted*
        (a.nox_zm_ca+a.nox_zm_baseline*a.eir_nox_ca) +
        (1-b.frac_firstsold_ACT_adjusted)*
        (a.nox_zm_fed+a.nox_zm_baseline*a.eir_nox_fed)
        AS NOX_det,
    b.frac_firstsold_ACT_adjusted*(a.pm_zm+e.odometer/10000*a.pm_dr_ca) +
        (1-b.frac_firstsold_ACT_adjusted)*
        (a.pm_zm+e.odometer/10000*a.pm_dr_fed)
        AS PM_det,
    a.CO2_ZM+e.Odometer/10000*a.CO2_DR AS CO2_det,
    (b.frac_firstsold_ACT_adjusted*
        (a.nox_zm_ca+a.nox_zm_baseline*a.eir_nox_ca) +
        (1-b.frac_firstsold_ACT_adjusted)*
        (a.nox_zm_fed+a.nox_zm_baseline*a.eir_nox_fed))/
        (a.nox_zm_baseline+a.nox_zm_baseline*a.eir_nox_baseline)
        AS nox_scaling,
    (b.frac_firstsold_ACT_adjusted*(a.pm_zm+e.odometer/10000*a.pm_dr_ca) +
        (1-b.frac_firstsold_ACT_adjusted)*
        (a.pm_zm+e.odometer/10000*a.pm_dr_fed))/
        (a.pm_zm+e.odometer/10000*a.pm_dr_baseline)
        AS pm_scaling
    FROM 
---
.firstsold_temp b USING (veh_category_id, model_year, age)
    INNER JOIN 
---
.hd_accrual_deter e USING(veh_class_deterioration, age)
    WHERE a.model_year >=2024;
    
---
.hd_er_regs_2 a
        INNER JOIN 
---
.hd_base_emission_factor_dsl_swcv b USING (Model_Year)
        SET a.HC_det=b.HC, a.CO_det=b.CO, a.NOX_det=b.NOx*a.nox_scaling,
            a.PM_det=b.PM * a.pm_scaling,a.CO2_det=b.CO2
        WHERE a.veh_category_id=48;
        
---
.zmr_bw (INDEX idx(model_year, veh_class_brakewear))
        SELECT a.model_year, b.veh_class_brakewear, b.PM_ZM
        FROM 
---
.def_model_year a
        INNER JOIN 
---
.hd_bw_zmr b USING (my_range_hd_bw);
        
---
.hd_bw_emissionrates
        SELECT a.veh_category_id, a.veh_class_brakewear, b.model_year,
        b.pm_zm as PM_ER
        FROM 
---
.def_veh_class_hd a
        INNER JOIN 
---
.zmr_bw b ON (a.veh_class_brakewear = b.veh_class_brakewear);
        
---
2-deterioration done
---
.hd_er_regs_2 AS e
    INNER JOIN 
---
.def_calyr AS y
        ON e.CY=y.CalYr
    INNER JOIN 
---
.hd_dsl_fcf AS f
        ON f.Cyr_Sulfur_Schedule=y.Dsl_Sulfur_Schedule
    SET HC_det = HC_det *HC_FCF,  CO_det= CO_det*CO_FCF,
        NOX_det = NOX_det*NOX_FCF, PM_det = PM_det*PM_FCF,
        CO2_det = CO2_det*CO2_FCF
        WHERE ((f.Model_Year='pre 2007' and e.Model_Year<2007)
        OR  (f.Model_Year='2007+' and e.Model_Year>=2007));
    
---
3.fcf done
---
.run_abs_humidity
---

        CREATE TABLE 
---
.run_abs_humidity as
        SELECT t.PID,
        If(t.Temperature>=40,t.RHum*((-0.09132)+(0.01594)*t.Temperature+(-0.00029)*pow(t.Temperature,2)+(0.00000437)*pow(t.Temperature,3)),t.RHum*0.36196)
        AS AHum
        FROM 
---
.run_temp_rhum AS t;
        
---

            CREATE TABLE 
---
.run_abs_humidity as
            SELECT t.GAI, t.Month, t.Hour, t.Temperature,
            If(t.Temperature>=40,t.RHum*((-0.09132)+(0.01594)*t.Temperature+(-0.00029)*pow(t.Temperature,2)+(0.00000437)*pow(t.Temperature,3)),t.RHum*0.36196)
            AS AHum
            FROM 
---
.run_temp_rhum AS t;
            
---
.run_abs_humidity AS h SET h.AHum = 200 WHERE (((h.AHum)>200));
        
---
.hd_rhcf
---

                CREATE TABLE 
---
.hd_rhcf
                SELECT PID,
                    (1+(-0.0047)*(75-75))*(1+(-0.0026)*(AHum-75))/(1-0.0026*(75-75)) AS RHCF
                FROM 
---
.run_abs_humidity;
                
---
.hd_rhcf
                SELECT PID, 1 AS RHCF
                FROM 
---
.hd_rhcf
            SELECT GAI, 15 as Month, Hour,
                AVG((1+(-0.0047)*(75-75))*(1+(-0.0026)*(AHum-75))/(1-0.0026*(75-75))) AS RHCF
            FROM 
---
.run_abs_humidity a
            WHERE a.month<=12
            GROUP BY GAI, Hour;
            
---
.hd_rhcf
            SELECT GAI, Month, Hour,
                (1+(-0.0047)*(75-75))*(1+(-0.0026)*(AHum-75))/(1-0.0026*(75-75)) AS RHCF
            FROM 
---
.run_abs_humidity;
            
---
.emissionrates4_rhcf
---
h.GAI, h.Month,
---

    CREATE  TABLE 
---
.emissionrates4_rhcf
    SELECT e.CY, 
---
 e.Model_Year, e.Age,
        e.Veh_Category_ID, e.Veh_Class_Deterioration,
        h.
---
,
        HC_det as HC,  CO_det as CO,
    NOX_det*RHCF as NOx, PM_det as PM,CO2_det as CO2
    FROM 
---
.hd_er_regs_2 AS e,
    
---
.hd_rhcf AS h;
    
---
4.rhcf done
---
.hd_spd_cf_rf
---
.hd_spd_cf_rf
    SELECT * FROM 
---
.hd_spd_cf
    
---
.reflash_cf
---
.reflash_cf
        SELECT a.Veh_Class_ER, a.Model_Year, c.Speed_Bin,
            (1+a.Reflashable_Fraction * b.Reflash_Rate * c.HC) as HC_rcf,
            (1+a.Reflashable_Fraction * b.Reflash_Rate * c.CO) as CO_rcf,
            (1+a.Reflashable_Fraction * b.Reflash_Rate * c.NOx) as NOx_rcf,
            (1+a.Reflashable_Fraction * b.Reflash_Rate * c.PM) as PM_rcf,
            (1+a.Reflashable_Fraction * b.Reflash_Rate * c.CO2) as CO2_rcf
        FROM 
---
.hd_reflashable_fraction as a,
            
---
.hd_reflash_phase_in_rate as b,
            
---
.hd_reflash_diff as c
        WHERE b.CalYr= 
---
.hd_spd_cf_rf as a
        INNER JOIN 
---
.reflash_cf as b
            USING (Veh_Class_ER, Model_Year, Speed_Bin)
        SET HC_scf = HC_scf * HC_rcf, CO_scf = CO_scf * CO_rcf,
            NOx_scf = NOx_scf * NOx_rcf, PM_scf = PM_scf * PM_rcf,
            CO2_scf = CO2_scf * CO2_rcf;
        
---
.hd_running_er
---
e.GAI, e.Month,
---
.hd_running_er
        SELECT e.CY, 
---
 d.Veh_Category_ID,
            e.Model_Year, e.Age,e.
---
, s.Speed_Bin,
            HC * s.HC_scf as HC, CO * s.CO_scf as CO,
            NOx * s.NOx_scf as NOx, PM * s.PM_scf as PM,
            CO2 * s.CO2_scf as CO2
        FROM 
---
.emissionrates4_rhcf AS e
        INNER JOIN 
---
.def_veh_class_hd as d
        USING (veh_category_id)
        INNER JOIN 
---
.hd_spd_cf_rf as s
        USING (Veh_Class_ER, Model_Year)
        WHERE e.Veh_Category_ID in (
---
)
        
---
Veh_Category_ID
---
Model_Year
---
Speed_Bin
---
.hd_bw_emissionrates_final
            SELECT e.Veh_Category_ID,
                e.Model_Year, s.Speed_Bin, PM_ER * s.PM_scf as PM
            FROM 
---
.hd_bw_emissionrates AS e
            INNER JOIN 
---
.def_model_year as a
                ON (a.model_year = e.model_year)
            INNER JOIN 
---
.hd_bw_scf as s
            USING (veh_class_brakewear, my_range_hd_bw)
            WHERE Veh_Category_ID in (
---

            
---
 UPDATE 
---
.hd_running_er a
            INNER JOIN 
---
.arb_tractor_trailer_reduction b
            USING (Model_Year, Speed_Bin)
            SET a.CO2 = a.CO2*(1-b.tractor_trailor_reduction)
            WHERE b.Cal_Year= 
---
 and a.Veh_Category_ID in 
---
;
            
---
.hd_running_er a
                INNER JOIN 
---
.epa_ghg_container_reduction b
                USING (Model_Year, Speed_Bin)
                SET a.CO2 = a.CO2*(1-b.container_reduction)
                WHERE a.Veh_Category_ID in 
---
;
                
---
.hd_spd_cf_hr
---
.hd_spd_cf_rf_veh
---
.hd_spd_cf_rf_veh
            (INDEX idx (veh_category_id, model_year),
             INDEX idx2 (veh_category_id, speed_bin))
        SELECT distinct s.*, d.veh_category_id
        FROM 
---
.hd_spd_cf_rf s
        INNER JOIN 
---
.def_veh_class_hd d
            USING (veh_class_er)
        WHERE d.veh_category_id in (
---
);
        
---
.hd_spd_cf_bw_veh
            (INDEX idx (veh_category_id, model_year),
             INDEX idx2 (veh_category_id, speed_bin))
        SELECT distinct s.*, a.model_year, d.veh_category_id
        FROM 
---
.hd_bw_scf s
        INNER JOIN 
---
.def_veh_class_hd d
            USING (veh_class_brakewear)
        INNER JOIN 
---
.def_model_year a
            USING (my_range_hd_bw)
        WHERE d.veh_category_id in (
---
.hd_spd_cf_rf_veh a
            INNER JOIN 
---
.arb_tractor_trailer_reduction b
            USING (Model_Year, Speed_Bin)
            SET a.CO2_scf = a.CO2_scf*(1-b.tractor_trailor_reduction)
            WHERE b.Cal_Year= 
---
.epa_ghg_container_reduction b
            USING (Model_Year, Speed_Bin)
            SET a.CO2_scf = a.CO2_scf*(1-b.container_reduction)
            WHERE a.Veh_Category_ID in 
---
.hd_spd_cf_hr (INDEX idx(veh_class_er, veh_category_id, model_year, hour))
            SELECT a.veh_class_er, a.veh_category_id, a.model_year, b.hour,
                SUM(a.hc_scf * b.area_speed_fraction)/100 AS hc_scf,
                SUM(a.co_scf * b.area_speed_fraction)/100 AS co_scf,
                SUM(a.nox_scf * b.area_speed_fraction)/100 AS nox_scf,
                SUM(a.pm_scf * b.area_speed_fraction)/100 AS pm_scf,
                SUM(a.co2_scf * b.area_speed_fraction)/100 AS co2_scf
            FROM 
---
.computed_area_speed_frac_hd b
                USING (veh_category_id, speed_bin)
            GROUP BY a.veh_class_er, a.veh_category_id, a.model_year, b.hour;
            
---
.hd_spd_cf_hr_bw
            (INDEX idx(veh_class_brakewear, veh_category_id, model_year, hour))
            SELECT a.veh_class_brakewear, a.veh_category_id, a.model_year, b.hour,
                SUM(a.pm_scf * b.area_speed_fraction)/100 AS pm_scf
            FROM 
---
.hd_spd_cf_bw_veh a
            INNER JOIN 
---
.computed_area_speed_frac_hd b
                USING (veh_category_id, speed_bin)
            GROUP BY a.veh_class_brakewear, a.veh_category_id, a.model_year, b.hour;
            
---
.hd_spd_cf_hr (INDEX idx(veh_class_er, veh_category_id, model_year, hour))
            SELECT a.veh_class_er, a.veh_category_id, a.model_year,b.hour,
            SUM(a.hc_scf * b.area_speed_fraction)/100 AS hc_scf,
            SUM(a.co_scf * b.area_speed_fraction)/100 AS co_scf,
            SUM(a.nox_scf * b.area_speed_fraction)/100 AS nox_scf,
            SUM(a.pm_scf * b.area_speed_fraction)/100 AS pm_scf,
            SUM(a.co2_scf * b.area_speed_fraction)/100 AS co2_scf
            From 
---
.def_veh_class_hd  d USING (veh_category_id)
            INNER JOIN 
---
.hd_area_speed_frac b ON (d.veh_vocation=b.veh_vocation and a.speed_bin=b.speed_bin)
            GROUP BY a.veh_class_er,a.veh_category_id, a.model_year,b.hour;
            
---
.hd_spd_cf_hr_bw
            (INDEX idx(veh_class_brakewear, veh_category_id, model_year, hour))
            SELECT a.veh_class_brakewear, a.veh_category_id, a.model_year,b.hour,
            SUM(a.pm_scf * b.area_speed_fraction)/100 AS pm_scf
            From 
---
.hd_area_speed_frac b ON (d.veh_vocation=b.veh_vocation and a.speed_bin=b.speed_bin)
            GROUP BY a.veh_class_brakewear,a.veh_category_id, a.model_year,b.hour;
            
---
.hd_running_er
        SELECT e.CY, e.GAI, e.Month, e.Veh_Category_ID,
        e.Model_Year, e.Age,e.Hour,
        HC * s.HC_scf as HC, CO * s.CO_scf as CO,
        NOx * s.NOx_scf as NOx, PM * s.PM_scf as PM,
        CO2 * s.CO2_scf as CO2
        FROM 
---
.def_veh_class_hd as d
        USING (Veh_Category_ID)
        INNER JOIN 
---
.hd_spd_cf_hr as s
        on (e.Veh_Category_ID = s.Veh_Category_ID)
        and (e.Model_Year=s.Model_Year) and (e.hour=s.hour)
        WHERE e.Veh_Category_ID in (
---
.hd_bw_emissionrates_final
        SELECT e.Veh_Category_ID,
        e.Model_Year, s.Hour,
        e.PM_ER * s.PM_scf as PM
        FROM 
---
.hd_bw_emissionrates AS e
        INNER JOIN 
---
.hd_spd_cf_hr_bw as s
        on (e.Veh_Category_ID = s.Veh_Category_ID)
        and (e.Model_Year=s.Model_Year)
        WHERE e.Veh_Category_ID in (
---

            INSERT INTO 
---
.hd_running_er
            SELECT e.CY, e.GAI, e.Month, d.Veh_Category_ID,
            e.Model_Year, e.Age,e.Hour,
            HC * s.HC_scf as HC, CO * s.CO_scf as CO,
            NOx * s.NOx_scf as NOx, PM * s.PM_scf as PM,
            CO2 * s.CO2_scf as CO2
            FROM 
---
.emissionrates4_rhcf AS e
            INNER JOIN 
---
.def_veh_class_hd d USING(veh_category_id)
            INNER JOIN 
---
.hd_spd_cf_rf as s
            on d.Veh_Class_ER = s.Veh_Class_ER and e.Model_Year=s.Model_Year
            WHERE d.EMFAC_HD_Category='PTO' and s.Speed_Bin = 20;
            
---
6.scf applied 
---
.ng_swcv_er_rhcf
---
.ng_swcv_er_rhcf (INDEX idx (Model_Year))
            SELECT 
---
 a.VCC,a.Model_Year,
                h.
---
,
                a.HC,a.CO,
                a.NOX * ((h.RHCF *1.8077) -0.8077) as NOx,
                a.PM, a.CO2
            FROM  
---
.hd_base_emission_factor_ng_swcv AS a,
            
---
.hd_rhcf AS h
            
---
.ng_swcv_runex_er
---

                    CREATE TABLE 
---
.ng_swcv_runex_er (INDEX idx (Model_Year, 
---
,Speed_Bin))
                    SELECT  a.VCC, a.Model_Year,
                    a.
---
, s.Speed_Bin,
                    HC * s.HC_scf as HC, CO * s.CO_scf as CO,
                    NOx * s.NOx_scf as NOx, PM * s.PM_scf as PM,
                    CO2 * s.CO2_scf as CO2
                    FROM 
---
.ng_swcv_er_rhcf AS a
                    INNER JOIN 
---
.def_model_year b USING (Model_Year)
                    INNER JOIN 
---
.hd_spd_cf_ng as s
                    ON b.MY_Range_NG_SWCV=s.MY_Range
                    
---
;
                    
---
.ng_swcv_runex_er
                    (INDEX idx (Model_Year, 
---
.hd_spd_cf_ng as s
                    ON b.MY_Range_NG_SWCV=s.MY_Range;
                    
---
.hd_spd_cf_ng_hr
---
.hd_spd_cf_ng_hr
                    SELECT a.VCC,a.MY_Range,b.hour,
                        SUM(a.HC_scf * b.Area_Speed_Fraction)/100 AS HC_scf,
                        SUM(a.CO_scf * b.Area_Speed_Fraction)/100 AS CO_scf,
                        SUM(a.NOx_scf * b.Area_Speed_Fraction)/100 AS NOx_scf,
                        SUM(a.PM_scf * b.Area_Speed_Fraction)/100 AS PM_scf,
                        SUM(a.CO2_scf * b.Area_Speed_Fraction)/100 AS CO2_scf
                    FROM 
---
.hd_spd_cf_ng as a
                    INNER JOIN 
---
.computed_area_speed_frac_hd as b
                        USING (speed_bin)
                    WHERE b.veh_category_id = 48
                    GROUP BY a.VCC,a.MY_Range, b.hour;
                    
---
.hd_area_speed_frac b ON (a.Speed_Bin=b.Speed_Bin)
                    WHERE b.veh_vocation="T7 SWCV"
                    GROUP BY a.VCC,a.MY_Range,b.hour;
                    
---
.ng_swcv_runex_er  (INDEX idx (Model_Year, Hour))
                SELECT  a.VCC, a.Model_Year,
                    a.Hour,
                    HC * s.HC_scf as HC, CO * s.CO_scf as CO,
                    NOx * s.NOx_scf as NOx, PM * s.PM_scf as PM,
                    CO2 * s.CO2_scf as CO2
                FROM 
---
.ng_swcv_er_rhcf AS a
                INNER JOIN 
---
.def_model_year b USING (Model_Year)
                INNER JOIN 
---
.hd_spd_cf_ng_hr as s
                ON b.MY_Range_NG_SWCV=s.MY_Range and a.hour=s.hour;
                
---
.ng_er_base
---
.ng_er_base (INDEX idx (model_year))
            SELECT b.model_year, a.vehicle_rank,
            a.co2_2010 * (1 - b.frac) + a.co2_low * b.frac AS co2,
            a.nox_2010 * (1 - b.frac) + a.nox_low * b.frac AS nox,
            a.hc_2010 * (1 - b.frac) + a.hc_low * b.frac  AS hc,
            a.co_2010 * (1 - b.frac) + a.co_low * b.frac  AS co,
            a.pm_2010* (1 - b.frac) + a.pm_low * b.frac  AS pm
            FROM 
---
.t6_t7_cng_er a,
            
---
.low_nox_sales_frac b;
            
---
.ng_er_rhcf
---
e.GAI,
---
.ng_er_rhcf (INDEX idx (model_year))
            SELECT
                
---
 AS cy,
---
, a.model_year,a.vehicle_rank,
                a.co2,
                a.nox * ((e.rhcf *1.8077) -0.8077) AS nox,
                a.hc,a.co,
                a.pm
            FROM  
---
.ng_er_base AS a,
            
---
.hd_rhcf AS e
            
---
.ng_scf
---
.ng_scf (INDEX idx (model_year,speed_bin))
            SELECT
                a.veh_vocation, a.veh_category_id, a.vehicle_rank,b.model_year,a.speed_bin,
                a.co2_2010*(1- b.frac) + a.co2_low*b.frac AS co2_scf,
                a.nox_2010*(1- b.frac) + a.nox_low*b.frac AS nox_scf,
                a.hc_2010*(1- b.frac)+ a.hc_low*b.frac AS hc_scf,
                a.co_2010*(1- b.frac)+ a.co_low*b.frac AS co_scf,
                a.pm_2010*(1- b.frac)+ a.pm_low*b.frac AS pm_scf
            FROM 
---
.t6_t7_cng_scf a,
            
---
Veh_Vocation
---
.ng_runex_er (PRIMARY KEY (veh_category_id, model_year, 
---
, speed_bin))
                    SELECT
                        a.model_year,
                        a.
---
, b.speed_bin,a.vehicle_rank,c.veh_category_id,
                        a.co2 * b.co2_scf AS co2,
                        a.nox * b.nox_scf AS nox,
                        a.hc * b.hc_scf AS hc,
                        a.co * b.co_scf AS co,
                        a.pm * b.pm_scf AS pm
                    FROM 
---
.ng_er_rhcf AS a
                    INNER JOIN 
---
.def_veh_class_hd c
                        ON a.vehicle_rank=c.veh_class_er_ng
                    INNER JOIN 
---
.ng_scf b
                        USING (model_year,veh_category_id)
                    
---
.ng_runex_er
---
.ng_scf b
                        USING (model_year,veh_category_id)
                    WHERE c.veh_category_id IN (
---
);
                    
---
.ng_spd_cf_hr
---
.ng_spd_cf_hr (PRIMARY KEY (model_year, hour, veh_category_id))
                    SELECT
                        a.model_year, b.hour, a.veh_category_id,
                        SUM(a.co2_scf * b.area_speed_fraction)/100 AS co2_scf,
                        SUM(a.nox_scf * b.area_speed_fraction)/100 AS nox_scf,
                        SUM(a.hc_scf  * b.area_speed_fraction)/100 AS hc_scf,
                        SUM(a.co_scf  * b.area_speed_fraction)/100 AS co_scf,
                        SUM(a.pm_scf  * b.area_speed_fraction)/100 AS pm_scf
                    FROM 
---
.ng_scf as a
                    INNER JOIN 
---
.computed_area_speed_frac_hd as b
                        USING (veh_category_id, speed_bin)
                    WHERE
                        b.veh_category_id <> 48
                    GROUP BY a.model_year, a.veh_category_id, b.hour;
                    
---
.ng_spd_cf_hr (PRIMARY KEY (model_year, hour, veh_category_id))
                    SELECT
                        a.model_year, b.hour, a.veh_category_id,
                        SUM(a.hc_scf  * b.area_speed_fraction)/100 AS hc_scf,
                        SUM(a.co_scf  * b.area_speed_fraction)/100 AS co_scf,
                        SUM(a.nox_scf * b.area_speed_fraction)/100 AS nox_scf,
                        SUM(a.pm_scf  * b.area_speed_fraction)/100 AS pm_scf,
                        SUM(a.co2_scf * b.area_speed_fraction)/100 AS co2_scf
                        FROM 
---
.ng_scf AS a
                        INNER JOIN 
---
.hd_area_speed_frac b
                            ON (a.veh_vocation=b.veh_vocation
                                AND a.speed_bin=b.speed_bin)
                        WHERE a.veh_category_id <> 48
                        GROUP BY a.model_year, b.hour, a.veh_category_id;
                    
---
.ng_runex_er (PRIMARY KEY (veh_category_id, model_year, hour))
                SELECT
                    a.model_year, a.hour, s.veh_category_id,
                    co2 * s.co2_scf AS co2,
                    nox * s.nox_scf AS nox,
                    hc  * s.hc_scf  AS hc,
                    co  * s.co_scf  AS co,
                    pm  * s.pm_scf  AS pm
                FROM 
---
.ng_er_rhcf AS a
                INNER JOIN 
---
.def_veh_class_hd b
                    ON a.vehicle_rank=b.veh_class_er_ng
                INNER JOIN 
---
.ng_spd_cf_hr AS s
                    ON s.model_year = a.model_year AND
                       s.hour = a.hour AND
                       s.veh_category_id = b.veh_category_id
                
---
.emissionrates1_odo_warranty
---
.warranty_scalars
---
```

#### `<module>.hd_start_er(mySQL, myScen, calyr, veh_list, myr_sql, gai)`

```sql

    hd_start_er() computes start NOx emissions per day per vehicle for MY2010+ HDTs.
    NOx start emission occurs when the truck SCR (my 2010 and later) is not fully warmed up.
    The start per day emission rate is the sum of cold and warm start in a day,
    where,
        HD warm start er per day= HD_start_ber_warm *number of warm starts per day
        HD cold start er per day= HD_start_ber_cold *number of cold starts per day

    Currently this emission rate do not vary with cyr, region or hour.
    
---
calc_hd_emission_rates.hd_start_er
---
%s.hd_start_er
---
Emission Rates
---

            CREATE TABLE 
---
.hd_start_er
            SELECT h.Veh_Category_ID, a.Model_Year, a.time_off,
            a.nox_hd_strex as NOx_start
            FROM 
---
.def_veh_class_hd as h
            INNER JOIN 
---
.hd_start_emission_factor as a USING (Veh_Class_ER)
            WHERE Veh_Class_ID IS NOT NULL
            AND Veh_Category_ID in (
---

            
---
.hd_start_er
            SELECT h.Veh_Category_ID, a.Model_Year, t.hour,
            sum(t.time_off_freq*a.nox_hd_strex) as NOx_start
            FROM 
---
.hd_time_off_freq_by_hour as t on h.veh_vocation=t.veh_vocation
            INNER JOIN 
---
.hd_start_emission_factor as a USING (Veh_Class_ER,time_off)
            WHERE Veh_Class_ID IS NOT NULL
            AND Veh_Category_ID in (
---

            group by Veh_Category_ID, a.Model_Year,t.hour;
            
---
.hd_start_er
---
Veh_Category_ID
---
Model_Year
---
HD start er completed. 
---
```

#### `<module>.hd_idle_er(mySQL, myScen, calyr, myr_where_sql)`

```sql
calc_hd_emission_rates.hd_idle_er
---
%s.hd_idle_er_1
---

            CREATE TABLE 
---
.hd_idle_er_1
            SELECT e.Veh_Class_ER, e.MY_Range_Idle,a.Model_Year,
            
---
 as month,
            HC_IDLE*0.61+0.39*(0.58*HC_Summer+0.42*HC_winter) As HC,
            CO_IDLE*0.61+0.39*(0.58*CO_Summer+0.42*CO_winter) as CO,
            NOX_IDLE*0.61+0.39*(0.58*NOX_Summer+0.42*NOX_winter) as NOx,
            PM_IDLE*0.61+0.39*(0.58*PM_Summer+0.42*PM_winter) as PM,
            CO2_IDLE*0.61+0.39*(0.58*CO2_Summer+0.42*CO2_winter) as CO2
            FROM 
---
.hd_idle_emission_factor e
            INNER JOIN 
---
.hd_high_idle_summer s USING (Veh_Class_ER, MY_Range_Idle)
            INNER JOIN 
---
.hd_high_idle_winter w USING (Veh_Class_ER, MY_Range_Idle)
            INNER JOIN 
---
.def_model_year a USING(MY_Range_Idle)
            
---
;
            
---
 as month,
            HC_IDLE*0.61+0.39*HC_Winter As HC,
            CO_IDLE*0.61+0.39*CO_Winter as CO,
            NOX_IDLE*0.61+0.39*NOX_Winter as NOx,
            PM_IDLE*0.61+0.39*PM_Winter as PM,
            CO2_IDLE*0.61+0.39*CO2_Winter as CO2
            FROM 
---
.hd_high_idle_winter s USING (Veh_Class_ER, MY_Range_Idle)
            INNER JOIN 
---
 as month,
            HC_IDLE*0.61+0.39*HC_Summer As HC,
            CO_IDLE*0.61+0.39*CO_Summer as CO,
            NOX_IDLE*0.61+0.39*NOX_Summer as NOx,
            PM_IDLE*0.61+0.39*PM_Summer as PM,
            CO2_IDLE*0.61+0.39*CO2_Summer as CO2
            FROM 
---
%s.hd_idle_er
---

        CREATE TABLE 
---
.hd_idle_er
        SELECT e.Veh_Class_ER,e.Model_Year, e.month,
        HC*HC_FCF as HC,  CO*CO_FCF as CO,
        NOX*NOX_FCF as NOX, PM*PM_FCF as PM,
        CO2*CO2_FCF as CO2
        FROM 
---
.hd_idle_er_1 AS e, (Select * from 
---
.hd_dsl_fcf f
        INNER JOIN 
---
.def_calyr y
        ON f.Cyr_Sulfur_Schedule=y.Dsl_Sulfur_Schedule
        WHERE y.Calyr = 
---
) as f
        WHERE ((f.Model_Year='pre 2007' and e.Model_Year<2007)
           OR  (f.Model_Year='2007+' and e.Model_Year>=2007));
        
---
HD idle er completed.
---
```

### `calc_phev.pyc`

#### `<module>.phev_activity(mySQL, myScen, veh_list, cyr_list, gai_list, myr_sql)`

```sql
calc_phev.phev_activity
---
* d.ld_fuel_matching_scalar
---
INNER JOIN 
---
.fuel_use d ON a.cyr = d.cal_year
---
.phev_activity_baseline
---

        CREATE TABLE 
---
.phev_activity_baseline
        SELECT a.cyr, a.gai, a.veh_class_id, a.model_year, a.fuel_id, a.vcc,
            a.total_pop * b.blendfrac AS total_pop_blend,
            a.total_pop * (1 - b.blendfrac) AS total_pop_nonblend,
            a.vmt * ((b.uf_blended * b.blendfrac) + (b.uf_nonblended * (1 - b.blendfrac))) 
---
 AS evmt,
            a.vmt * ((1 - b.uf_blended) * b.blendfrac + (1 - b.uf_nonblended)*(1 - b.blendfrac)) 
---
 AS gvmt
        FROM 
---
 a
        INNER JOIN 
---
.phev_fuf_blendfrac3 b
            USING (model_year, veh_class_id)
        
---

        WHERE
            a.cyr IN (
---
)
            AND a.gai IN (
---
)
            AND a.veh_class_id IN (
---
)
            
---

            AND a.fuel_id = 5;
        
---
model_year
---
veh_class_id
---
.phev_vmt
---
.phev_vmt
            (INDEX idx (cyr, gai, veh_class_id, model_year)) AS
        SELECT a.cyr, a.gai, a.veh_class_id, a.model_year, a.fuel_id, a.vcc, b.hour,
            a.gvmt
            * IF(b.vmt_run_freq = 0,
                 
---
,
                 b.vmt_run_freq) / 100 / c.operation_days AS gvmt,
            a.evmt
            * IF(b.vmt_run_freq = 0,
                 
---
,
                 b.vmt_run_freq) / 100 / c.operation_days AS evmt
        FROM 
---
.phev_activity_baseline a
        INNER JOIN 
---
.vmt_hour_distribution b USING (vcc)
        INNER JOIN 
---
.def_veh_classification_code c USING (vcc)
        WHERE a.gvmt <> 0;
        
---
.phev_trips
---
.phev_trips
            (INDEX idx(cyr, gai, vcc, model_year, hour))
        SELECT a.cyr, a.gai, a.veh_class_id, a.model_year, a.fuel_id, a.vcc,
            b.blended, b.firststart, c.hour,
            a.total_pop_blend * d.adjustment_scalar * c.start_run_freq / 100 * b.vehicle_start AS trips
        FROM 
---
.phev_start_hour_distribution c
        INNER JOIN 
---
.phev_veh_start b USING (vcc, blended, firststart)
        INNER JOIN 
---
.phev_activity_baseline a USING (vcc)
        INNER JOIN 
---
.veh_start_adjustment d
            ON a.cyr = d.cyr AND
               a.veh_class_id = d.veh_class_id
        WHERE c.blended = "Y";
        
---

        INSERT INTO 
---
.phev_trips
        SELECT a.cyr, a.gai, a.veh_class_id, a.model_year, a.fuel_id, a.vcc,
            b.blended, b.firststart, c.hour,
            a.total_pop_nonblend * c.start_run_freq / 100 * b.vehicle_start AS trips
        FROM 
---
.phev_activity_baseline a USING (vcc)
        WHERE c.blended = "N";
        
---
```

#### `<module>.phev_time_off_frac(mySQL)`

```sql
calc_phev.phev_time_off_frac
---
.phev_time_off_freq_sum_by_hour
---
 CREATE TABLE 
---
.phev_time_off_freq_sum_by_hour
            SELECT Veh_Class_ID, Fuel_ID, Blended, FirstStart, Hour, sum(Time_Off_Freq) AS Hour_Freq
            FROM 
---
.phev_time_off_freq
            GROUP BY Veh_Class_ID, Fuel_ID, Blended, FirstStart, Hour;
        
---
 DELETE FROM 
---
.phev_time_off_freq_sum_by_hour WHERE Hour_Freq=0;
---
.phev_time_off_freq_hour
---
.phev_time_off_freq_hour
            SELECT a.Veh_Class_ID, a.Fuel_ID, a.Blended, a.FirstStart, a.Hour, a.Time_off_ID, a.Time_off,
            Time_Off_Freq/Hour_Freq AS Time_off_freq
            FROM  
---
.phev_time_off_freq a INNER JOIN 
---
.phev_time_off_freq_sum_by_hour b
            USING (Veh_Class_ID, Fuel_ID, Blended, FirstStart, Hour);
        
---
```

#### `<module>.calc_phev_rates(mySQL, myScen, calyr)`

```sql
calc_phev.calc_phev_rates
---
a.speed_bin, 
---
 AND b.model_year IN (
---
.phev_ber
---
 CREATE TABLE 
---
.phev_ber AS
            SELECT b.Model_Year, a.Veh_Class_ID, a.Blended, a.VCC, a.Fuel_ID, a.Pol_ID, a.Mode_ID, a.X0*a.Scalar AS BER
            FROM 
---
.phev_exhaust_ber a INNER JOIN 
---
.tmp_cy_my b
            WHERE Reg_Type = "Flat" AND b.Model_Year >= a.Model_Year_First AND b.Model_Year <= a.Model_Year_Last
            
---
 AND a.Veh_Class_ID IN (
---
);
        
---
Mode_ID
---
 UPDATE 
---
.phev_ber AS a
            INNER JOIN 
---
.computed_fcf_gas AS b
            USING (Pol_ID)
            SET BER = BER * b.Fuel_CF_Gas
            WHERE Tech_Group_ID = 31;
        
---
.phev_ber_2
---
.phev_ber_2
            SELECT a.*, h.PID
            FROM 
---
.phev_ber AS a
            INNER JOIN (SELECT DISTINCT PID FROM 
---
.run_temp_rhum) AS h
            WHERE Mode_ID = 5;
        
---
Pol_ID
---
UPDATE 
---
.phev_ber_2 AS a
                INNER JOIN 
---
.computed_accf AS b
                USING (Veh_Class_ID, Model_Year, Pol_ID, PID)
                SET BER = BER * b.ACCF
                WHERE a.pol_id = 2 ;
            
---
.computed_accf AS b
                USING (Veh_Class_ID, Model_Year, Pol_ID, PID)
                SET BER = BER + b.ACFTEMP
                WHERE a.pol_id = 10 ;
            
---
.computed_trhcf AS b
                USING (Pol_ID, Mode_ID, PID)
                SET BER = BER * b.TRHCF
                WHERE b.Tech_Group_ID = 31;
            
---
Emissions
---
.phev_scf_data_5mph
---
.phev_emission_rate_exh
---

                CREATE TABLE 
---
.phev_emission_rate_exh
                    (INDEX (model_year, vcc, hour, process_id, speed_bin))
                SELECT 
---
 AS cal_year, a.model_year, a.veh_class_id, a.vcc,
                    a.fuel_id, a.pol_id, 1 AS process_id, a.pid AS hour,
                    c.speed_bin, (a.ber * c.scf) AS ber
                FROM 
---
.phev_ber_2 a
                INNER JOIN 
---
.phev_scf_data_5mph c
                    USING (vcc, pol_id, mode_id)
                WHERE a.blended = "Y";
                
---
.phev_computed_scf
---
.phev_computed_scf
                SELECT a.veh_class_id, a.vcc, a.pol_id, a.mode_id, c.hour AS
                    pid, SUM(a.scf * c.area_speed_fraction)/100 AS scf
                FROM 
---
.phev_scf_data_5mph a
                INNER JOIN 
---
.computed_area_speed_frac_ld c
                    USING (veh_class_id, speed_bin)
                GROUP BY a.veh_class_id, a.vcc, a.pol_id, a.mode_id, pid
                
---
CREATE TABLE 
---
.phev_emission_rate_exh (INDEX (model_year, vcc, hour, process_id))
                    SELECT 
---
 AS cal_year, a.model_year, a.veh_class_id, a.vcc, a.fuel_id, a.pol_id, 1 AS process_id,
                    a.pid AS hour, (a.ber * c.scf) AS ber
                    FROM 
---
.phev_ber_2 a
                    INNER JOIN 
---
.phev_computed_scf c
                    USING (veh_class_id, vcc, pol_id, mode_id, pid) WHERE a.Blended = "Y";
                
---
.phev_runex_HC_temp
---
.phev_runex_HC_temp (index idx(model_year, veh_class_id, process_id))
                    SELECT *, 1 AS cat_id FROM 
---
.phev_emission_rate_exh
                    WHERE pol_id = 1;
                
---
 INSERT INTO 
---
.phev_emission_rate_exh
                    SELECT a.cal_year, a.model_year, a.veh_class_id, a.vcc, a.fuel_id, b.pol_id, a.process_id, a.hour,
---
 (b.factor*a.ber) AS ber
                    FROM 
---
.hc_exh_gas_spec b INNER JOIN 
---
.phev_runex_HC_temp a USING (cal_year)
                    WHERE b.cat_id = 1 AND b.process_id = 1;
                
---
.phev_emission_rate_exh
                    SELECT a.cal_year, a.model_year, a.veh_class_id, a.vcc, a.fuel_id, 11 AS pol_id, a.process_id, a.hour, 
---
 0.15*power(a.ber,0.8644) AS ber
                    FROM 
---
.phev_runex_HC_temp a;
                
---
.phev_emission_rate_exh
                    SELECT a.cal_year, a.model_year, a.veh_class_id, a.vcc, a.fuel_id, 15 AS pol_id, a.process_id, a.hour, 
---
 0.0612 * POWER(a.ber, 0.6973) AS ber
                    FROM 
---
.phev_emission_rate_exh a
                    WHERE a.pol_id = 3;
                
---
AND c.speed_bin IN (
---
.phev_emission_rate_exh
                (INDEX (model_year, vcc, pol_id, process_id, pid, speed_time))
                SELECT 
---
 AS cal_year, a.model_year, a.veh_class_id, a.vcc, a.fuel_id, a.pol_id, 1 AS process_id,
                a.pid, c.speed_bin as speed_time, (a.ber * c.scf) AS ber
                FROM 
---
.phev_scf_data_5mph c USING (vcc, pol_id, mode_id)
                WHERE a.Blended = "Y" 
---
;
            
---
.phev_emission_rate_exh
                    SELECT a.cal_year, a.model_year, a.veh_class_id, a.vcc, a.fuel_id, b.pol_id, a.process_id, a.pid, a.speed_time, (b.factor*a.ber) AS ber
                    FROM 
---
.phev_emission_rate_exh
                    SELECT a.cal_year, a.model_year, a.veh_class_id, a.vcc, a.fuel_id, 11 AS pol_id, a.process_id, a.pid, a.speed_time, 0.15*power(a.ber,0.8644) AS ber
                    FROM 
---
.phev_emission_rate_exh
                    SELECT a.cal_year, a.model_year, a.veh_class_id, a.vcc, a.fuel_id, 15 AS pol_id, a.process_id, a.pid, a.speed_time, 0.0612 * POWER(a.ber, 0.6973) AS ber
                    FROM 
---
.phev_spd_frac
---
.phev_spd_frac (INDEX idx (hour,veh_class_id, vcc,speed_bin,model_year))
        SELECT a.hour, a.veh_class_id, 5 AS fuel_id, a.speed_bin, b.model_year, c.vcc,
        SUM(a.area_speed_fraction*((1-b.UF_Blended)*b.BlendFrac+(1-b.UF_Nonblended)*(1-b.BlendFrac))/100
        + (b.UF_Blended*b.BlendFrac+b.UF_Nonblended*(1-b.BlendFrac))*d.evmt_frac) AS phev_frac
        FROM 
---
.computed_area_speed_frac_ld a
        INNER JOIN 
---
.phev_fuf_blendfrac3 b USING (veh_class_id)
        INNER JOIN 
---
.def_veh_classification_code c USING (veh_class_id)
        INNER JOIN 
---
.bev_phev_econs d USING (vcc, speed_bin)
        WHERE c.fuel_id = 5 AND d.type = "PHEV" AND a.veh_class_id < 5 
---
 AND a.veh_class_id IN (
---
) AND b.model_year <= 
---

        GROUP BY a.hour, a.veh_class_id, a.speed_bin, b.model_year, c.vcc;
        
---
```

#### `<module>.phev_start_soak_temp_cf(mySQL, myScen, calyr)`

```sql
calc_phev.phev_start_soak_temp_cf
---
.phev_soak_cf
---
 CREATE TABLE 
---
.phev_soak_cf (INDEX idx(Veh_Class_ID,TIME_OFF_ID, Blended))
            SELECT a.Veh_Class_ID, a.Pol_ID, a.Blended, b.TIME_OFF_ID, b.TIME_OFF,
            IF(b.TIME_OFF>=720, 1, (a.A0+a.A1*b.Time_Off)) AS t_off_soak_cf
            FROM  
---
.phev_soakcf_coefficients a
            JOIN 
---
.def_time_off b
            WHERE ((HighLow_ID=1 AND b.TIME_OFF<=bound) OR (HighLow_ID=2 AND b.TIME_OFF>bound));
        
---
Emissions
---
.phev_computed_soak_cf
---
.phev_computed_soak_cf (INDEX idx(Veh_Class_ID,Pol_ID,Fuel_ID, Blended))
                SELECT a.Veh_Class_ID, a.Pol_ID, a.Blended, b.Fuel_ID, b.FirstStart, b.Hour, SUM(a.t_off_soak_cf*b.Time_Off_Freq) AS soak_cf_wghtd
                FROM  
---
.phev_soak_cf a INNER JOIN 
---
.phev_time_off_freq_hour b
                USING (TIME_OFF_ID, veh_class_id, blended)
                GROUP BY Veh_Class_ID, Blended, Pol_ID, b.FirstStart, b.fuel_ID, Hour;
            
---
.phev_start_tcfwt
---
.phev_start_tcfwt (INDEX idx(Veh_Class_ID, Fuel_ID, Blended))
                SELECT a.Fuel_ID, a.Veh_Class_ID, a.Blended, a.FirstStart, a.Hour, 120 AS TCF_Bound,
                SUM(Time_off_freq) AS Start_TCF_B1
                FROM 
---
.phev_time_off_freq_hour a
                WHERE a.Time_Off <= 120
                GROUP BY a.Fuel_ID, a.Veh_Class_ID, a.Blended, a.FirstStart, a.Hour, TCF_Bound;
            
---
.computed_phev_start_tcf_cold
---
.computed_phev_start_tcf_cold
                SELECT a.Pol_ID, b.Hour, b.Veh_Class_ID, b.Blended, b.FirstStart,
                a.TCF*(1-b.Start_TCF_B1) as phev_tcf_cold
                FROM 
---
.computed_tcf a
                INNER JOIN (SELECT c.*, d.Use_UC_Mode
                    FROM 
---
.phev_start_tcfwt c
                    INNER JOIN 
---
.def_veh_class_ldv d
                        USING (Veh_Class_ID) WHERE Use_UC_Mode = "T") AS b
                    ON a.mode_id = 4 AND
                       a.tech_group_id = 31 AND
                       a.pid = b.hour
            
---
.computed_phev_start_tcf_warm
---
.computed_phev_start_tcf_warm
                SELECT a.Pol_ID, b.Hour, b.Veh_Class_ID, b.Blended, b.FirstStart,
                a.TCF*b.Start_TCF_B1 as phev_tcf_warm
                FROM 
---
.def_veh_class_ldv d
                        USING (Veh_Class_ID) WHERE Use_UC_Mode = "T") AS b
                    ON a.mode_id = 3 AND
                       a.tech_group_id = 31 AND
                       a.pid = b.hour
            
---
.computed_phev_start_tcf
---
.computed_phev_start_tcf
                SELECT a.pol_id, a.hour, a.veh_class_id, a.blended, a.firststart,
                (a.phev_tcf_cold + b.phev_tcf_warm) AS Start_TCF
                FROM 
---
.computed_phev_start_tcf_cold a
                INNER JOIN 
---
.computed_phev_start_tcf_warm b
                USING (pol_id, hour, veh_class_id, blended, firststart)
            
---
.phev_ber_strex_sub
---
.phev_ber_strex_sub
                SELECT 
---
 AS cal_year, a.model_year, a.Veh_Class_ID, a.VCC, a.Blended, b.FirstStart, a.Fuel_ID, a.Mode_ID, a.Pol_ID, 3 AS Process_ID, b.Hour,
                (a.BER * b.soak_cf_wghtd) AS BER
                FROM 
---
.phev_ber AS a INNER JOIN 
---
.phev_computed_soak_cf AS b
                USING (Veh_Class_ID, Blended, Fuel_ID, Pol_ID)
                WHERE Mode_ID = 4 AND Blended = "N" AND FirstStart = "Y";
            
---
 INSERT INTO 
---
.phev_computed_soak_cf AS b
                USING (Veh_Class_ID, Blended, Fuel_ID, Pol_ID)
                WHERE Mode_ID = 4 AND Blended = "Y" AND FirstStart = "Y";
            
---
.phev_computed_soak_cf AS b
                USING (Veh_Class_ID, Blended, Fuel_ID, Pol_ID)
                WHERE Mode_ID = 4 AND Blended = "Y" AND FirstStart = "N";
            
---
 UPDATE 
---
.phev_ber_strex_sub AS a
                INNER JOIN 
---
.computed_phev_start_tcf AS b
                USING (Veh_Class_ID, Blended, FirstStart, Pol_ID, Hour)
                SET BER = BER * b.Start_TCF;
            
---
.phev_strex_HC_temp
---
.phev_strex_HC_temp (index idx(cal_year, model_year, veh_class_id, process_id))
                    SELECT * FROM 
---
.phev_ber_strex_sub
                    WHERE pol_id = 1;
                
---
.phev_ber_strex_sub
                    SELECT b.cal_year, b.model_year, b.veh_class_id, b.vcc, b.blended, b.firststart, b.fuel_id, b.mode_id, a.pol_id, b.process_id, b.hour, a.factor*b.ber AS ber
                    FROM 
---
.hc_exh_gas_spec a INNER JOIN 
---
.phev_strex_HC_temp b USING (cal_year)
                    WHERE a.cat_id = 1 AND a.process_id = 3;
                
---
.phev_ber_strex_sub
                    SELECT a.cal_year, a.model_year, a.veh_class_id, a.vcc, a.blended, a.firststart, a.fuel_id, a.mode_id, 11 AS pol_id, a.process_id, a.hour, 0.15*power(a.ber, 0.8644) AS ber
                    FROM 
---
.phev_strex_HC_temp a;
            
---
.phev_ber_strex_sub
                    SELECT a.cal_year, a.model_year, a.veh_class_id, a.vcc, a.blended, a.firststart, a.fuel_id, a.mode_id, 15 AS pol_id, a.process_id, a.hour, 0.0612 * POWER(a.ber, 0.6973) AS ber
                    FROM 
---
.phev_ber_strex_sub a
                    WHERE a.pol_id = 3;
                
---
.phev_strex_pl
---
CREATE TABLE 
---
.phev_strex_pl
            SELECT a.model_year, a.veh_class_id, a.blended, a.vcc, a.fuel_id, a.pol_id, a.mode_id,
            b.time_off_id, b.time_off, (a.ber * b.t_off_soak_cf * 1.185) AS ber
            FROM 
---
.phev_ber a INNER JOIN 
---
.phev_soak_cf b
            USING (veh_class_id, pol_id, blended)
            WHERE a.mode_id = 4 AND b.time_off <=720;
            
---
.phev_ber_strex_sub
                (INDEX (cal_year, vcc, blended, pol_id, pid, speed_time))
                SELECT 
---
 AS cal_year, a.veh_class_id, a.vcc, a.blended, a.fuel_id, a.pol_id,
                3 AS process_id, c.Temperature as pid, a.time_off as speed_time, avg(a.ber * c.tcf) AS ber
                FROM 
---
.phev_strex_pl a
                INNER JOIN 
---
.computed_tcf_start c USING (pol_id)
                WHERE c.tech_group_id = 31 AND ((a.time_off <= 120 and c.mode_id = 3)
                OR (a.time_off > 120 and c.mode_id = 4))
                GROUP BY cal_year, a.veh_class_id, a.vcc, a.blended, a.fuel_id, a.pol_id, pid, speed_time;
                
---
.phev_ber_strex_sub
                (INDEX (cal_year, vcc, blended, pol_id, speed_time))
                SELECT 
---
 AS cal_year, a.veh_class_id, a.vcc, a.blended, a.fuel_id, a.pol_id,
                3 AS process_id, 0 AS pid, a.time_off as speed_time, avg(a.ber) AS ber
                FROM 
---
.phev_strex_pl a
                GROUP BY cal_year, a.veh_class_id, a.vcc, a.blended, a.fuel_id, a.pol_id, speed_time;
                
---
.phev_strex_HC_temp (index idx(cal_year, veh_class_id, blended, pol_id, pid, speed_time))
                    SELECT * FROM 
---
.phev_ber_strex_sub
                    SELECT b.cal_year, b.veh_class_id, b.vcc, b.blended, b.fuel_id, a.pol_id, b.process_id, b.pid, b.speed_time, a.factor*b.ber AS ber
                    FROM 
---
.phev_ber_strex_sub
                    SELECT a.cal_year, a.veh_class_id, a.vcc, a.blended, a.fuel_id, 11 AS pol_id, a.process_id, a.pid, a.speed_time, 0.15*power(a.ber, 0.8644) AS ber
                    FROM 
---
.phev_strex_HC_temp a;
                
---
.phev_ber_strex_sub
                    SELECT a.cal_year, a.veh_class_id, a.vcc, a.blended, a.fuel_id, 15 AS pol_id, a.process_id, a.pid, a.speed_time, 0.0612 * POWER(a.ber, 0.6973) AS ber
                    FROM 
---
```

#### `<module>.phev_activity_emission_calc(mySQL, calyr, gai, myScen)`

```sql
calc_phev.phev_activity_emission_calc
---
 AND a.model_year IN (
---
, a.speed_bin
---
AND a.speed_bin = b.speed_bin 
---
, -1 AS speed_bin
---
.phev_pm_vmt_spd
---

            CREATE TABLE 
---
.phev_pm_vmt_spd
                (INDEX idx (cyr, gai, model_year, vcc, hour, speed_bin))
            SELECT a.cyr, a.gai, a.veh_class_id, a.model_year, a.fuel_id, a.vcc,
                a.hour, b.speed_bin, a.gvmt * b.area_speed_fraction / 100 AS
                gvmt, a.evmt * c.evmt_frac AS evmt
            FROM 
---
.phev_vmt a
            INNER JOIN 
---
.computed_area_speed_frac_ld b
                USING (veh_class_id, hour)
            INNER JOIN 
---
.bev_phev_econs c
                USING (vcc, speed_bin)
            WHERE c.type = "PHEV" AND a.vcc IN (15100, 25100, 25200, 25300)
            
---
.phev_emissions_temp
---
 CREATE TABLE 
---
.phev_emissions_temp (INDEX idx (Model_Year, Process_ID, Pol_ID))
            SELECT a.cal_year, a.Veh_Class_ID, a.Fuel_ID, a.VCC, a.Model_Year, a.Hour 
---
, a.Process_ID,
            a.Pol_ID, sum(a.BER * b.activity)/907184.74 AS emission
            FROM 
---
.phev_emission_rate_exh a
            INNER JOIN 
---
.activity_temp b
            ON a.Model_Year = b.model_year AND a.vcc = b.vcc AND a.process_id = b.process_id AND a.hour = b.hour 
---

            WHERE b.Process_ID = 1 AND b.VCC IN (15100, 25100, 25200, 25300)
            GROUP BY a.cal_year, a.Veh_Class_ID, a.Fuel_ID, a.VCC, a.Model_Year, a.Process_ID, a.Pol_ID, a.Hour 
---
;
        
---
 INSERT INTO 
---
.phev_emissions_temp
            SELECT a.cal_year, a.Veh_Class_ID, 5 AS Fuel_ID, b.VCC, a.Model_Year, a.Hour 
---
, a.Process_ID,
            a.Pol_ID, sum(a.ER * b.activity)/907184.74 AS emission
            FROM 
---
.emission_rate_temp a
            INNER JOIN (
---
.activity_temp b
            INNER JOIN 
---
.def_veh_classification_code c USING (VCC))
            ON a.Model_Year = b.model_year AND a.Hour = b.hour AND a.Veh_Class_ID = c.Veh_Class_ID AND a.Process_ID = b.process_id 
---

            WHERE a.Process_ID = 1 AND a.Fuel_ID = 1 AND a.Pol_ID NOT IN (1,2,3,10,8,9,11,15) AND b.VCC IN (15100, 25100, 25200, 25300)
            AND a.veh_class_id IN (
---

            GROUP BY a.cal_year, a.Veh_Class_ID, b.VCC, a.Model_Year, Process_ID, Pol_ID, Hour 
---
.phev_emissions_temp
            SELECT a.cal_year, a.Veh_Class_ID, a.Fuel_ID, a.VCC, b.Model_Year, a.Hour 
---
, a.Process_ID,
            a.Pol_ID, sum(a.BER * b.Trips)/907184.74 AS emission
            FROM 
---
.phev_ber_strex_sub a INNER JOIN 
---
.phev_trips b USING (model_year, VCC, Blended, FirstStart, Hour)
            WHERE b.CYr=
---
 AND b.GAI=
---
 AND a.Process_ID = 3
            GROUP BY a.cal_year, a.Veh_Class_ID, a.Fuel_ID, a.VCC, b.Model_Year, a.Process_ID, a.Pol_ID, a.Hour;
        
---
.phev_emissions_temp
            SELECT b.cal_year, a.Veh_Class_ID, a.Fuel_ID, a.VCC, a.Model_Year, a.Hour 
---
, b.Process_ID,
            b.Pol_ID, sum(a.Trips * b.ER)/907184.74 AS emission
            FROM 
---
.emission_rate_temp b
            INNER JOIN (select * FROM 
---
.phev_trips WHERE Blended = "Y" OR (Blended = "N" AND FirstStart = "Y")) as a
            USING (Model_Year, Hour, Veh_Class_ID)
            WHERE a.CYr=b.cal_year AND b.Process_ID = 3 AND b.Fuel_ID = 1 AND b.Pol_ID NOT IN (1,2,3,8,9,11)
            GROUP BY b.cal_year, a.Veh_Class_ID, a.Fuel_ID, a.VCC, a.Model_Year, b.Process_ID, b.Pol_ID, a.Hour;
        
---
, a.Process_ID,
            a.Pol_ID, sum(a.ER * (b.gvmt + b.evmt))/907184.74 AS emission
            FROM 
---
.emission_rate_temp a INNER JOIN 
---
.phev_pm_vmt_spd b
            ON a.model_year = b.model_year AND a.hour = b.hour 
---
 AND a.Veh_Class_ID = b.Veh_Class_ID
            WHERE a.Process_ID = 14 AND a.Fuel_ID = 3 AND b.VCC IN (15100, 25100, 25200, 25300)
            AND a.veh_class_id IN (
---

            GROUP BY a.cal_year, a.Veh_Class_ID, b.VCC, a.Model_Year, a.Process_ID, a.Pol_ID, a.Hour 
---
;
            
---
.phev_pm_vmt_spd b
            ON a.model_year = b.model_year AND a.hour = b.hour AND a.Veh_Class_ID = b.Veh_Class_ID
            WHERE a.Process_ID = 13 AND a.Fuel_ID = 3 AND b.VCC IN (15100, 25100, 25200, 25300)
            AND a.veh_class_id IN (
---

            GROUP BY a.cal_year, a.Veh_Class_ID, b.VCC, a.Model_Year, a.Process_ID, a.Pol_ID, a.Hour;
            
---
.computed_phev_pmbw_scf
---
CREATE TABLE 
---
.computed_phev_pmbw_scf (INDEX idx (veh_class_id, model_year, hour))
            SELECT a.veh_class_id, a.fuel_id, 14 AS process_id, a.model_year, a.hour, SUM(a.phev_frac * b.scf) AS scf
            FROM 
---
.phev_spd_frac a
            INNER JOIN 
---
.scf_data_5mph AS b USING (veh_class_id, speed_bin)
            WHERE b.fuel_id = 3 AND mode_id = 9 AND veh_class_id < 5
            AND a.veh_class_id IN (
---

            GROUP BY a.veh_class_id, a.fuel_id, a.model_year, a.hour;
        
---
.phev_emissions_temp
            SELECT 
---
 AS cal_year, a.veh_class_id, b.fuel_id, c.vcc, a.model_year, h.hour, b.process_id,
            a.Pol_ID, sum(a.BER * b.scf * (c.gvmt + c.evmt))/907184.74 AS emission
            FROM 
---
.exh_ber_01 a INNER JOIN (SELECT DISTINCT PID as hour FROM 
---
.run_temp_rhum) AS h
            INNER JOIN 
---
.computed_phev_pmbw_scf b USING (veh_class_id, model_year, hour)
            INNER JOIN 
---
.phev_vmt c
            ON a.model_year = c.model_year AND h.hour = c.hour 
---
 AND a.Veh_Class_ID = c.Veh_Class_ID
            WHERE a.mode_id = 9 AND a.Fuel_ID = 3 AND a.veh_class_id IN (
---

            GROUP BY cal_year, a.veh_class_id, b.fuel_id, c.vcc, a.model_year, b.process_id, a.pol_id, h.hour;
            
---
.phev_emissions_temp
                SELECT a.cal_year, a.veh_class_id, a.fuel_id, a.vcc, a.model_year, a.hour, a.process_id, 12 AS pol_id,
                sum(a.emission * b.pm10) AS emission
                FROM 
---
.phev_emissions_temp a INNER JOIN 
---
.pm_frac b
                WHERE a.pol_id = 6 AND a.process_id = 14 AND b.cat_ncat = "CAT" and b.process_id = 14
                GROUP BY a.cal_year, a.veh_class_id, a.fuel_id, a.vcc, a.model_year, a.hour, a.process_id;
                
---
.phev_emissions_temp
                SELECT a.cal_year, a.veh_class_id, a.fuel_id, a.vcc, a.model_year, a.hour, a.process_id, 13 AS pol_id,
                sum(a.emission * b.pm2_5) AS emission
                FROM 
---
.phev_vmt b
            ON a.model_year = b.model_year AND a.hour = b.hour 
---
 AND a.Veh_Class_ID = b.Veh_Class_ID
            WHERE a.Process_ID = 13 AND a.Fuel_ID = 3 AND b.VCC in (15100, 25100, 25200, 25300)
            AND a.veh_class_id IN (
---
Pol_ID
---
Model_Year
---
```

#### `<module>.phev_activity_emission_calc_er(mySQL, calyr, gai, myScen)`

```sql
calc_phev.phev_activity_emission_calc_er
---
 AND a.model_year IN (
---
.phev_emissions_temp
---
 CREATE TABLE 
---
.phev_emissions_temp (INDEX idx (Model_Year, Process_ID, Pol_ID))
            SELECT a.cal_year, a.Veh_Class_ID, a.Fuel_ID, a.VCC, a.Model_Year, a.pid, a.speed_time, a.Process_ID,
            a.Pol_ID, sum(a.BER * b.activity) AS emission
            FROM 
---
.phev_emission_rate_exh a
            INNER JOIN 
---
.activity_temp b
            ON a.Model_Year = b.model_year AND a.vcc = b.vcc AND a.process_id = b.process_id
            WHERE b.Process_ID = 1 AND b.VCC in (15100, 25100, 25200, 25300)
            group by a.cal_year, a.Veh_Class_ID, a.Fuel_ID, a.VCC, a.Model_Year, a.pid, a.speed_time, a.Process_ID, a.Pol_ID;
        
---
 INSERT INTO 
---
.phev_emissions_temp
            SELECT a.cal_year, a.Veh_Class_ID, 5 AS Fuel_ID, b.VCC, a.Model_Year, a.pid, a.speed_time, a.Process_ID,
            a.Pol_ID, sum(a.ER * b.activity) AS emission
            FROM 
---
.emission_rate_temp a
            INNER JOIN (
---
.activity_temp b
            INNER JOIN 
---
.def_veh_classification_code c USING (VCC))
                ON a.Model_Year = b.model_year AND a.Veh_Class_ID = c.Veh_Class_ID AND a.Process_ID = b.process_id
            WHERE a.Process_ID = 1 AND a.Fuel_ID = 1 AND a.Pol_ID NOT IN (1,2,3,10,8,9,11,15) AND b.VCC in (15100, 25100, 25200, 25300)
            AND a.veh_class_id IN (
---

            group by a.cal_year, a.Veh_Class_ID, b.VCC, a.Model_Year, a.pid, a.speed_time, a.Process_ID, a.Pol_ID;
        
---
.phev_emissions_temp
            SELECT a.cal_year, a.Veh_Class_ID, a.Fuel_ID, a.VCC, b.Model_Year, a.pid, a.speed_time, a.Process_ID,
            a.Pol_ID, sum(a.BER * b.Trips) AS emission
            FROM 
---
.phev_ber_strex_sub a INNER JOIN 
---
.phev_trips b USING (VCC, Blended)
            WHERE b.CYr=
---
 AND b.GAI=
---
 AND a.Process_ID = 3
            GROUP BY a.cal_year, a.Veh_Class_ID, a.Fuel_ID, a.VCC, b.Model_Year, a.Process_ID, a.pid, a.speed_time, a.Pol_ID;
        
---
.phev_emissions_temp
            SELECT b.cal_year, a.Veh_Class_ID, a.Fuel_ID, a.VCC, a.Model_Year, b.pid, b.speed_time, b.Process_ID,
            b.Pol_ID, sum(a.Trips * b.ER) AS emission
            FROM 
---
.phev_trips a INNER JOIN 
---
.emission_rate_temp b USING (Model_Year, Veh_Class_ID)
            WHERE a.CYr=b.cal_year AND a.GAI=
---
 AND b.Process_ID = 3 AND b.Fuel_ID = 1 AND b.Pol_ID NOT IN (1,2,3,8,9,11,15)
            GROUP BY b.cal_year, a.Veh_Class_ID, a.Fuel_ID, a.VCC, a.Model_Year, b.pid, b.speed_time, b.Process_ID, b.Pol_ID;
        
---
.phev_emissions_temp
        SELECT a.cal_year, a.Veh_Class_ID, 5 AS Fuel_ID, b.VCC, a.Model_Year, a.pid, a.speed_time, a.Process_ID,
        a.Pol_ID, sum(a.ER * (b.gvmt + b.evmt)) AS emission
        FROM 
---
.emission_rate_temp a INNER JOIN 
---
.phev_vmt b
        ON a.model_year = b.model_year AND a.Veh_Class_ID = b.Veh_Class_ID
        WHERE a.Process_ID = 14 AND a.Fuel_ID = 3 AND b.VCC in (15100, 25100, 25200, 25300)
        AND a.veh_class_id IN (
---

        GROUP BY a.cal_year, a.Veh_Class_ID, b.VCC, a.Model_Year, a.pid, a.speed_time, a.Process_ID, a.Pol_ID;
        
---
.phev_vmt b
        ON a.model_year = b.model_year AND a.Veh_Class_ID = b.Veh_Class_ID
        WHERE a.Process_ID = 13 AND a.Fuel_ID = 3 AND b.VCC in (15100, 25100, 25200, 25300)
        AND a.veh_class_id IN (
---
Pol_ID
---
Model_Year
---
```

### `calc_rates.pyc`

#### `<module>.calc_rates(gai, mySQL, myScen)`

```sql

    Parameters used:
    myScen.by_speed
    True- compute by speedbin
    False-aggregated across speedbin
    
---
calc_rates.calc_rates
---
%s.exh_ber_01
---

            CREATE TABLE 
---
.exh_ber_01
            SELECT e.Tech_Group_ID, e.Model_Year, e.Veh_Class_ID, e.Age, e.Fuel_ID, e.Pol_ID, e.Mode_ID,
            e.BER_IM as BER, e.BER_NO_IM
            FROM 
---
.exh_ber_final as e
            WHERE BER_IM <> 0;
            
---
.exh_ber_01
            SELECT e.Tech_Group_ID, e.Model_Year, e.Veh_Class_ID, e.Age, e.Fuel_ID, e.Pol_ID, e.Mode_ID,
            e.BER_NO_IM as BER
            FROM 
---
.exh_ber_final as e
            WHERE BER_NO_IM <> 0;
            
---
.exh_ber_01
---
mode_id
---
veh_class_id
---
fuel_id
---

        UPDATE 
---
.exh_ber_01
        INNER JOIN 
---
.ccf_data
        USING (tech_group_id, pol_id, mode_id)
        Set BER = BER*CCF;
    
---

            UPDATE 
---
.exh_ber_01
            INNER JOIN 
---
.altcf_data
            USING (tech_group_id, pol_id, mode_id)
            Set BER = BER*ALTCF;
        
---
.exh_ber_01 AS a
        INNER JOIN 
---
.computed_fcf_gas AS b
        USING (tech_group_id, pol_id)
        SET BER = BER*b.Fuel_CF_Gas;
    
---
.computed_fcf_dsl AS b
        USING (tech_group_id, pol_id, mode_id)
        SET BER = BER*b.Fuel_CF_Dsl;
    
---
.exh_ber_02
---

        CREATE TABLE 
---
.exh_ber_02
        SELECT a.*, h.pid
        FROM 
---
.exh_ber_01 AS a
        INNER JOIN (SELECT DISTINCT pid FROM 
---
.run_temp_rhum) AS h
        WHERE mode_id IN (2, 5);
        
---
.exh_ber_02 AS a
        INNER JOIN 
---
.computed_accf AS b
        USING (veh_class_id, model_year, pol_id, pid)
        SET ber = ber + b.acftemp
        WHERE a.pol_id = 10 AND a.fuel_id = 1;
        
---
.computed_accf AS b
        USING (veh_class_id, age, pol_id, pid)
        SET ber = ber + b.acftemp
        WHERE a.pol_id = 10 AND a.fuel_id = 1 AND a.age=45;
        
---
.computed_accf AS b
        USING (veh_class_id, model_year, pol_id, pid)
        SET ber = ber * b.accf
        WHERE a.fuel_id = 1;
        
---
.computed_accf AS b
        USING (veh_class_id, age, pol_id, pid)
        SET ber = ber * b.accf
        WHERE a.fuel_id = 1 AND a.age=45;
        
---
.stdratio AS b
        USING (veh_class_id, model_year, pol_id, tech_group_id)
        SET a.ber = a.ber * b.stdratio;
        
---
.computed_trhcf
---
.computed_trhcf
        (
            SELECT t.tech_group_id, t.pol_id, t.mode_id, t.pid,
            IF (r.rhcf IS NULL, t.tcf, t.tcf * r.rhcf) AS trhcf
            FROM 
---
.computed_tcf t
                LEFT JOIN 
---
.computed_rhcf AS r
                    USING (tech_group_id, pid, mode_id, pol_id)
        )
        UNION
        (
            SELECT r.tech_group_id, r.pol_id, r.mode_id, r.pid, r.rhcf AS trhcf
            FROM 
---
.computed_rhcf r
                LEFT JOIN 
---
.computed_tcf AS t
                    USING (tech_group_id, pid, mode_id, pol_id)
            WHERE t.tech_group_id IS NULL
        );
        
---
.computed_trhcf AS b
            USING (tech_group_id, pol_id, mode_id, pid)
        SET ber = ber * b.trhcf;
        
---
%s.emission_rate_exh
---
.emission_rate_exh
            SELECT a.tech_group_id, a.model_year, a.veh_class_id, a.fuel_id,
                a.pol_id, 1 AS process_id, a.pid AS hour,c.speed_bin, a.ber *
                c.scf AS ber
            FROM 
---
.exh_ber_02 AS a
            INNER JOIN 
---
.scf_data_5mph AS c
            USING (veh_class_id, tech_group_id, fuel_id, pol_id, mode_id);
            
---
.computed_scf
---
CREATE TABLE 
---
.computed_scf
            SELECT a.veh_class_id, a.tech_group_id, a.fuel_id, a.pol_id,
                a.mode_id, c.hour AS pid, SUM(a.scf * c.area_speed_fraction) / 100 AS scf
            FROM 
---
.scf_data_5mph a
            INNER JOIN 
---
.computed_area_speed_frac_ld c
                USING (veh_class_id, speed_bin)
            WHERE a.fuel_id <> 3
            GROUP BY a.veh_class_id, a.tech_group_id, a.fuel_id, a.pol_id, a.mode_id, pid;
            
---
INSERT INTO 
---
.computed_scf
            SELECT a.veh_class_id, a.tech_group_id, a.fuel_id, a.pol_id, a.mode_id, h.pid,
            SUM(a.scf * b.evmt_frac) AS scf
            FROM 
---
.scf_data_5mph AS a
            INNER JOIN (SELECT DISTINCT pid FROM 
---
.run_temp_rhum) AS h
            INNER JOIN 
---
.def_veh_classification_code c USING (veh_class_id, fuel_id)
            INNER JOIN 
---
.bev_phev_econs b USING (vcc, speed_bin)
            WHERE a.fuel_id = 3 AND b.type = "BEV"
            GROUP BY a.veh_class_id, a.tech_group_id, a.fuel_id, a.pol_id, a.mode_id, h.pid;
            
---
.emission_rate_exh
---
.emission_rate_exh
            SELECT a.tech_group_id, a.model_year, a.veh_class_id, a.fuel_id,
                a.pol_id, 1 AS process_id, a.pid as hour, a.ber * c.scf AS ber
            FROM 
---
.computed_scf AS c
            USING (veh_class_id, tech_group_id, fuel_id, pol_id, mode_id, pid)
            
---
%s.exh_ber_coldstart
---
.exh_ber_coldstart
        SELECT a.* FROM 
---
.exh_ber_01 AS a
        WHERE FUEL_ID = 1 AND Mode_ID in (1, 4);
    
---
%s.exh_ber_warmstart
---
.exh_ber_warmstart
        SELECT a.* FROM 
---
.exh_ber_01 AS a
        WHERE FUEL_ID = 1 AND Mode_ID in (3, 6);
    
---
.exh_ber_coldstart a inner join 
---
.exh_ber_warmstart b
        USING (tech_group_id, model_year, veh_class_id, pol_id)
        SET a.BER=(a.BER-b.BER) * 1.185;
    
---

        UPDATE %s.exh_ber_coldstart a
        SET BER=0 WHERE BER<0;
    
---
.exh_ber_coldstart
---
.exh_ber_coldstart AS a
        INNER JOIN 
---
.stdratio AS b
        USING (veh_class_id, model_year, pol_id, tech_group_id)
        SET ber = ber * b.stdratio;
        
---
%s.exh_ber_03
---
.exh_ber_03
        SELECT a.Tech_Group_ID, a.Model_Year, a.Veh_Class_ID, a.Fuel_ID, a.Pol_ID, a.Mode_ID, b.Hour,
        a.BER * b.soak_cf_wghtd AS BER
        FROM 
---
.exh_ber_coldstart AS a
        LEFT JOIN 
---
.tech_group_ex_start_soak_cat AS c
            USING (Tech_Group_ID)
        INNER JOIN 
---
.computed_soak_cf AS b
            ON (a.Veh_Class_ID = b.Veh_Class_ID AND c.Soak_CAT = b.Soak_CAT AND a.Fuel_ID = b.Fuel_ID AND a.Pol_ID = b.Pol_ID)
        left join (select distinct tech_group_ID,pol_ID from 
---
.soakcf_coefficients_rev_2016) as x
            ON a.tech_group_ID=x.tech_group_ID and a.pol_ID =x.pol_ID
            where x.tech_group_ID is null;
    
---

        INSERT INTO 
---
.computed_soak_cf_rev2016 AS b
        USING (veh_class_id, tech_group_id, fuel_id, pol_id)
        WHERE a.model_year < 2026 OR (a.model_year > 2025 AND a.pol_id not in (1,3));
        
---
.computed_soak_cf_acc2 AS b
        USING (veh_class_id, tech_group_id, fuel_id, pol_id)
        WHERE a.model_year > 2026 and a.pol_id in (1,3);
        
---
.exh_ber_03
---
.exh_ber_03 AS a
        INNER JOIN 
---
.computed_start_tcf AS b
        USING (Veh_Class_ID, Tech_Group_ID, Model_Year, Pol_ID, Hour)
        SET BER = BER * b.Start_TCF;
    
---
.emission_rate_exh
            SELECT tech_group_id, model_year, veh_class_id, fuel_id, pol_id,
                3 AS process_id, hour,
                
---
-1 AS speed_bin, 
---
 ber
            FROM 
---
.exh_ber_03
            
---

            INSERT INTO 
---
%s.exh_ber_04
---
.exh_ber_04
        SELECT a.* FROM 
---
.exh_ber_01 AS a
        WHERE Mode_ID = 7;
    
---
.exh_ber_04
---
.exh_ber_04 AS a
        INNER JOIN 
---
.computed_hicf AS b
        USING (pol_id)
        SET ber = ber * b.high_idle_cf
        WHERE a.veh_class_id BETWEEN 7 AND 16;
        
---
.emission_rate_exh
            SELECT a.Tech_Group_ID, a.Model_Year, a.Veh_Class_ID, a.Fuel_ID, a.Pol_ID,
            2 AS Process_ID, h.PID as Hour, -1 AS speed_bin, a.BER
            FROM 
---
.exh_ber_04 AS a
            INNER JOIN (SELECT DISTINCT PID FROM 
---
.run_temp_rhum) AS h;
        
---
.emission_rate_exh
            SELECT a.Tech_Group_ID, a.Model_Year, a.Veh_Class_ID, a.Fuel_ID, a.Pol_ID,
            2 AS Process_ID, h.PID as Hour, a.BER
            FROM 
---
.emission_rate_exh
            SELECT a.Tech_Group_ID, a.Model_Year, a.Veh_Class_ID, a.Fuel_ID, a.Pol_ID,
            b.Process_ID, h.PID as Hour, -1 AS speed_bin, a.BER
            FROM 
---
.exh_ber_01 AS a
            INNER JOIN 
---
.def_mode_ex AS b
            USING (mode_ID)
            INNER JOIN (SELECT DISTINCT PID FROM 
---
.run_temp_rhum) AS h
            WHERE Mode_ID = 8;
        
---
.emission_rate_exh
            SELECT a.Tech_Group_ID, a.Model_Year, a.Veh_Class_ID, a.Fuel_ID, a.Pol_ID,
            b.Process_ID, h.PID as Hour, a.BER
            FROM 
---
.emission_rate_exh
            SELECT a.Tech_Group_ID, a.Model_Year, a.Veh_Class_ID, a.Fuel_ID, a.Pol_ID,
            b.Process_ID, h.PID as Hour, c.Speed_Bin as speed_bin, a.BER*c.SCF AS BER
            FROM 
---
.def_mode_ex AS b USING (mode_ID)
            INNER JOIN (SELECT DISTINCT PID FROM 
---
.scf_data_5mph AS c USING (veh_class_id, tech_group_id, fuel_id, pol_id, mode_id)
            WHERE Mode_ID = 9 ;
        
---
.emission_rate_exh
            SELECT a.Tech_Group_ID, a.Model_Year, a.Veh_Class_ID, a.Fuel_ID, a.Pol_ID,
            b.Process_ID, h.PID as Hour, a.BER*c.SCF AS BER
            FROM 
---
.computed_scf AS c USING (Veh_Class_ID, Tech_Group_ID, fuel_id, Pol_ID, Mode_ID, PID)
            WHERE Mode_ID = 9;
        
---
```

### `calc_rates_emrate.pyc`

#### `<module>.get_temp_rhum(mySQL, myScen, use_preprocessed)`

```sql
calc_rates_emrate.get_temp_rhum
---
_pl.master_pid
---
SELECT pid, temperature, rhum FROM 
---
_pl.master_pid WHERE temperature = 
---
 AND rhum = 
---
.run_temp_rhum
---

    CREATE TABLE 
---
.run_temp_rhum (
        `pid` INT PRIMARY KEY AUTO_INCREMENT,
        `temperature` INT DEFAULT NULL,
        `rhum` INT DEFAULT NULL
    )
    
---
INSERT INTO 
---
.run_temp_rhum (pid, temperature, rhum) VALUES (%s, %s, %s)
---
.run_temp_rhum (temperature, rhum) VALUES (%s, %s)
---
```

#### `<module>.calc_rates_emrate(gai, mySQL, myScen)`

```sql

    Calculate corrected emission rates for a given GAI for emission rate output.
    
---
calc_rates_emrate.calc_rates_emrate
---
%s.exh_ber_01
---

            CREATE TABLE 
---
.exh_ber_01
            SELECT e.Tech_Group_ID, e.Model_Year, e.Veh_Class_ID, e.Age, e.Fuel_ID, e.Pol_ID, e.Mode_ID,
            e.BER_IM as BER, e.BER_NO_IM
            FROM 
---
.exh_ber_final as e
            WHERE BER_IM <> 0;
            
---
.exh_ber_01
            SELECT e.Tech_Group_ID, e.Model_Year, e.Veh_Class_ID, e.Age, e.Fuel_ID, e.Pol_ID, e.Mode_ID,
            e.BER_NO_IM as BER
            FROM 
---
.exh_ber_final as e
            WHERE BER_NO_IM <> 0;
            
---
.exh_ber_01
---
mode_id
---
veh_class_id
---
fuel_id
---

        UPDATE 
---
.exh_ber_01
        INNER JOIN 
---
.ccf_data
        USING (tech_group_id, pol_id, mode_id)
        SET ber = ber * ccf;
        
---

            UPDATE 
---
.exh_ber_01
            INNER JOIN 
---
.altcf_data
            USING (tech_group_id, pol_id, mode_id)
            SET ber = ber * altcf;
            
---
.exh_ber_01 AS a
        INNER JOIN 
---
.computed_fcf_gas AS b
        USING (tech_group_id, pol_id)
        SET ber = ber * b.fuel_cf_gas;
        
---

        update 
---
.computed_fcf_dsl AS b
        USING (tech_group_id, pol_id, mode_id)
        SET ber = ber * b.fuel_cf_dsl;
        
---
.exh_ber_02
---

        CREATE TABLE 
---
.exh_ber_02
        SELECT a.*, h.pid
        FROM 
---
.exh_ber_01 AS a
        INNER JOIN (SELECT DISTINCT pid FROM 
---
.run_temp_rhum) AS h
        WHERE mode_id IN (2, 5);
        
---

            DELETE FROM 
---
_pl.computed_accf_web_
---

            WHERE pol_id != 10 and accf = 1
            
---

            ANALYZE TABLE 
---

            
---

                UPDATE 
---
 b
                INNER JOIN 
---
.def_veh_classification_code c
                    ON b.vcc = c.vcc AND b.vcc IN (11100, 21100, 21200, 21300)
                INNER JOIN 
---
_pl.tech_group_mapping t
                    ON b.vcc = t.vcc AND b.model_year = t.model_year
                INNER JOIN (
                        SELECT tech_group_id, veh_class_id, 10 AS pol_id, AVG(ber) AS ber
                        FROM 
---
.exh_ber_02
                        WHERE fuel_id = 1 AND pol_id = 10
                        GROUP BY veh_class_id, tech_group_id
                    ) a
                    ON a.veh_class_id = c.veh_class_id AND
                        a.tech_group_id = t.tech_group_id AND
                        a.pol_id = 10
                SET accf = (a.ber + b.acftemp) / a.ber
                
---
.exh_ber_02 AS a
            INNER JOIN 
---
.computed_accf AS b
            USING (veh_class_id, model_year, pol_id, pid)
            SET ber = ber + b.acftemp
            WHERE a.pol_id = 10 AND a.fuel_id = 1;
            
---
.computed_accf AS b
            USING (veh_class_id, model_year, pol_id, pid)
            SET ber = ber * b.accf
            WHERE a.fuel_id = 1;
            
---
.exh_ber_02 AS a
        INNER JOIN 
---
.stdratio AS b
        USING (veh_class_id, model_year, pol_id, tech_group_id)
        SET a.ber = a.ber * b.stdratio;
        
---
.computed_trhcf
---
.computed_trhcf
               (PRIMARY KEY (tech_group_id, pol_id, mode_id, pid))
            (
                SELECT t.tech_group_id, t.pol_id, t.mode_id, t.pid,
                    IF (r.rhcf IS NULL, t.tcf, t.tcf * r.rhcf) AS trhcf
                FROM 
---
.computed_tcf t
                    LEFT JOIN 
---
.computed_rhcf AS r
                        USING (tech_group_id, pol_id, mode_id, pid)
            )
            UNION
            (
                SELECT r.tech_group_id, r.pol_id, r.mode_id, r.pid, r.rhcf AS trhcf
                FROM 
---
.computed_rhcf r
                    LEFT JOIN 
---
.computed_tcf AS t
                        USING (tech_group_id, pol_id, mode_id, pid)
                WHERE t.tech_group_id IS NULL
            );
            
---
.computed_trhcf AS b
                USING (tech_group_id, pol_id, mode_id, pid)
            SET ber = ber * b.trhcf;
            
---
.emission_rate_exh
---
.emission_rate_exh (
        `tech_group_id` SMALLINT(6) NOT NULL,
        `model_year` YEAR(4) NOT NULL,
        `veh_class_id` SMALLINT(6) NOT NULL,
        `fuel_id` TINYINT(3) NOT NULL,
        `pol_id` SMALLINT(6) NOT NULL,
        `process_id` TINYINT(3) NOT NULL,
        `pid` SMALLINT(6) NOT NULL,
        `speed_time` SMALLINT(6) NOT NULL,
        `ber` double NOT NULL
        )
        
---
WHERE c.speed_bin IN (
---
AND c.speed_bin IN (
---

    INSERT INTO 
---
.emission_rate_exh
    SELECT a.tech_group_id, a.model_year, a.veh_class_id, a.fuel_id, a.pol_id,
        1 AS process_id, a.pid, c.speed_bin AS speed_time, a.ber * c.scf AS ber
    FROM 
---
.exh_ber_02 AS a
    INNER JOIN 
---
.scf_data_5mph c
        USING (veh_class_id, tech_group_id, fuel_id, pol_id, mode_id)
    
---
.exh_ber_coldstart
---
.exh_ber_coldstart
            (PRIMARY KEY (veh_class_id, model_year, pol_id, tech_group_id))
        SELECT * FROM 
---
.exh_ber_01
        WHERE fuel_id = 1 AND mode_id IN (1, 4);
        
---
.exh_ber_warmstart
---
.exh_ber_warmstart
            (PRIMARY KEY (veh_class_id, model_year, pol_id, tech_group_id))
        SELECT * FROM 
---
.exh_ber_01
        WHERE fuel_id = 1 AND mode_id IN (3, 6);
        
---
.exh_ber_coldstart a
        INNER JOIN 
---
.exh_ber_warmstart b
            USING (veh_class_id, model_year, pol_id, tech_group_id)
        SET a.ber = GREATEST((a.ber - b.ber) * 1.185, 0);
        
---
.stdratio b
            USING (veh_class_id, model_year, pol_id, tech_group_id)
        SET ber = ber * b.stdratio;
        
---
tech_group_id
---
pol_id
---
%s.exh_ber_03
---
.exh_ber_03
        SELECT a.Tech_Group_ID, a.Model_Year, a.Veh_Class_ID, a.Fuel_ID, a.Pol_ID, a.Mode_ID,
        b.Time_Off_ID, b.Time_Off,
        a.BER * b.t_off_soak_cf AS BER
        FROM 
---
.exh_ber_coldstart AS a
        LEFT JOIN 
---
.tech_group_ex_start_soak_cat AS c
            USING (Tech_Group_ID)
        INNER JOIN 
---
.computed_soak_cf AS b
            ON (c.Soak_CAT = b.Soak_CAT AND a.Pol_ID = b.Pol_ID)
        left join (select distinct tech_group_ID,pol_ID from 
---
.soakcf_coefficients_rev_2016) as x
            ON a.tech_group_ID=x.tech_group_ID and a.pol_ID =x.pol_ID
            where x.tech_group_ID is null;
        
---

        INSERT INTO 
---
.exh_ber_coldstart AS a
        INNER JOIN 
---
.computed_soak_cf_rev2016 AS b
        USING (tech_group_id, pol_id)
        WHERE a.model_year < 2026 OR (a.model_year > 2025 AND a.pol_id not in (1,3));
        
---
.exh_ber_03
        SELECT a.Tech_Group_ID, a.Model_Year, a.Veh_Class_ID, a.Fuel_ID, a.Pol_ID, a.Mode_ID,
        b.Time_Off_ID, b.Time_Off, a.BER * b.t_off_soak_cf AS BER
        FROM 
---
.computed_soak_cf_acc2 AS b
        USING (tech_group_id, pol_id)
        WHERE a.model_year > 2026 and a.pol_id in (1,3);
        
---
.computed_tcf_start
---
.computed_tcf_start AS
            SELECT DISTINCT tech_group_id, pol_id, temperature, mode_id, tcf
            FROM 
---
.computed_tcf
            WHERE mode_id in (1, 3, 4);
            
---

                INSERT INTO 
---
.emission_rate_exh
                SELECT a.Tech_Group_ID, a.Model_Year, a.Veh_Class_ID, a.Fuel_ID, a.Pol_ID,
                3 as Process_ID, c.Temperature as PID, a.Time_Off,
                a.BER*c.TCF as BER
                FROM 
---
.exh_ber_03 AS a
                INNER JOIN 
---
.computed_start_base_cf AS b USING (Tech_Group_ID, Pol_ID)
                INNER JOIN 
---
.computed_tcf_start AS c USING (Tech_Group_ID, Pol_ID)
                WHERE ( (a.Time_Off<= b.TCF_Bound and c.Mode_ID = 3)
                    or (a.Time_Off> b.TCF_Bound and a.Mode_ID = c.Mode_ID));
                
---

            INSERT INTO 
---
.emission_rate_exh
            SELECT a.tech_group_id, a.model_year, a.veh_class_id, a.fuel_id,
                a.pol_id, 3 AS process_id, 0 AS pid, a.time_off, a.ber
            FROM 
---
.exh_ber_03 AS a
            WHERE pol_id IN (1,2,3,6) #!= 10
            
---
.emission_rate_exh
            SELECT a.Tech_Group_ID, a.Model_Year, a.Veh_Class_ID, a.Fuel_ID, a.Pol_ID,
            3 as Process_ID, c.Temperature as PID, a.Time_Off, a.BER
            FROM 
---
.exh_ber_03 AS a
            INNER JOIN(SELECT DISTINCT temperature from 
---
.run_temp_rhum) as c
            WHERE Pol_ID=10;
            
---
.exh_ber_02
        SELECT * FROM 
---
.exh_ber_01
        WHERE mode_id = 7;
        
---
.stdratio AS b
        USING (veh_class_id, model_year, pol_id, tech_group_id)
        SET ber = ber * b.stdratio;
        
---
.exh_ber_02 a
        INNER JOIN 
---
.computed_hicf b
            USING (pol_id)
        SET ber = ber * b.high_idle_cf
        WHERE a.veh_class_id BETWEEN 7 AND 16;
        
---
.emission_rate_exh
        SELECT tech_group_id, model_year, veh_class_id, fuel_id,
            pol_id, 2 AS process_id, 0 AS pid, -1 AS speed_time, ber
        FROM 
---
.exh_ber_02;
        
---
.emission_rate_exh
        SELECT a.Tech_Group_ID, a.Model_Year, a.Veh_Class_ID, a.Fuel_ID, a.Pol_ID,
        b.Process_ID, 0 as PID, -1 AS Speed_Time,a.BER
        FROM 
---
.def_mode_ex AS b
        USING (mode_ID)
        WHERE Mode_ID = 8;
    
---
.emission_rate_exh
        SELECT a.tech_group_id, a.model_year, a.veh_class_id, a.fuel_id, a.pol_id,
            b.process_id, 0 AS pid, c.speed_bin AS speed_time, a.ber * c.scf AS ber
        FROM 
---
.def_mode_ex AS b USING (mode_ID)
        INNER JOIN 
---
.scf_data_5mph c USING (veh_class_id, tech_group_id, fuel_id, pol_id, mode_id)
        WHERE mode_id = 9 
---
;
        
---
```

### `calc_ubus.pyc`

#### `<module>.ubus_activity(mySQL, myScen, cyr, gai)`

```sql
calc_ubus.ubus_activity
---
.ubus_activity_selected
---

    CREATE TABLE 
---
.ubus_activity_selected (INDEX idx (vcc))
    SELECT
        a.fuel_type,a.act_veh_type,
        IF(a.rank_ubus='T5', f.er_light_vcc, f.vcc) AS vcc, f.vcc AS vcc_activity,
        a.rank_ubus, a.model_year, 
---
-model_year+1 AS age,
        SUM(vmt)/327 AS vmt, SUM(a.pop) AS pop
    FROM 
---
 a
    INNER JOIN 
---
.ubus_fuel_type f
        USING (fuel_type)
    WHERE a.cal_year=
---

        AND a.gai =
---

    GROUP BY a.fuel_type,a.act_veh_type, a.rank_ubus, a.model_Year,f.vcc,f.er_light_vcc;
    
---
%s.ubus_activity_hr
---
.ubus_activity_hr (INDEX idx (`rank_ubus`, fuel_type, model_year))
    SELECT
        a.fuel_type, a.act_veh_type, a.vcc, a.vcc_activity, a.rank_ubus,
        a.model_year, b.hour, a.vmt
        * IF(b.vmt_run_freq = 0,
             
---
,
             b.vmt_run_freq) / 100 AS vmt
    FROM 
---
.ubus_activity_selected a
    INNER JOIN 
---
.vmt_hour_distribution b
        ON (a.vcc_activity=b.vcc);
    
---

    UPDATE 
---
.ubus_activity_hr
    SET
        fuel_type = 'CNG_Low'
    WHERE fuel_type = 'CNG'
        AND model_year >= 2018
        AND rank_ubus != 'T5'
        AND act_veh_type != 'Cutaway';
    
---
%s.ubus_activity_hr_spd
---

        CREATE TABLE 
---
.ubus_activity_hr_spd (INDEX idx(rank_ubus, fuel_type,model_year,speed_bin))
        SELECT
            a.fuel_type, a.vcc, a.vcc_activity, a.rank_ubus, a.model_year, a.hour,s.speed_bin,
            a.vmt*s.area_speed_fraction/100 AS vmt
        FROM 
---
.ubus_activity_hr a
        INNER JOIN 
---
.computed_area_speed_frac_ld s
            USING (hour)
        WHERE (s.veh_class_id = 18 and a.rank_ubus <> "T5") or (s.veh_class_id = 6 and a.rank_ubus = "T5") ;
        
---
```

#### `<module>.ubus_emissions_hd(mySQL, myScen, cyr, gai)`

```sql
calc_ubus.ubus_emissions_hd
---
, speed_bin
---
, -1 AS speed_bin
---
%s.ubus_activity_hr_spd
---
%s.ubus_scf_hd
---
speed_bin
---
%s.ubus_activity_hr
---
%s.computed_ubus_scf_hd
---

        CREATE TABLE 
---
.computed_ubus_scf_hd
        SELECT
            b.veh_class_id, a.fuel_type_er_heavy, model_year_group, b.hour,
            SUM(a.hc_scf * b.area_speed_fraction)/100 AS hc_scf,
            SUM(a.co_scf * b.area_speed_fraction)/100 AS co_scf,
            SUM(a.nox_scf * b.area_speed_fraction)/100 AS nox_scf,
            SUM(a.pm_scf * b.area_speed_fraction)/100 AS pm_scf,
            SUM(a.co2_scf * b.area_speed_fraction)/100 AS co2_scf
        FROM  
---
.ubus_scf_hd a
        INNER JOIN 
---
.computed_area_speed_frac_ld b
            USING (speed_bin)
        WHERE b.veh_class_id = 18
        GROUP BY b.Veh_Class_id, a.fuel_type_er_heavy, model_year_group, b.hour;
        
---
%s.ubus_ei_hd_temp1
---

    CREATE TABLE 
---
.ubus_ei_hd_temp1
    SELECT
        a.vcc, a.fuel_type, a.rank_ubus, a.model_year, a.hour 
---
,
        a.vmt* b.hc_zm * c.hc_scf/907184.74 AS hc,
        a.vmt* b.co_zm * c.co_scf/907184.74 AS co,
        a.vmt* b.noX_zm * c.nox_scf/907184.74 AS nox,
        a.vmt* b.pm_zm * c.pm_scf/907184.74 AS pm,
        a.vmt* b.co2_zm * c.co2_scf/907184.74 As co2
    FROM 
---
 a
    INNER JOIN 
---
.ubus_fuel_type f
        USING (fuel_type)
    INNER JOIN 
---
.ubus_model_year_group m
        USING (fuel_type_er_heavy, model_year)
    INNER JOIN 
---
.ubus_er_hd b
        USING (rank_ubus, fuel_type_er_heavy, model_year_group)
    INNER join 
---
 c
        USING (fuel_type_er_heavy, model_year_group,
---
)
    WHERE a.rank_ubus IN ("T6","T7") AND f.fuel_type_er_heavy IN ("DSL","CNG","CNG Low");
    
---

            UPDATE %s.ubus_ei_hd_temp1 set CO2=CO2*0.75 WHERE fuel_type='DSL_HYB';
            
---

                UPDATE %s.ubus_ei_hd_temp1 set PM=PM*0.15 WHERE fuel_type in ("DSL","DSL_HYB","DSL_Low") and model_year<2003;
                
---
.ubus_ei_hd_temp1
---
%s.ubus_ei_hd_temp2
---

            CREATE TABLE 
---
.ubus_ei_hd_temp2
            SELECT vcc, Model_Year, hour
---
,
            sum(HC) as HC, sum(CO) as CO, sum(NOX) as NOx,sum(PM) as PM,sum(CO2) as CO2
            FROM 
---
.ubus_ei_hd_temp1
            group by vcc, model_year,hour
---
;
            
---
%s.ubus_ei_hd
---
.ubus_ei_hd
            SELECT vcc, Model_Year, 1 as Process_ID,hour 
---
,1 as Pol_ID, HC as Emission
            FROM 
---
.ubus_ei_hd_temp2 as a;
            
---

            INSERT INTO 
---
,2 as Pol_ID, CO as Emission
            FROM 
---
, 3 as Pol_ID, NOx as Emission
            FROM 
---
,6 as Pol_ID, PM as Emission
            FROM 
---
,10 as Pol_ID, a.CO2 as Emission
            FROM 
---
.ubus_ei_hd
            SELECT a.vcc, a.Model_Year, 14 as Process_ID, a.Hour 
---
,
                6 as Pol_ID,
                SUM((c.pm_zm)*(a.VMT/907184.74)) AS Emission
            FROM 
---
 AS a
            INNER JOIN 
---
.def_model_year b
                ON (a.model_year = b.model_year)
            INNER JOIN 
---
.hd_bw_zmr c
                ON(c.my_range_hd_bw = b.my_range_hd_bw
                AND c.veh_class_brakewear = 'UBUS')
            INNER JOIN 
---
.def_veh_classification_code AS e
                ON(a.vcc_activity = e.vcc)
            WHERE a.rank_ubus in ("T6", "T7") AND a.fuel_type NOT IN ("GAS", "GAS_HYB")
            GROUP BY a.vcc,a.Model_Year,a.Hour 
---

    UPDATE 
---
.ubus_ei_hd
        SET Emission = 0.50*Emission
    WHERE process_id = 14
        AND
        vcc IN (33025)
    
---
.ubus_ei_hd
            select vcc, a.Model_Year, 13 as Process_ID, a.Hour
---
,
            6 as Pol_ID,
            sum(b.PM*a.VMT/907184.74) as Emission
            FROM 
---
.ubus_activity_hr as a
            INNER JOIN 
---
.hd_tw_emission_factor b ON a.rank_ubus= b.Veh_Class_Tirewear
            WHERE a.rank_ubus IN ("T6","T7") AND a.fuel_type NOT IN ("GAS", "GAS_HYB")
            GROUP BY a.vcc,a.Model_Year,a.Hour;

            
---

                INSERT INTO 
---
.ubus_ei_hd
                SELECT vcc, a.Model_Year, Process_ID, a.Hour
---
,8 as Pol_ID,
                Emission*(IF(vcc=32025,1.4417,(IF(Model_Year>2006,0.998,1.097)))) as Emission
                FROM 
---
.ubus_ei_hd a WHERE pol_ID= 1;
                
---
,9 as Pol_ID,
                Emission*(IF(vcc=32025,1.2664,(IF(Model_Year>2006,0.013972,0.1613687)))) as Emission
                FROM 
---
, 11 as Pol_ID,
                Emission*(IF(vcc=32025,0.058821,(IF(Model_Year>2006,0.9778817,0.9092082)))) as Emission
                FROM 
---
.ubus_ei_hd
            SELECT vcc, Model_Year, a.Process_ID, Hour 
---
,
            12 as Pol_ID,
            a.Emission*f.PM10 as Emission
            FROM 
---
.ubus_ei_hd a
            INNER JOIN 
---
.pm_frac f ON (a.Process_ID = f.Process_ID)
            WHERE a.Pol_ID=6 and f.CAT_NCAT = 'DSL';
            
---
.ubus_ei_hd
            SELECT VCC,Model_Year, a.Process_ID,  Hour 
---
,
            13 as Pol_ID,
            a.Emission*f.PM2_5 AS Emission
            FROM 
---
```

#### `<module>.ubus_emissions_ld(mySQL, myScen, cyr, gai)`

```sql
calc_ubus.ubus_emissions_ld
---
, a.speed_bin
---
, speed_bin 
---
, -1 AS Speed_Bin
---
%s.ubus_activity_hr_spd
---
%s.ubus_activity_hr
---
%s.ubus_ei_ld
---

            CREATE TABLE 
---
.ubus_ei_ld (INDEX idx (Model_Year, Process_ID, Pol_ID))
                    SELECT a.vcc_activity, a.model_year, b.process_id, a.hour 
---
,
                    pol_id, sum(a.VMT * b.ER * if((pol_id=10 and a.fuel_type in ('DSL_HYB')), 0.75, 1))/ 907184.74  as emission
                    FROM 
---
 a
                    INNER JOIN 
---
.emission_rate_temp b
                    USING (vcc, model_year, hour 
---
)
                    WHERE a.vcc in (21500,22500,31025)
                    AND b.process_ID = 1
                    GROUP BY a.vcc_activity, a.model_year, process_id, pol_ID,hour 
---

                    ;
                    
---

            INSERT INTO %s.ubus_ei_ld
                    SELECT a.vcc_activity,  a.model_year, b.process_id, s2.hour %s,
                    pol_id,
                    sum(a.pop * s1.Vehicle_start * s2.start_run_freq / 100 * b.ER / 907184.74) as emission
                    FROM %s.ubus_activity_selected a
                    INNER JOIN (select * from %s.veh_start where gai= %s and vcc=31025) as s1  using (age)
                    INNER JOIN (select * from %s.start_hour_distribution
---
 where vcc=31025) as s2
                    INNER JOIN %s.emission_rate_temp b
                    ON a.vcc=b.vcc and a.model_year = b.model_year AND s2.hour = b.hour
                    WHERE a.vcc in (21500,22500,31025)
                    AND b.process_ID = 3
                    GROUP BY a.vcc_activity, a.model_year, process_id,pol_ID, hour;
                    
---

            INSERT INTO 
---
.ubus_ei_ld
            select a.vcc_activity, a.Model_Year, b.Process_ID, a.Hour
---
,
            pol_id, sum(a.VMT*b.ER)/907184.74  as emission
            from 
---
 a
            INNER JOIN 
---
.emission_rate_temp b
            USING (vcc, model_year, hour 
---
)
            WHERE a.vcc in (21500,22500,31025)
                    AND b.process_ID = 14
            GROUP BY a.vcc_activity,a.Model_Year,process_id, pol_ID, a.Hour
---
;

            
---

    UPDATE 
---
.ubus_ei_ld
        SET Emission = 0.50*Emission
    WHERE process_id IN (14)
        AND
        vcc_activity IN (33025)
    
---
.emission_rate_temp b
            ON a.vcc = b.vcc AND a.model_year = b.model_year AND a.hour = b.hour

            WHERE a.vcc in (21500,22500,31025)
                    AND b.process_ID = 13
            GROUP BY a.vcc_activity,a.Model_Year,process_id, pol_ID, a.Hour;

            
---
```

#### `<module>.ubus_insert_results(mySQL, myScen, cyr, gai, output_table)`

```sql
calc_ubus.ubus_insert_results
---
, Speed_Bin
---
 AND model_year IN (
---
 WHERE model_year IN (
---
, 3 as cat_id
---
, cat_id
---
%s.ubus_ei_temp
---

            CREATE TABLE 
---
.ubus_ei_temp
            (INDEX idx (vcc, Process_ID, Pol_ID))
            SELECT vcc, model_year,process_id, hour
---
,
                Pol_ID 
---
, emission
            FROM 
---
.ubus_ei_hd
            
---

            
---

            INSERT INTO 
---
.ubus_ei_temp
            SELECT vcc_activity, model_year,process_id, hour
---
, Pol_ID 
---
.ubus_ei_ld
            
---
UPDATE %s.ubus_ei_temp SET cat_id=1 where VCC in (31025,34025)
---
UPDATE %s.ubus_ei_temp SET cat_id=3 where VCC in (32025)
---
UPDATE %s.ubus_ei_temp SET cat_id=-1 where VCC in (33025)
---
INSERT INTO 
---
.ubus_ei_temp
                            SELECT  a.vcc,a.model_year,a.process_id, a.hour 
---
 ,14 as pol_id 
---
,
                            Sum(a.Emission*b.Factor*If(c.fuel_id=1,
---
,if(c.fuel_ID=2,0.090, 0.123))) AS emission
                            FROM 
---
.ubus_ei_temp a
                            INNER JOIN 
---
.def_veh_classification_code c USING (vcc)
                            INNER JOIN 
---
.fuel_conversion_factor b USING (Fuel_ID,Pol_ID)
                            WHERE a.process_id<4 and a.Pol_ID in (1,2,10)
                            GROUP BY a.vcc, a.model_year,a.process_id, a.hour 
---
;
                            
---
.ubus_ei_temp
                        SELECT  a.vcc,a.model_year,a.process_id, a.hour 
---
 ,5 as pol_Id 
---
,
                        a.Emission*if(c.fuel_id=2,
---
) AS emission
                        FROM 
---
.ubus_ei_temp a
                        inner join 
---
.def_veh_classification_code c using (vcc)
                        WHERE a.pol_id=14 and a.process_id<4 and c.fuel_id<>4;
                        
---

        INSERT INTO 
---

        SELECT 
---
 as Cal_Year, 
---
 as Month, 
---
 as GAI,  
---
, Pol_ID, sum(emission)
        FROM 
---
.ubus_ei_temp
        WHERE Pol_ID in (
---
 and emission > 0
        GROUP BY 
---
, pol_id;
        
---
```

### `calc_ubus_emrate.pyc`

#### `<module>.ubus_activity(mySQL, myScen, cyr, gai)`

```sql
calc_ubus_emrate.ubus_activity
---
.ubus_activity_selected
---

    CREATE TABLE 
---
.ubus_activity_selected (INDEX idx (vcc))
    SELECT
        a.fuel_type,a.act_veh_type,
        IF(a.rank_ubus='T5', f.er_light_vcc, f.vcc) AS vcc, f.vcc AS vcc_activity,
        a.rank_ubus, a.model_year, 
---
-model_year+1 AS age,
        SUM(vmt)/327 AS vmt, SUM(a.pop) AS pop
    FROM 
---
 a
    INNER JOIN 
---
.ubus_fuel_type f
        USING (fuel_type)
    WHERE a.cal_year = 
---

        AND a.gai = 
---

    GROUP BY a.fuel_type, a.act_veh_type, a.rank_ubus, a.model_year, f.vcc, f.er_light_vcc;
    
---

    UPDATE 
---
.ubus_activity_selected
    SET
        fuel_type='CNG_Low'
    WHERE fuel_type = 'CNG'
        AND model_year>=2018
        AND rank_ubus!='T5'
        AND act_veh_type != 'Cutaway';
    
---
```

#### `<module>.ubus_emissions_hd(mySQL, myScen, cyr, gai)`

```sql
calc_ubus_emrate.ubus_emissions_hd
---
, c.speed_bin as speed_time
---
AND c.speed_bin IN (
---
.ubus_activity_selected
---
.ubus_scf_hd
---
.ubus_ei_hd_temp1
---

    CREATE TABLE 
---
.ubus_ei_hd_temp1
    SELECT
        a.vcc, a.fuel_type, a.rank_ubus, a.model_year
---
,
            a.vmt* b.hc_zm * c.hc_scf AS hc,
            a.vmt* b.co_zm * c.co_scf AS co,
            a.vmt* b.nox_zm * c.nox_scf AS nox,
            a.vmt* b.pm_zm * c.pm_scf AS pm,
            a.vmt* b.co2_zm * c.co2_scf AS co2
    FROM 
---
 a
    INNER JOIN 
---
.ubus_fuel_type f
        USING (fuel_type)
    INNER JOIN 
---
.ubus_model_year_group m
        USING (fuel_type_er_heavy, model_year)
    INNER JOIN 
---
.ubus_er_hd b
        USING (rank_ubus, fuel_type_er_heavy, model_year_group)
    INNER join 
---
 c
        USING (fuel_type_er_heavy, model_year_group)
    WHERE a.rank_ubus IN ("T6","T7") AND f.fuel_type_er_heavy IN ("DSL","CNG","CNG Low") 
---
;
           
---

            UPDATE 
---
.ubus_ei_hd_temp1 set CO2=CO2*0.75 WHERE fuel_type='DSL_HYB';
            
---

                UPDATE 
---
.ubus_ei_hd_temp1 set PM=PM*0.15 WHERE fuel_type in ("DSL","DSL_HYB","DSL_Low") and model_year<2003;
                
---
model_year
---
.ubus_ei_hd_temp2
---

            CREATE TABLE 
---
.ubus_ei_hd_temp2
            SELECT vcc, Model_Year, speed_time,
            sum(HC) as HC, sum(CO) as CO, sum(NOX) as NOx,sum(PM) as PM,sum(CO2) as CO2
            FROM 
---
.ubus_ei_hd_temp1
            group by vcc, model_year, speed_time;
            
---
.ubus_ei_hd
---
.ubus_ei_hd
            SELECT vcc, Model_Year, 1 as Process_ID,0 as PID, speed_time,1 as Pol_ID, HC as Emission
            FROM 
---
.ubus_ei_hd_temp2 as a;
            
---

            INSERT INTO 
---
.ubus_ei_hd
            SELECT vcc, Model_Year, 1 as Process_ID,0 as PID, speed_time,2 as Pol_ID, CO as Emission
            FROM 
---
.ubus_ei_hd
            SELECT vcc, Model_Year, 1 as Process_ID,0 as PID, speed_time, 3 as Pol_ID, NOx as Emission
            FROM 
---
.ubus_ei_hd
            SELECT vcc, Model_Year, 1 as Process_ID,0 as PID, speed_time,6 as Pol_ID, PM as Emission
            FROM 
---
.ubus_ei_hd
            SELECT vcc, Model_Year, 1 as Process_ID,0 as PID, speed_time,10 as Pol_ID, a.CO2 as Emission
            FROM 
---
.ubus_ei_hd
            select a.vcc, a.Model_Year, 14 as Process_ID,0 as PID 
---
,
            6 as Pol_ID,
            SUM(f.pm_zm*a.VMT) AS Emission
            FROM 
---
.ubus_activity_selected as a
            INNER JOIN 
---
.def_model_year AS b
                ON (a.model_year = b.model_year)
            INNER JOIN 
---
.hd_bw_zmr AS f
                ON(f.my_range_hd_bw = b.my_range_hd_bw
                AND f.veh_class_brakewear = 'UBUS')
            INNER JOIN 
---
.def_veh_classification_code AS e
                ON(a.vcc_activity = e.vcc)
            INNER JOIN 
---
.hd_bw_scf AS c
                ON(c.my_range_hd_bw = f.my_range_hd_bw
                AND c.veh_class_brakewear = 'UBUS'
                
---
)
            WHERE a.rank_ubus in ("T6","T7") and a.fuel_type not in ("GAS","GAS_HYB")
            GROUP BY a.vcc,a.Model_Year, process_id, pid, speed_time;

            
---
ALTER TABLE 
---
.ubus_ei_hd
                    CHANGE COLUMN `PID` `PID` INT(1) NULL DEFAULT NULL ,
                    CHANGE COLUMN `speed_time` `speed_time` INT(11) NULL DEFAULT NULL ;
---
.ubus_ei_hd
            select vcc, a.Model_Year, 13 as Process_ID,0 as PID , -1 AS speed_time,
            6 as Pol_ID,
            sum(b.PM*a.VMT) as Emission
            FROM 
---
.hd_tw_emission_factor b ON a.rank_ubus= b.Veh_Class_Tirewear
            WHERE a.rank_ubus in ("T6","T7") and a.fuel_type not in ("GAS","GAS_HYB")
            GROUP BY a.vcc,a.Model_Year;

            
---

                INSERT INTO 
---
.ubus_ei_hd
                SELECT vcc, a.Model_Year, Process_ID,0 as PID, speed_time,8 as Pol_ID,
                Emission*(IF(vcc=32025,1.4417,(IF(Model_Year>2006,0.998,1.097)))) as Emission
                FROM 
---
.ubus_ei_hd a WHERE pol_ID= 1;
                
---
.ubus_ei_hd
                SELECT vcc, a.Model_Year, Process_ID,0 as PID, speed_time,9 as Pol_ID,
                Emission*(IF(vcc=32025,1.2664,(IF(Model_Year>2006,0.013972,0.1613687)))) as Emission
                FROM 
---
.ubus_ei_hd
                SELECT vcc, a.Model_Year, Process_ID,0 as PID, speed_time, 11 as Pol_ID,
                Emission*(IF(vcc=32025,0.058821,(IF(Model_Year>2006,0.9778817,0.9092082)))) as Emission
                FROM 
---
.ubus_ei_hd
            SELECT vcc, Model_Year, a.Process_ID,0 as PID, speed_time,
            12 as Pol_ID,
            a.Emission*f.PM10 as Emission
            FROM 
---
.ubus_ei_hd a
            INNER JOIN 
---
.pm_frac f ON (a.Process_ID = f.Process_ID)
            WHERE a.Pol_ID=6 and f.CAT_NCAT = 'DSL';
            
---
.ubus_ei_hd
            SELECT VCC,Model_Year, a.Process_ID,0 as PID, speed_time,
            13 as Pol_ID,
            a.Emission*f.PM2_5 AS Emission
            FROM 
---
```

#### `<module>.ubus_emissions_ld(mySQL, myScen, cyr, gai)`

```sql
calc_ubus_emrate.ubus_emissions_ld
---
%s.ubus_activity_selected
---
%s.ubus_ei_ld
---

            CREATE TABLE 
---
.ubus_ei_ld (INDEX idx (Model_Year, Process_ID,PID, Pol_ID))
                    SELECT a.vcc_activity, a.model_year, b.process_id,b.PID,b.speed_time,
                    pol_id, sum(a.VMT * b.ER * if((pol_id=10 and a.fuel_type in ('DSL_HYB')), 0.75, 1))  as emission
                    FROM 
---
 a
                    INNER JOIN 
---
.emission_rate_temp b USING (VCC,model_year)
                    WHERE a.vcc in (21500,22500,31025)
                    AND b.process_ID = 1
                    GROUP BY a.vcc_activity, a.model_year, process_id,b.PID, pol_ID,speed_time
                    ;
                    
---

            INSERT INTO 
---
.ubus_ei_ld
                    SELECT a.vcc_activity,  a.model_year, b.process_id,b.PID,b.speed_time,
                    pol_id, sum(a.pop * s1.Vehicle_start * b.ER) as emission
                    FROM 
---
 a
                    INNER JOIN (select * from 
---
.veh_start where gai= 
---
 and vcc=31025) as s1  using (age)
                    INNER JOIN 
---
.emission_rate_temp b ON a.vcc = b.vcc AND a.model_year = b.model_year
                    WHERE a.vcc in (21500,22500,31025)
                    AND b.process_ID in (3)
                    GROUP BY a.vcc_activity, a.model_year, b.process_id,b.PID,b.pol_ID,b.speed_time;
                    
---
.ubus_ei_ld
            select a.vcc_activity, a.Model_Year, b.Process_ID,b.PID,b.speed_time,
            b.pol_id, sum(a.VMT*b.ER)  as emission
            from 
---
 a
            INNER JOIN 
---
.emission_rate_temp b
            ON a.vcc = b.vcc
            AND a.model_year = b.model_year
            WHERE a.vcc in (21500,22500,31025)
            AND b.process_ID in (13,14)
            GROUP BY a.vcc_activity,a.Model_Year,b.process_id,b.PID, b.pol_ID,b.speed_time;

            
---
```

#### `<module>.ubus_insert_results(mySQL, myScen, cyr, gai, output_table)`

```sql
calc_ubus_emrate.ubus_insert_results
---
, 3 as cat_id
---
, 1 as cat_id
---
,a.cat_id
---
%s.ubus_ei_temp
---

            CREATE TABLE 
---
.ubus_ei_temp (INDEX idx (vcc, Process_ID, Pol_ID))
            SELECT vcc_activity as vcc, model_year,PID,process_id, speed_time, Pol_ID 
---
, emission
            FROM 
---
.ubus_ei_ld;
            
---

            INSERT INTO 
---
.ubus_ei_temp
            SELECT vcc, model_year,PID,process_id, speed_time, Pol_ID 
---
.ubus_ei_hd
            where process_ID in (13,14);
            
---

    INSERT INTO 
---
.ubus_ei_temp
    SELECT a.vcc, a.model_year, b.pid, a.process_id, a.speed_time, a.pol_id 
---
, emission
    FROM 
---
.ubus_ei_hd a,
        (SELECT DISTINCT pid FROM 
---
.run_temp_rhum) b
    WHERE a.process_id = 1;
    
---

    UPDATE 
---
.ubus_ei_temp
        SET Emission = 0.50*Emission
    WHERE process_id IN (14)
        AND
        vcc = 33025
    
---
INSERT INTO 
---
.ubus_ei_temp
                            SELECT  a.vcc,a.model_year,a.PID,a.process_id, a.speed_time,14 as pol_id 
---
,
                            Sum((1/907184.74)*a.Emission*b.Factor*If(c.fuel_id=1,
---
,if(c.fuel_ID=2,90, 123))) AS emission
                            FROM 
---
.ubus_ei_temp a
                            inner join 
---
.def_veh_classification_code c using (vcc)
                            INNER JOIN 
---
.fuel_conversion_factor b USING (Fuel_ID,Pol_ID)
                            WHERE a.process_id<4 and a.Pol_ID in (1,2,10)
                            GROUP BY a.vcc, a.model_year,a.process_id,a.PID, a.speed_time  
---
;
                            
---
.ubus_ei_temp
                        SELECT  a.vcc,a.model_year,a.PID,a.process_id, speed_time,5 as pol_Id 
---
,
                        a.Emission*if(c.fuel_id=2,
---
) AS emission
                        FROM 
---
.ubus_ei_temp a
                        inner join 
---
.def_veh_classification_code c using (vcc)
                        WHERE a.pol_id=14 and a.process_id<4 and c.fuel_id<>4;
                        
---
 AND model_year IN (
---
 SELECT 
---
 as cal_year, 
---
 as month, 
---
 as gai,
        vcc, model_year,PID, speed_time, process_id, Pol_ID 
---
,sum(emission) as emission
        from 
---
.ubus_ei_temp a
        WHERE Pol_ID in (
---
) and emission is not null 
---

        group by vcc, model_year,PID, speed_time, process_id, Pol_ID 
---
 ;
        
---
```

### `common/db.pyc`

#### `<module>.EFMySQL.copy_table(self, table_org, table_copy, where)`

```sql
Create a copy `table_copy` from `table_org`
---
CREATE TABLE 
---
 LIKE 
---
INSERT 
---
 SELECT * FROM 
---
```

### `common/utils.pyc`

#### `<module>.create_db_version_table(mySQL, preprocessed, version)`

```sql
.db_version
---

        TRUNCATE 
---
.db_version
        
---

        CREATE TABLE 
---
.db_version (
        `version` SMALLINT DEFAULT NULL
        )
        
---

    INSERT INTO 
---
.db_version (version) VALUES ('
---
');
    
---
```

### `create_tables.pyc`

#### `<module>.create_er_table(mySQL)`

```sql
create_tables.create_er_table
---
%s.exh_ber
---
%s.exh_ber_final
---
%s.evap_running_loss
---
%s.evap_rest_drnl
---
%s.evap_hotsoak
---
CREATE TABLE 
---
.exh_ber (
        cyr int(11) DEFAULT NULL,
        gai int(11) DEFAULT NULL,
        tech_group_id int(11) DEFAULT NULL,
        model_year int(11) DEFAULT NULL,
        veh_class_id int(11) DEFAULT NULL,
        vcc int(11) DEFAULT NULL,
        age int(11) DEFAULT NULL,
        fuel_id int(11) DEFAULT NULL,
        pol_id int(11) DEFAULT NULL,
        mode_id int(11) DEFAULT NULL,
        ber_no_im varchar(45) DEFAULT NULL,
        ber_im varchar(45) DEFAULT NULL,
        KEY a1 (Veh_Class_ID,Age,Tech_Group_ID,Pol_ID,Mode_ID));
---
.exh_ber_final (
        cyr int(11) DEFAULT NULL,
        month int(11) DEFAULT NULL,
        gai int(11) DEFAULT NULL,
        tech_group_id int(11) DEFAULT NULL,
        model_year int(11) DEFAULT NULL,
        veh_class_id int(11) DEFAULT NULL,
        vcc int(11) DEFAULT NULL,
        age int(11) DEFAULT NULL,
        fuel_id int(11) DEFAULT NULL,
        pol_id int(11) DEFAULT NULL,
        mode_id int(11) DEFAULT NULL,
        ber_no_im double DEFAULT NULL,
        ber_im double DEFAULT NULL,
        KEY a1 (veh_class_id,fuel_id,model_year),
        KEY a2 (fuel_id,pol_id,mode_id),
        KEY a3 (pol_id));
---
.evap_ber
---
.evap_ber (
        `cal_year` SMALLINT NOT NULL,
        `gai` TINYINT NOT NULL,
        `model_year` SMALLINT NOT NULL,
        `veh_class_id` TINYINT NOT NULL,
        `hour` TINYINT NOT NULL,
        `process_id` TINYINT NOT NULL,
        `ber_im` FLOAT NOT NULL,
        PRIMARY KEY (veh_class_id, model_year, hour, process_id),
        INDEX (process_id));
---
```

#### `<module>.create_final_tables(mySQL, myScen)`

```sql
create_tables.create_final_tables
---
.final_emission
---

    CREATE TABLE 
---
.final_emission (
        cal_year year(4) NOT NULL,
        month TINYINT(3) unsigned NOT NULL,
        gai TINYINT(3) unsigned NOT NULL,
        veh_class_id TINYINT(3) unsigned NOT NULL,
        fuel_id TINYINT(3) unsigned NOT NULL,
        vcc INT NOT NULL,
        model_year YEAR(4) NOT NULL,
        hour TINYINT(3) unsigned NOT NULL,
        speed_bin TINYINT(3) DEFAULT NULL,
        process_id TINYINT(3) unsigned NOT NULL,
        pol_id TINYINT(3) unsigned NOT NULL,
        cat_id TINYINT(3) NOT NULL,
        emission DOUBLE NOT NULL
    )
---
.final_emission_summary
---
.final_emission_summary
        (INDEX idx (cal_year, gai, 
---
, pol_id))
    SELECT cal_year, month, gai, 
---
, pol_id, emission
    FROM 
---
.final_emission;
    
---
```

#### `<module>.create_temp_rhum_table(mySQL, gai, month)`

```sql
create_tables.create_temp_rhum_table
---
.run_temp_rhum
---
CREATE TABLE 
---
 AS
    SELECT d.hour AS pid, temperature, rhum
    FROM 
---
.temp_rhum d
    WHERE d.gai = 
---
 AND d.month = 
---
```

#### `<module>.emrate_create_ber_table(mySQL)`

```sql
create_tables.emrate_create_ber_table
---
%s.exh_ber
---
%s.exh_ber_final
---
%s.evap_running_loss
---
%s.evap_rest_drnl
---
%s.evap_hotsoak
---
CREATE TABLE 
---
.exh_ber (
        cyr int(11) DEFAULT NULL,
        gai int(11) DEFAULT NULL,
        tech_group_id int(11) DEFAULT NULL,
        model_year int(11) DEFAULT NULL,
        veh_class_id int(11) DEFAULT NULL,
        vcc int(11) DEFAULT NULL,
        age int(11) DEFAULT NULL,
        fuel_id int(11) DEFAULT NULL,
        pol_id int(11) DEFAULT NULL,
        mode_id int(11) DEFAULT NULL,
        ber_no_im varchar(45) DEFAULT NULL,
        ber_im varchar(45) DEFAULT NULL,
        KEY a1 (veh_class_id,age,tech_group_id,pol_id,mode_id));
---
.exh_ber_final (
        cyr int(11) DEFAULT NULL,
        month int(11) DEFAULT NULL,
        gai int(11) DEFAULT NULL,
        tech_group_id int(11) DEFAULT NULL,
        model_year int(11) DEFAULT NULL,
        veh_class_id int(11) DEFAULT NULL,
        vcc int(11) DEFAULT NULL,
        age int(11) DEFAULT NULL,
        fuel_id int(11) DEFAULT NULL,
        pol_id int(11) DEFAULT NULL,
        mode_id int(11) DEFAULT NULL,
        ber_no_im double DEFAULT NULL,
        ber_im double DEFAULT NULL,
        KEY a1 (veh_class_id,fuel_id,model_year),
        KEY a2 (fuel_id,pol_id,mode_id),
        KEY a3 (pol_id,fuel_id));
---
.evap_ber
---
.evap_ber (
        `cal_year` SMALLINT NULL DEFAULT NULL,
        `gai` TINYINT NULL DEFAULT NULL,
        `model_year` SMALLINT NOT NULL,
        `veh_class_id` TINYINT NOT NULL,
        `hour` TINYINT NOT NULL,
        `process_id` TINYINT NOT NULL,
        `ber_im` FLOAT NULL DEFAULT NULL,
        PRIMARY KEY (veh_class_id, model_year, hour, process_id),
        INDEX (process_id));
---
```

#### `<module>.emrate_create_er_table(mySQL, myScen)`

```sql
create_tables.emrate_create_er_table
---
cat_id tinyint(3) NOT NULL,
---
.er_emission
---

        CREATE TABLE 
---
.er_emission (
            cal_year YEAR(4) NOT NULL,
            month TINYINT NOT NULL,
            gai TINYINT NOT NULL,
            vcc INT NOT NULL,
            model_year YEAR(4) NOT NULL,
            pid INT NULL,
            speed_time SMALLINT DEFAULT NULL,
            process_id TINYINT NOT NULL,
            pol_id TINYINT NOT NULL,
            
---

            emission DOUBLE NOT NULL,
            KEY (vcc, gai)
        )
        
---
```

### `emrate_er_aggregation.pyc`

#### `<module>.emrate_er_aggregation(mySQL, myScen, preprocessed_table, preprocess_act_tab, use_preprocessed)`

```sql
emrate_er_aggregation.emrate_er_aggregation
---
AND vcc IN (
---
AND model_year IN (
---
, model_year
---

            CREATE TABLE 
---
.activity_agg
                (PRIMARY KEY (vcc, process_id 
---
))
            SELECT cal_year, gai, vcc, process_id 
---
, SUM(activity) AS activity
            FROM 
---

            WHERE cal_year = 
---
 AND gai = 
---

            GROUP BY cal_year, gai, vcc, process_id 
---

            
---
generating 
---
.activity_agg from 
---
 seconds
---
b.emfac_current
---
b.emfac202x
---
b.emfac2011
---
b.emfac2007
---
b.truck1_truck2_nontruck
---
b.truck_nontruck
---
Invalid veh_class_str: 
---
County
---
c.county_name
---
 INNER JOIN 
---
.def_areas c USING (gai)
---
Air District
---
c.air_district_name
---
Air Basin
---
c.air_basin_name
---
Statewide
---
'Statewide'
---
, a.model_year
---
, a.cat_id
---
, cat_id
---
, b.fuel_abbrev
---
, fuel_abbrev
---
, a.fuel_abbrev
---
.activity_agg_veh
---

        CREATE TABLE 
---
.activity_agg_veh
            (INDEX idx(cal_year, area, veh_category_name 
---
, process_id 
---
))
        SELECT a.cal_year, 
---
 AS area, 
---
 AS
            veh_category_name 
---
, a.process_id 
---
,
            SUM(a.activity) AS activity
        FROM 
---
.activity_agg a
        INNER JOIN 
---
.def_veh_classification_code b USING (vcc)
        
---

        WHERE vcc in (
---
)
        GROUP BY a.cal_year 
---

        HAVING SUM(a.activity) > 0;
---
.emission_temp_agg
---
.emission_temp_agg
                (INDEX (cal_year, area, veh_category_name 
---
),
                INDEX (process_id))
            SELECT a.cal_year, 
---
 AS area, a.month, 
---
 AS
                veh_category_name 
---
, a.pid, a.process_id,
                a.speed_time 
---
, a.pol_id, a.emission
            FROM 
---
.er_emission a
            INNER JOIN 
---
.def_veh_classification_code b USING (vcc)
            
---
.er_emission_dependent
---

                INSERT INTO 
---
.emission_temp_agg
                SELECT a.cal_year, 
---
 AS
                    veh_category_name 
---
, a.pid, a.process_id,
                    a.speed_time 
---
, a.pol_id, a.emission
                FROM 
---
.er_emission_dependent a
                INNER JOIN 
---
.def_veh_classification_code b USING (vcc)
                
---

                
---
, a.pol_id, SUM(a.emission) AS emission
            FROM 
---

            GROUP BY a.cal_year 
---
, a.month, a.PID, a.process_id, a.speed_time 
---
,
                a.pol_id
---
, a.pol_id, SUM(a.emission) AS emission
                FROM 
---

                GROUP BY a.cal_year 
---

                    
---
,
                    a.pol_id
---
.emission_rate_aggregated
---
a.process_id IN (2, 13, 14)
---
a.process_id IN (2, 13, 14, 101, 102, 103, 104, 105, 106, 107, 108, 109)
---
a.process_id IN (2, 13, 14, 5, 6, 12)
---
.final_emission_rate
---
.final_emission_rate AS
        SELECT a.cal_year, a.area, a.month, a.veh_category_name 
---
,
            IF(a.process_id = 1, c.temperature,
                                 IF(
---
, NULL, a.pid)
            ) AS temperature,
            IF(a.process_id = 1, c.rhum, NULL) AS rhum,
            a.process_id, a.speed_time 
---
, a.pol_id,
            a.emission / b.activity AS er
        FROM 
---
.emission_temp_agg a
        INNER JOIN 
---
.activity_agg_veh b
            USING (cal_year, area, veh_category_name 
---
)
        LEFT JOIN 
---
.run_temp_rhum c USING (pid)
        
---
```

### `energy_consumption.pyc`

#### `<module>.calculate_energy_consumption(myScen, mySQL, vmt_table)`

```sql
Calculates energy consumption from the eletrical grid (kWhr) for PHEVs and BEVs

    Args:
        mySQL: EFMySQL instance
        vmt_table: final vmt table
    
---
cat_id
---
, 1 AS cat_id
---
, -1 AS cat_id
---
AND a.cat_id = 1
---
, cat_id
---
, hour
---
, b.hour
---
, a.hour
---
AND a.hour = b.hour
---
model_year
---
, model_year
---
AND model_year IN (
---
, a.model_year
---
AND a.model_year = b.model_year
---

    ALTER TABLE 
---

    ADD COLUMN evmt DOUBLE NULL DEFAULT 0 AFTER vmt,
    ADD COLUMN energy_cons DOUBLE NULL DEFAULT 0 AFTER evmt
---

        CREATE TABLE 
---
.vmt_original
        SELECT * FROM 
---
.vmt_temp_aggregated
---
.vmt_temp_aggregated
        SELECT 
---
,
            SUM(vmt) AS vmt
        FROM 
---
 b
        GROUP BY 
---
;
        
---
.phev_evmt_temp_aggregated
---
.phev_evmt_aggregated
        SELECT cyr AS cal_year, gai, vcc 
---
,
            SUM(evmt) AS vmt
        FROM 
---
.phev_vmt
        WHERE cyr IN (
---
) AND GAI IN (
---
) AND
            veh_class_id IN (
---

        GROUP BY cyr, gai, vcc 
---

        DELETE 
---
 FROM 
---

        INNER JOIN 
---
.bev_phev_econs
        USING (vcc)
        
---

            INSERT INTO 
---

                , speed_bin, vmt, evmt, energy_cons)
            SELECT 
---

                
---
 , a.speed_bin, 0 AS vmt, (a.evmt_frac * b.vmt)
                AS evmt, (a.evmt_frac * a.econs_per_mile * b.vmt * a.stop_cor *
                a.chargeloss_cor) AS energy_cons
            FROM 
---
.bev_phev_econs a
            INNER JOIN 
---
.vmt_temp_aggregated b USING (vcc)
            WHERE a.type = 'BEV'
            
---
, speed_bin, vmt, evmt, energy_cons)
            SELECT 
---
, a.speed_bin, 0 AS vmt, (a.evmt_frac * b.vmt)
                AS evmt, (a.evmt_frac * a.econs_per_mile * b.vmt * a.stop_cor *
                a.chargeloss_cor) AS energy_cons
            FROM 
---
.phev_evmt_aggregated b USING (vcc)
            WHERE a.type = 'PHEV'
            
---

            UPDATE 
---
 a
            INNER JOIN 
---
.vmt_original b
                USING (cal_year, gai, vcc 
---
, speed_bin)
            SET a.vmt = b.vmt
            WHERE a.vcc IN (15100, 25100, 25200, 25300)
            
---
;
            
---
, vmt, evmt, energy_cons)
            SELECT 
---
, 0 AS vmt, SUM(a.evmt_frac * b.vmt) AS evmt,
                SUM(a.evmt_frac * a.econs_per_mile * b.vmt * a.stop_cor *
                a.chargeloss_cor) AS energy_cons
            FROM 
---
.vmt_temp_aggregated b USING (vcc)
            WHERE a.type = 'BEV'
            GROUP BY 
---

            
---
.phev_evmt_aggregated b USING (vcc)
            WHERE a.type = 'PHEV'
            GROUP BY 
---
)
            SET a.vmt = b.vmt
            WHERE a.vcc IN (15100, 25100, 25200, 25300)
            
---
.vmt_original
---

        UPDATE 
---
 a
        INNER JOIN 
---
.def_veh_classification_code b
            ON a.vcc = b.vcc AND fuel_id = 3
        INNER JOIN 
---
.hd_econs c
            ON c.category = b.emfac2007
        INNER JOIN 
---
.hd_econs_scf d
            ON a.speed_bin= d.speed_bin AND b.emfac2007 = d.category
        SET a.energy_cons = c.econs_per_mile * d.scf * a.vmt
        
---
.def_veh_classification_code b
            ON a.vcc = b.vcc AND fuel_id = 3 AND
                emfac_current NOT IN ('LDA', 'LDT1', 'LDT2', 'MDV')
        SET a.evmt = vmt,
            a.vmt = 0;
        
---

                CREATE TABLE 
---
.hd_vmt_temp
                    (INDEX idx (vcc 
---
))
                SELECT a.vcc 
---
, SUM(a.vmt *
                    e.econs_per_mile * f.scf * d.area_speed_fraction / 100
                    * IF(v.vmt_run_freq = 0,
                         
---
,
                         v.vmt_run_freq) / 100) AS energy_cons
                FROM 
---
 a
                INNER JOIN 
---
.vmt_hour_distribution v
                    ON a.vcc = v.vcc
                INNER JOIN 
---
.def_veh_classification_code b
                    ON a.vcc = b.vcc AND b.fuel_id = 3
                INNER JOIN 
---
.def_veh_class_hd c
                    ON c.veh_category_id = b.veh_category_id
                INNER JOIN 
---
.computed_area_speed_frac_hd d
                    ON d.veh_category_id = c.veh_category_id AND d.hour = v.hour
                INNER JOIN 
---
.hd_econs e
                    ON b.emfac2007 = e.category
                INNER JOIN 
---
.hd_econs_scf f
                    ON d.speed_bin = f.speed_bin AND b.emfac2007 = f.category
                WHERE b.light_heavy = 'heavy duty'
                GROUP BY vcc 
---

                INSERT INTO 
---
.hd_vmt_temp
                    (vcc 
---
, energy_cons)
                SELECT a.vcc 
---
,
                    SUM(a.vmt * e.econs_per_mile * f.scf
                    * IF(v.vmt_run_freq = 0,
                         
---
.hd_econs_scf f
                    ON f.speed_bin = 20 AND b.emfac2007 = f.category
                WHERE b.emfac_current = 'PTO'
                GROUP BY vcc 
---

                UPDATE 
---
.hd_vmt_temp b
                    ON a.vcc = b.vcc 
---

                SET a.energy_cons = b.energy_cons,
                    evmt = vmt,
                    vmt = 0;
                
---
,
                    SUM(a.vmt * e.econs_per_mile * f.scf
                        * d.area_speed_fraction / 100
                        * IF(v.vmt_run_freq = 0,
                            
---
,
                            v.vmt_run_freq) / 100) AS energy_cons
                FROM 
---
.hd_area_speed_frac d
                    ON d.veh_vocation=c.veh_vocation AND d.hour = v.hour
                INNER JOIN 
---
,
                    SUM(a.vmt * e.econs_per_mile * f.scf
                        * IF(v.vmt_run_freq = 0,
                            
---

            CREATE TABLE 
---
.ld_vmt_temp
                (INDEX idx (vcc 
---
))
            SELECT a.vcc 
---
,
                SUM(a.vmt * e.econs_per_mile * f.scf
                    * d.area_speed_fraction / 100
                    * IF(v.vmt_run_freq = 0,
                         
---
,
                         v.vmt_run_freq) / 100) AS energy_cons
            FROM 
---
.vmt_hour_distribution v
                ON a.vcc = v.vcc
            INNER JOIN 
---
.def_veh_classification_code b
                ON a.vcc = b.vcc AND b.fuel_id = 3
            INNER JOIN 
---
.computed_area_speed_frac_ld d
                ON (b.veh_class_id = d.veh_class_id and v.hour = d.hour)
            INNER JOIN 
---
.hd_econs e
                ON b.emfac2007 = e.category
            INNER JOIN 
---
.hd_econs_scf f
                ON f.speed_bin = d.speed_bin AND b.emfac2007 = f.category
            WHERE b.light_heavy = 'light duty'
                AND a.vcc IN (23600, 23700, 33025, 33028)
            GROUP BY vcc 
---
.ld_vmt_temp b
            ON (a.vcc = b.vcc 
---
)
            SET a.energy_cons = b.energy_cons,
            evmt = vmt,
            vmt = 0;
            
---
.lhd_vmt_temp
                (INDEX idx (vcc 
---
,
                SUM(a.vmt * e.econs_per_mile * f.scf * d.area_speed_fraction /
                100 * v.vmt_run_freq / 100) AS energy_cons
            FROM 
---
.vmt_hour_electric_lhd v
                ON a.vcc = v.vcc
            INNER JOIN 
---
.hd_econs_scf f
                ON f.speed_bin = d.speed_bin AND b.emfac2007 = f.category
            WHERE b.light_heavy = 'light duty'
                AND a.vcc IN (23400, 23401, 23500, 23501)
            GROUP BY vcc 
---
.lhd_vmt_temp b
            ON a.vcc = b.vcc 
---

               
---

            SET a.energy_cons = b.energy_cons,
                evmt = vmt,
                vmt = 0;
            
---
ALTER TABLE 
---
 CHANGE COLUMN `vmt` `cvmt` DOUBLE NULL DEFAULT NULL
---
```

### `evaporative/permeation.pyc`

#### `<module>.generate_emission_rates(mySQL, cal_year, month, gai, veh_class_list, model_year_list, evap_diurnal_temperature_profile, preprocess)`

```sql
Calculate evaporative emission rates for permeation and add them to
    evap_ber_final table

    From USEPA. "Evaporative Emissions from On-Road Vehicles in MOVES2014," 2014.

    Table 6: Base Permeation Rates at 72F
    The emission rates can also be found in emissionratebyage table
    in MOVES DB.

    Model year group    Age group    Base permeation rate [g/hr]
    1971-1977           10-14        0.192
                        15-19        0.229
                        20+          0.311
    1978-1995           0-5          0.055
                        6-9          0.091
                        10-14        0.124
                        15-19        0.148
                        20+          0.201
    1996                0-5          0.046
                        6-9          0.075
                        10-14        0.101
                        15-19        0.120
                        20+          0.163
    1997                0-5          0.037
                        6-9          0.059
                        10-14        0.079
                        15-19        0.093
                        20+          0.125
    1998                0-5          0.015
                        6-9          0.018
                        10-14        0.022
                        15-19        0.024
                        20+          0.029
    1999-2015           All Ages     0.010
    2016-2017           All Ages     0.007
    2018-2019           All Ages     0.006
    2020-202
-- (truncated)
---
evaporative.permeation.generate_emission_rates
---
.evap_ber_permeation_annual_preprocessed
---

            INSERT INTO 
---
.evap_ber
                (cal_year, gai, model_year, veh_class_id, hour, process_id, ber_im)
            SELECT
                cal_year, gai, model_year, 
---
 AS veh_class_id, hour, process_id, ber_im
            FROM 
---
.evap_ber_permeation_annual_preprocessed
            WHERE cal_year = 
---
 AND
                gai = 
---
 AND
                model_year IN (
---
) AND
                veh_class_id = 
---

            
---
DROP TABLE IF EXISTS 
---
.evap_ber_permeation_temp
---
CREATE TABLE 
---
.evap_ber_permeation_temp LIKE 
---
.evap_ber
---
INSERT INTO 
---
.evap_ber_permeation_temp VALUES (
---

        INSERT INTO 
---
.evap_ber
        SELECT a.cal_year, a.gai, a.model_year, a.veh_class_id, a.hour,
            a.process_id, AVG(a.ber_im * EXP(0.0385 * (c.averagetanktemperature - 72))) AS ber_im
        FROM 
---
.evap_ber_permeation_temp a
        INNER JOIN 
---
.evap_averagetanktemperature c
            ON CASE
                WHEN a.model_year >= 1996 THEN 3
                ELSE 5
            END = c.tanktemperaturegroupid AND
            c.zoneid = 
---
 AND
            c.monthid < 13 AND
            c.hourdayid DIV 10 = a.hour AND
            CASE c.opmodeid
                WHEN 150 THEN a.process_id = 105
                WHEN 151 THEN a.process_id = 104
                WHEN 300 THEN a.process_id = 106
            END
        GROUP BY a.cal_year, a.gai, a.model_year, a.veh_class_id, a.hour,
            a.process_id
        
---
.evap_diurnal_temperature_profile
---

        CREATE TABLE 
---
.evap_diurnal_temperature_profile (
            `hour` TINYINT NOT NULL,
            `temperature` TINYINT NOT NULL,
            PRIMARY KEY (`hour`)
        );
        
---
.evap_diurnal_temperature_profile (hour, temperature)
        VALUES 
---

        
---
.evap_ber
        SELECT a.cal_year, a.gai, a.model_year, a.veh_class_id, a.hour,
            a.process_id, a.ber_im * EXP(0.0385 * (c.temperature - 72)) AS ber_im
        FROM 
---
.evap_diurnal_temperature_profile c USING (hour)
        
---
.evap_ber
        SELECT a.cal_year, a.gai, a.model_year, a.veh_class_id, a.hour,
            a.process_id, a.ber_im * EXP(0.0385 * (c.averagetanktemperature - 72)) AS ber_im
        FROM 
---
 AND
            c.monthid = 
---
 AND
            c.hourdayid DIV 10 = a.hour AND
            CASE c.opmodeid
                WHEN 150 THEN a.process_id = 105
                WHEN 151 THEN a.process_id = 104
                WHEN 300 THEN a.process_id = 106
            END
        
---
```

### `evaporative/tank_vapor_venting.pyc`

#### `<module>.generate_emission_rates(mySQL, cal_year, month, gai, veh_class_list, model_year_list, evap_diurnal_temperature_profile, preprocess, debug)`

```sql
Generate emission rates for tank vapor venting process using the MOVES
    method.

    This method generates template mapping for tank_vapor_venting.sql and runs
    it. The sql file was created by adapting
    MultidayTankVaporVentingCalculator.sql from MOVES2014b:
    - All the original codes are contained in the sql file, some of which are
      commented out if they are edited for EMFAC.
    - All the indices in the tables generated and used by the file were
      reviewed and revised if needed.
    - All the tables imported from MOVES2014b starts with `evap_` in the emfac
      default database.
    - Please create the same indices when updating any tables.

    - Most MOVES tables were imported without any modifications, but the
      exceptions are:
      - evap_agecategory: added "-1" age (EMFAC starts from age -1 while MOVES
        does from 0).
      - evap_coldsoakinitialhourfraction, evap_coldsoaktanktemperature,
        evap_averagetanktemperature, evap_soakactivityfraction: preprocessed
        from MOVES.
      - evap_samplevehicle*: created using CHTS data
    
---
evaporative.tank_vapor_venting.generate_emission_rates
---
AND veh_class_id IN (
---
WHERE e.veh_class_id IN (
---
.evap_ber_tvv_annual_preprocessed
---
AND model_year IN (
---

        INSERT INTO 
---
.evap_ber
            (cal_year, gai, model_year, veh_class_id, hour, process_id, ber_im)
        SELECT
            cal_year, gai, model_year, veh_class_id, hour, process_id, ber_im
        FROM 
---
.evap_ber_tvv_annual_preprocessed
        WHERE cal_year = 
---
 AND
            gai = 
---

            
---

        
---

 UNION ALL 
---
SELECT 
---
 AS modelyearid
---
) modelyearids
---
DROP TABLE IF EXISTS regclassid_sourcetypeid
---

    CREATE TABLE regclassid_sourcetypeid
    SELECT DISTINCT regclassid, sourcetypeid
    FROM 
---
.evap_veh_class_regclass_sourcetype e
    
---
regclassid_sourcetypeid
---
regclassid
---
 AS modelyearid,
                       
---
 AS modelyeargroupid,
                       
---
 AS agegroupid,
                       
---
 AS ageid
---
DROP TABLE IF EXISTS model_year_model_year_group_age_group
---
CREATE TABLE model_year_model_year_group_age_group 
---
model_year_model_year_group_age_group
---
modelyeargroupid
---
agegroupid
---
SELECT distinct tvvEquation from 
---
.evap_cumtvvcoeffs
---
CASE tvvEquation
---
 WHEN '
---
' THEN 
---
ELSE 0 END
---
SELECT distinct leakEquation from 
---
CASE leakEquation
---
.evap_ber_tvv_annual
---

        CREATE TABLE evap_ber_tvv_annual LIKE 
---
.evap_ber
        
---

        ALTER TABLE evap_ber_tvv_annual
            ADD month TINYINT,
            DROP PRIMARY KEY,
            ADD PRIMARY KEY (veh_class_id, model_year, hour, process_id, month);
        
---

            SELECT rvp FROM 
---
.rvp
            WHERE gai = 
---
 AND cyr = 
---
 - 1964 AND month = 
---
.evap_temp_rhum
---

            CREATE TABLE 
---
.evap_temp_rhum (
                `hour` TINYINT NOT NULL,
                `temperature` DOUBLE NOT NULL,
                PRIMARY KEY (`hour`)
            );
            
---

            INSERT INTO 
---
.evap_temp_rhum (hour, temperature)
            SELECT hour, temperature
            FROM 
---
.temp_rhum
            WHERE gai = 
---
 AND month = 
---
tank_vapor_venting.sql
---

            INSERT INTO evap_ber_tvv_annual
                (cal_year, gai, model_year, veh_class_id, hour, process_id,
                ber_im, month)
            SELECT
                
---
 AS cal_year,
                
---
 AS gai,
                modelYearID AS model_year,
                veh_class_id,
                hourDayID DIV 10 AS hour,
                CASE
                    WHEN opmodeid = 150 THEN 108
                    WHEN opmodeid = 151 THEN 107
                    WHEN opmodeid = 300 THEN 109
                END AS process_id,
                weightedMeanBaseRateIM AS ber_im,
                
---
 AS month
            FROM 
---
.evap_veh_class_regclass_sourcetype e
                INNER JOIN WeightedMeanBaseRate w
                    USING (regclassid)
            
---

        INSERT INTO evap_ber
            (cal_year, gai, model_year, veh_class_id, hour, process_id, ber_im)
        SELECT
            cal_year, gai, model_year, veh_class_id, hour, process_id, AVG(ber_im) AS ber_im
        FROM evap_ber_tvv_annual
        GROUP BY veh_class_id, model_year, hour, process_id, cal_year, gai
        
---

        SELECT rvp FROM 
---
.rvp
        WHERE gai = 
---

        CREATE TABLE 
---
.evap_temp_rhum (
            `hour` TINYINT NOT NULL,
            `temperature` DOUBLE NOT NULL,
            PRIMARY KEY (`hour`)
        );
        
---
.evap_temp_rhum (hour, temperature)
            VALUES 
---

        INSERT INTO evap_ber (cal_year, gai, model_year, veh_class_id, hour,
            process_id, ber_im)
        SELECT
            
---
 AS cal_year,
            
---
 AS gai,
            modelYearID AS model_year,
            Veh_Class_ID,
            hourDayID DIV 10 AS hour,
            CASE
                WHEN opmodeid = 150 THEN 108
                WHEN opmodeid = 151 THEN 107
                WHEN opmodeid = 300 THEN 109
            END AS process_id,
            weightedMeanBaseRateIM AS ber_im
        FROM 
---
.evap_veh_class_regclass_sourcetype e
            INNER JOIN WeightedMeanBaseRate w
                USING (regclassid)
        WHERE
            e.veh_class_id IN (
---
)
        
---
```

### `ghg/__init__.pyc`

#### `<module>.ghg_output_daily(mySQL, emfac_rscen, timestamp, emission_table, vmt_table)`

```sql
ghg.ghg_output_daily
---

    DELETE FROM 
---
 WHERE pol_id IN (10, 11, 14, 15)
    
---

    CREATE TABLE 
---

    SELECT * FROM 
---

    WHERE vcc IN (
---
)
    UNION ALL
    SELECT * FROM 
---
)
    
---
ALTER TABLE 
---
 CHANGE emission ghg DOUBLE
---
```

#### `<module>.fuel_to_co2(mySQL, emission_table_fuel)`

```sql

    convert co2 from fuel in emission table
    
---
fuel_to_co2
---
emission
---
pol_id
---
10 AS pol_id
---

    CREATE TABLE 
---
_co2
    SELECT 
---
,
        SUM(a.emission * 1000 * c.fuel_mix_fraction * c.fuel_co2_er *
            c.fuel_heat_content / 907185 * IF(c.fuel = "NG", 139.3, 1)) AS CO2
    FROM 
---
 a
    LEFT JOIN 
---
.def_veh_classification_code b
        ON a.vcc = b.vcc
    LEFT JOIN 
---
.fuel_mix_parameters c
        ON b.fuel_abbrev = c.fuel AND a.cal_year = c.calyr
    GROUP BY 
---
, c.fuel
    
---

    UPDATE 
---
_co2
    SET pol_id = 10
    
---
```

### `ghg/ghg_diesel_fleet.pyc`

#### `<module>.calc_diesel_ghg(mySQL, newRunScen, emission_table, vmt_table)`

```sql

    generate diesel fleet ghg output using emission and vmt output table
    
---
ghg_diesel_fleet.calc_diesel_ghg
---
.emission_aggregate_out_hour
---

        CREATE TABLE 
---

        SELECT 
---
, SUM(emission) AS emission
        FROM 
---

        WHERE pol_id IN (11, 14)
        GROUP BY 
---

        
---
.vmt_aggregate_out_hour
---
, SUM(cvmt) AS cvmt
        FROM 
---

        GROUP BY 
---
;
        
---
.emission_diesel
---

    CREATE TABLE 
---
.emission_diesel
    SELECT a.*
    FROM 
---
 a
    LEFT JOIN 
---
.def_veh_classification_code b USING (vcc)
    WHERE b.fuel_abbrev IN ("DSL", "NG") AND a.pol_id IN (11, 14);
    
---

    UPDATE 
---
.emission_diesel
    SET emission = emission * 2.28
    WHERE pol_id = 11
    AND model_year < 2018
    AND vcc IN (
        SELECT vcc FROM 
---
.def_veh_classification_code
        WHERE fuel_abbrev = 'NG'
    )
    
---
.emission_diesel_fuel
---
.emission_diesel_fuel
    SELECT a.* FROM 
---
.emission_diesel a
    WHERE a.pol_id = 14
    
---
AND f.speed_bin = g.speed_bin
---
.emission_diesel_n2o
---
.emission_diesel_n2o
    SELECT  f.*,
        0.40 * g.cvmt / 907185 AS n2o,
        g.cvmt AS cvmt
    FROM 
---
.emission_diesel_fuel f
    JOIN 
---
 g
        ON f.vcc = g.vcc AND f.model_year = g.model_year AND f.gai = g.gai AND
        f.cal_year = g.cal_year AND f.process_id = 1 
---
.emission_diesel_n2o
    SET n2o = 0.05 * cvmt / 907185
    WHERE model_year < 2011
    
---
.emission_diesel_n2o
    SET n2o =  1.60 * emission * 1000 / 907185
    WHERE process_id = 2
    
---
.emission_diesel_n2o
    SET n2o =  1.60 * emission * 1000 / 907185
    WHERE vcc IN (12100, 22100, 22200, 22300, 22400, 22401, 22500, 22501)
    
---
ALTER TABLE 
---
.emission_diesel_n2o DROP COLUMN emission
---
.emission_diesel_n2o DROP COLUMN cvmt
---
.emission_diesel_n2o a
    SET a.pol_id = 15
    
---
emission_diesel_fuel
---
.diesel_ghg_detailed
---
.diesel_ghg_detailed
    SELECT *
    FROM 
---
.emission_diesel
    UNION ALL
    SELECT *
    FROM 
---
.emission_diesel_n2o
    UNION ALL
    SELECT *
    FROM 
---
.emission_diesel_fuel_co2
    
---
.diesel_ghg_detailed_temp
---

        RENAME TABLE 
---
.diesel_ghg_detailed TO 
---
.diesel_ghg_detailed_temp
        
---
.diesel_ghg_detailed
        SELECT 
---
.diesel_ghg_detailed_temp
        GROUP BY 
---
diesel_ghg_detailed
---
```

### `ghg/ghg_gasoline_fleet.pyc`

#### `<module>.calc_gasoline_ghg(mySQL, newRunScen, emission_table, vmt_table)`

```sql

    generate gasoline fleet ghg output using emission and vmt output table
    
---
ghg_gasoline_fleet.calc_gasoline_ghg
---
.emission_aggregate_out_hour
---

        CREATE TABLE 
---

        SELECT 
---
, SUM(emission) AS emission
        FROM 
---

        WHERE pol_id IN (11, 14, 15)
        GROUP BY 
---
;
        
---
.vmt_aggregate_out_hour
---
, SUM(cvmt) AS cvmt
        FROM 
---

        GROUP BY 
---
.emission_gasoline_fuel
---

    CREATE TABLE 
---
.emission_gasoline_fuel
    SELECT a.*
    FROM 
---
 a
    LEFT JOIN 
---
.def_veh_classification_code b USING (vcc)
    WHERE b.fuel_abbrev IN ("Gas", "Phe") AND a.pol_id = 14
    
---
.emission_gasoline_n2o_ch4
---
.emission_gasoline_n2o_ch4
        SELECT a.*
        FROM 
---
 a
        LEFT JOIN 
---
.def_veh_classification_code b USING (vcc)
        WHERE b.fuel_abbrev IN ("Gas", "Phe") AND a.pol_id IN (11, 15);
        
---
emission_gasoline_fuel
---
.gasoline_ghg_detailed
---
.gasoline_ghg_detailed
    SELECT *
    FROM 
---
.emission_gasoline_fuel
    UNION ALL
    SELECT *
    FROM 
---
.emission_gasoline_n2o_ch4
    UNION ALL
    SELECT *
    FROM 
---
.emission_gasoline_fuel_co2
    
---
.gasoline_ghg_detailed_temp
---
RENAME TABLE 
---
.gasoline_ghg_detailed TO 
---
.gasoline_ghg_detailed
        SELECT 
---
.gasoline_ghg_detailed_temp
        GROUP BY 
---

        
---
gasoline_ghg_detailed
---
```

### `ghg_reg.pyc`

#### `<module>.phase_i_and_ii(mySQL, calyr, myScen)`

```sql

    account for ghg phase I and II
    
---
ghg_reg.phase_i_and_ii
---
.phase1_ldv
---
frac_elec_acf
---
reduction_acf_adj
---
frac_elec_acfpublic_act_100ze
---
reduction_act_adj
---
frac_elec_acfpublic_only
---
reduction
---
frac_elec
---
phase3_ze_frac
---
phase3_ze_frac_off
---
.firstsold_temp
---

            CREATE TABLE 
---
.firstsold_temp
                (INDEX idx(hd_firstsold_class, Fuel_ID, model_year))
            SELECT DISTINCT a.veh_class_id, b.hd_firstsold_class, a.fuel_id, a.model_year,
                (o.frac_firstsold - e.
---
 * o.frac_firstsold) /
                (o.frac_firstsold - e.
---
 * o.frac_firstsold +
                (1 - o.frac_firstsold) * (1 - f.
---
))
                    AS frac_firstsold_act_adjusted
            FROM 
---
.exh_ber_final a
            INNER JOIN 
---
.def_veh_classification_code b
                ON (a.veh_class_id = b.veh_class_id AND a.fuel_id = b.fuel_id)
            INNER JOIN 
---
.ca_cert_fractions o
                ON ((
---
 - cast(a.model_year AS signed)) = o.age)
                AND (o.hd_firstsold_class = b.hd_firstsold_class)
            INNER JOIN 
---
.elec_heavy_duty_truck_frac e
                ON (b.vcc = e.vcc_ice_reference) AND a.model_year
                BETWEEN e.my_range_start AND e.my_range_end
            INNER JOIN 
---
.hd_phase3 f
                ON (b.veh_category_id = f.veh_category_id) AND
                (a.model_year = f.model_year)
            WHERE a.veh_class_id IN (7,13,17,20)
            
---
INSERT INTO 
---
.firstsold_temp
            (veh_class_id, hd_firstsold_class, fuel_id, model_year, frac_firstsold_act_adjusted)
            SELECT DISTINCT a.veh_class_id, b.hd_firstsold_class, a.fuel_id, a.model_year,
                1 AS frac_firstsold_act_adjusted
            FROM 
---
.def_veh_classification_code b
                ON (a.veh_class_id = b.veh_class_id AND a.fuel_id = b.fuel_id)
            WHERE a.veh_class_id IN (5,6)
            
---
CREATE TABLE 
---
.phase1_ldv
                (INDEX idx (veh_class_id, fuel_id, model_year))
            SELECT f.Veh_Class_ID, f.Fuel_ID, f.Model_year,
                (f.frac_firstsold_act_adjusted * a.
---

                + (1 - f.frac_firstsold_act_adjusted) * a.reduction)
                    AS reduction_phasei_ii
            FROM 
---
 a
            INNER JOIN 
---
.firstsold_temp f
                ON (a.hd_firstsold_class = f.hd_firstsold_class AND
                    a.fuel_id = f.fuel_id AND a.model_year = f.model_year)
            WHERE a.model_year >= 2024
            
---
.phase1_ldv
            SELECT b.veh_class_id, b.fuel_id, a.model_year,
                a.reduction AS reduction_phasei_ii
            FROM 
---
.def_veh_classification_code b
                ON (a.hd_firstsold_class = b.hd_firstsold_class AND
                    a.fuel_id = b.fuel_id)
            WHERE b.light_heavy = "Light Duty" AND a.model_year < 2024
            
---
.phase1_ldv
                (INDEX idx (veh_class_id, fuel_id, model_year))
            SELECT b.veh_class_id, b.fuel_id, a.model_year,
                a.reduction AS reduction_phasei_ii
            FROM 
---
.def_veh_classification_code b
                ON (a.hd_firstsold_class = b.hd_firstsold_class AND
                    a.fuel_id = b.fuel_id)
            WHERE b.light_heavy = "Light Duty" 
---
UPDATE 
---
.exh_ber_final a
        INNER JOIN 
---
.phase1_ldv b
            USING (veh_class_id, fuel_id, model_year)
        SET a.ber_no_im = a.ber_no_im * b.reduction_phasei_ii,
            a.ber_im = a.ber_im * b.reduction_phasei_ii
        WHERE pol_id = 10;
---
```

### `h2_consumption.pyc`

#### `<module>.calculate_h2_consumption(myScen, mySQL, vmt_table)`

```sql
, hour
---
, a.hour
---
AND a.hour = b.hour
---
model_year
---
, model_year
---
, a.model_year
---
AND a.model_year = b.model_year
---

    ALTER TABLE 
---

    ADD COLUMN h2_cons DOUBLE NULL DEFAULT 0;
---

    UPDATE 
---
 a
    INNER JOIN 
---
.def_veh_classification_code b
        ON a.vcc = b.vcc AND
            fuel_id = 6 AND
            emfac_current IN ('LDA', 'LDT1', 'LDT2', 'MDV')
    SET a.h2_cons = a.evmt * 1 / 65.33;
    
---

        UPDATE 
---
 a
        INNER JOIN 
---
.def_veh_classification_code b
            ON a.vcc = b.vcc AND fuel_id = 6 AND
                emfac_current NOT IN ('LDA', 'LDT1', 'LDT2', 'MDV')
        INNER JOIN 
---
.h2_conversion_factor_hd c USING (speed_bin)
        INNER JOIN 
---
.hd_econs d ON b.emfac2007 = d.category
        SET a.h2_cons = a.evmt * d.econs_per_mile/2.071518768 * c.kg_h2_per_mile;
        
---

                CREATE TABLE 
---
.hd_vmt_temp_h2
                    (INDEX idx (vcc 
---
))
                SELECT a.vcc 
---
,
                    SUM(a.evmt * e.econs_per_mile / 2.071518768
                    * f.kg_h2_per_mile * d.area_speed_fraction / 100
                    * IF(v.vmt_run_freq = 0,
                         
---
,
                         v.vmt_run_freq) / 100) AS h2_cons
                FROM 
---
 a
                INNER JOIN 
---
.vmt_hour_distribution v
                    ON a.vcc = v.vcc + 3000
                INNER JOIN 
---
.def_veh_classification_code b
                    ON a.vcc = b.vcc AND b.fuel_id = 6
                INNER JOIN 
---
.def_veh_class_hd c
                    ON c.veh_category_id = b.veh_category_id
                INNER JOIN 
---
.computed_area_speed_frac_hd d
                    ON d.veh_category_id = c.veh_category_id AND
                        d.hour = v.hour
                INNER JOIN 
---
.hd_econs e
                    ON b.emfac2007 = e.category
                INNER JOIN 
---
.h2_conversion_factor_hd f
                    USING (speed_bin)
                WHERE b.light_heavy = 'heavy duty'
                GROUP BY vcc 
---
;
                
---

                INSERT INTO 
---
.hd_vmt_temp_h2
                    (vcc 
---
, h2_cons)
                SELECT a.vcc 
---
,
                    SUM(a.evmt * e.econs_per_mile / 2.071518768 *
                    f.kg_h2_per_mile
                    * IF(v.vmt_run_freq = 0,
                         
---
.h2_conversion_factor_hd f
                    ON f.speed_bin = 20
                WHERE b.emfac_current = 'PTO'
                GROUP BY vcc 
---

                
---

                UPDATE 
---
.hd_vmt_temp_h2 b
                ON a.vcc = b.vcc 
---

                    
---

                SET a.h2_cons = b.h2_cons;
                
---
.hd_vmt_temp_h2
                   (INDEX idx (vcc 
---
,
                    SUM(a.evmt * e.econs_per_mile / 2.071518768 *
                    f.kg_h2_per_mile * d.area_speed_fraction / 100
                    * IF(v.vmt_run_freq = 0,
                         
---
.hd_area_speed_frac d
                    ON d.veh_vocation=c.veh_vocation AND d.hour = v.hour
                INNER JOIN 
---
.hd_vmt_temp_h2 b
                    ON (a.vcc = b.vcc 
---
)
                SET a.h2_cons = b.h2_cons;
                
---

            CREATE TABLE 
---
.ld_vmt_temp_h2
                (INDEX idx (vcc 
---
))
            SELECT a.vcc 
---
,
            SUM(a.evmt * e.econs_per_mile / 2.071518768 * f.kg_h2_per_mile *
                d.area_speed_fraction / 100
                * IF(v.vmt_run_freq = 0,
                     
---
,
                     v.vmt_run_freq) / 100) AS h2_cons
            FROM 
---
 a
            INNER JOIN 
---
.vmt_hour_distribution v
                ON (a.vcc = v.vcc + 3000)
            INNER JOIN 
---
.def_veh_classification_code b
                ON (a.vcc = b.vcc AND b.fuel_id =6)
            INNER JOIN 
---
.computed_area_speed_frac_ld d
                ON (b.veh_class_id = d.veh_class_id and v.hour = d.hour)
            INNER JOIN 
---
.hd_econs e
                ON b.emfac2007 = e.category
            INNER JOIN 
---
.h2_conversion_factor_hd f
                USING (speed_bin)
            WHERE b.light_heavy = 'light duty' AND
                a.vcc IN (26600, 26700, 36025, 36028)
            GROUP BY vcc 
---

            
---

            UPDATE 
---
.ld_vmt_temp_h2 b
            ON (a.vcc = b.vcc 
---
)
            SET a.h2_cons = b.h2_cons;
            
---
.lhd_vmt_temp_h2
                (INDEX idx (vcc 
---
,
                SUM(a.evmt * e.econs_per_mile / 2.071518768 * f.kg_h2_per_mile *
                d.area_speed_fraction / 100 * v.vmt_run_freq/100) AS h2_cons
            FROM 
---
.vmt_hour_electric_lhd v
                ON (a.vcc = v.vcc + 3000)
            INNER JOIN 
---
.h2_conversion_factor_hd f
                USING (speed_bin)
            WHERE b.light_heavy = 'light duty' AND
                a.vcc IN (26400, 26401, 26500, 26501)
            GROUP BY vcc 
---
.lhd_vmt_temp_h2 b
            ON (a.vcc = b.vcc 
---
```

### `hd_activity_post_processing.pyc`

#### `<module>.hd_activity_hr_spd(mySQL, myScen, cyr, gai)`

```sql
hd_activity_post_processing.hd_activity_hr_spd
---
.hd_activity_hr_temp
---

    CREATE TABLE 
---
.hd_activity_hr_temp
    SELECT a.veh_category_id, a.model_year, a.vcc, a.age, v.hour,
        a.pop * IF(v.vmt_run_freq = 0,
                   
---
,
                   v.vmt_run_freq) / 100 AS pop,
        a.vmt * IF(v.vmt_run_freq = 0,
                   
---
,
                   v.vmt_run_freq) / 100 AS vmt,
        a.pm_control
    FROM 
---
.vmt_hour_distribution v
    INNER JOIN 
---
.hd_activity_selected a
        USING (vcc)
    
---
.hd_activity_hr_spd_temp
---
veh_category_id
---

                    CREATE TABLE 
---
.hd_activity_hr_spd_temp
                    SELECT a.veh_category_id, a.model_year, a.vcc, a.age,
                        a.hour, b.speed_bin,
                        a.pop * b.area_speed_fraction / 100 AS pop,
                        a.vmt * b.area_speed_fraction / 100 AS vmt,
                        a.pm_control
                    FROM  
---
.hd_activity_hr_temp a
                    INNER JOIN 
---
.computed_area_speed_frac_hd b
                        USING (veh_category_id, hour)
                    
---

                CREATE TABLE 
---
.hd_activity_hr_spd_temp
                    (INDEX idx(veh_category_id, model_year, vcc))
                SELECT a.veh_category_id, a.model_year, a.vcc, a.age, a.hour,
                    b.speed_bin,
                    a.pop * b.area_speed_fraction / 100 AS pop,
                    a.vmt * b.area_speed_fraction / 100 AS vmt,
                    a.pm_control
                FROM 
---
.hd_activity_hr_temp a
                INNER JOIN 
---
.def_veh_class_hd d
                    USING (veh_category_id)
                INNER JOIN 
---
.hd_area_speed_frac b
                    ON d.veh_vocation = b.veh_vocation AND
                        a.hour = b.hour
                
---
.hd_activity_hr_spd_temp
                    (INDEX idx(veh_category_id, model_year, vcc))
                SELECT veh_category_id, model_year, vcc, age, hour, 20 AS
                    speed_bin, pop, vmt, pm_control
                FROM 
---
.hd_activity_hr_temp
                WHERE veh_category_id = 36
                
---

                INSERT INTO 
---
.hd_activity_hr_spd_temp
                SELECT veh_category_id, model_year, vcc, age, hour, 20 AS
                    speed_bin, pop, vmt, pm_control
                FROM 
---
.ng_activity_hr_temp
---

            CREATE TABLE 
---
.ng_activity_hr_temp
            SELECT a.veh_category_id, a.model_year, a.vcc, a.age, v.hour,
                a.pop * IF(v.vmt_run_freq = 0,
                           
---
,
                           v.vmt_run_freq) / 100 AS pop,
                a.vmt * IF(v.vmt_run_freq = 0,
                           
---
,
                           v.vmt_run_freq) / 100 AS vmt,
                NULL AS pm_control
            FROM 
---
.ng_activity_selected a
            INNER JOIN 
---
.vmt_hour_distribution v
                ON a.vcc_dsl_reference = v.vcc
            WHERE a.veh_category_id NOT IN ("36", "48")
            
---
.ng_activity_hr_spd_temp
---
.ng_activity_hr_spd_temp
                    SELECT a.veh_category_id, a.model_year, a.vcc, a.age,
                        a.hour, b.speed_bin,
                        a.pop * b.area_speed_fraction/100 AS pop,
                        a.vmt * b.area_speed_fraction/100 AS vmt,
                        NULL AS pm_control
                    FROM 
---
.ng_activity_hr_temp a
                    INNER JOIN 
---
.ng_activity_hr_spd_temp
                    SELECT a.veh_category_id, a.model_year, a.vcc, a.age,
                        a.hour, b.speed_bin,
                        a.pop * b.area_speed_fraction / 100 AS pop,
                        a.vmt * b.area_speed_fraction / 100 AS vmt,
                        NULL AS pm_control
                    FROM 
---
.def_veh_class_hd d
                        USING (veh_category_id)
                    INNER JOIN 
---
.hd_area_speed_frac b
                        ON d.veh_vocation = b.veh_vocation AND
                            a.hour = b.hour
                    
---
.ng_swcv_activity_hr_temp
---
.ng_swcv_activity_hr_temp
            SELECT a.veh_category_id, a.model_year, a.vcc, a.age, v.hour,
                a.pop * IF(v.vmt_run_freq = 0,
                           
---
.ng_swcv_activity_selected a,
                
---
.vmt_hour_distribution v
            WHERE v.vcc = 22714
            
---
model_year
---
.ng_swcv_activity_hr_spd_temp
---
.ng_swcv_activity_hr_spd_temp
                    SELECT a.veh_category_id, a.model_year, a.vcc, a.age,
                        a.hour, b.speed_bin,
                        a.pop * b.area_speed_fraction / 100 AS pop,
                        a.vmt * b.area_speed_fraction / 100 AS vmt,
                        NULL AS pm_control
                    FROM 
---
.ng_swcv_activity_hr_temp a
                    INNER JOIN 
---
.computed_area_speed_frac_hd b
                        USING (hour)
                    WHERE b.veh_category_id = 48
                    
---
.hd_area_speed_frac b
                        ON d.veh_vocation = b.veh_vocation AND
                            a.hour = b.hour
                    WHERE d.veh_category_id = 48
                    
---
```

#### `<module>.hd_activity_selected_tables_creation(mySQL, myScen, cyr, gai)`

```sql
hd_activity_post_processing.hd_activity_selected_tables_creation
---
 AND my IN (
---
.hd_activity_selected
---

    CREATE TABLE 
---
.hd_activity_selected
    SELECT a.cy AS cyr, a.gai, b.veh_category_id, a.emfac_fuel AS fuel_id,
        my AS model_year, b.vcc, age, pop, vmt * d.hd_fuel_matching_scalar AS vmt,
        pm_control
    FROM 
---
 a
    INNER JOIN 
---
.def_veh_classification_code b
        ON a.fleet = b.emfac_current AND
             a.emfac_fuel = b.fuel_id
    INNER JOIN 
---
.fuel_use d
        ON a.cy = d.cal_year
    WHERE cy = 
---
 AND
        gai = 
---
 AND
        b.veh_category_id IN (
---

    UPDATE 
---
.hd_activity_selected a
    INNER JOIN 
---
.hd_time_in_ca b
        USING (veh_category_id)
    SET a.pop = a.pop * b.fraction_in_ca
    
---
veh_category_id
---
.def_veh_classification_code o
    ON a.veh_category_id = o.veh_category_id
    SET a.vmt = a.vmt / o.operation_days
    
---
.ng_activity_selected
---

            CREATE TABLE 
---
.ng_activity_selected
            SELECT cyr, gai, vcc, veh_category_id,
                vcc - 2000 AS vcc_dsl_reference,
                model_year, age, pop, vmt
            FROM 
---
.hd_activity_selected
            WHERE model_year >= 2008 AND
                fuel_id = 4 AND
                veh_category_id NOT IN ("36", "48")
            
---
.ng_swcv_activity_selected
---
.ng_swcv_activity_selected
                (INDEX idx(veh_category_id, model_year, vcc))
            SELECT cyr, gai, veh_category_id, model_year,
                (CAST(cyr AS SIGNED) - CAST(model_year AS SIGNED)) AS age,
                24714 AS vcc, pop, vmt
            FROM 
---
.hd_activity_selected
            WHERE veh_category_id = 48 AND fuel_id = 4
            
---

        DELETE FROM 
---
.hd_activity_selected
        WHERE fuel_id = 4
        
---
```

#### `<module>.hd_activity_post_process(mySQL, myScen, gai, cyr)`

```sql
hd_activity_post_processing.hd_activity_post_process
---
.hd_activity_hr
---

        CREATE TABLE 
---
 (
            cyr year(4) unsigned DEFAULT NULL,
            gai tinyint(3) unsigned DEFAULT NULL,
            veh_category_id int(3) unsigned DEFAULT NULL,
            model_year int(5) unsigned DEFAULT NULL,
            vcc int(11) unsigned DEFAULT NULL,
            age tinyint(4) DEFAULT NULL,
            hour tinyint(4) DEFAULT NULL,
            
---
speed_bin tinyint(3) DEFAULT NULL,
---

            pop double DEFAULT NULL,
            vmt double DEFAULT NULL,
            pm_control decimal(4, 3) DEFAULT NULL
        )
        
---
.ng_activity_hr
---
.ng_swcv_activity_hr
---

        INSERT INTO 
---

        SELECT 
---
 AS cyr, 
---
 AS gai, a.*
        FROM 
---
_temp a
        
---

                INSERT INTO 
---

                SELECT 
---
 AS gai, a.*
                FROM 
---
_temp a
                
---
```

### `hd_regs.pyc`

#### `<module>.lownox_gasoline(mySQL, cyr, myScen)`

```sql

    This function accounts T6TS and T7IS, i.e. heavy-duty gasoline
    Low NOx reductions.

    Note that although Low NOx applies to all GVWR > 10,000 lbs
    LHD2 vehicles are not includes because the vast majority (>97%)
    are chassis certified and therefore subject to LEV III standards
    
---
hd_regs.lownox_gasoline
---
frac_elec_acf
---
frac_elec_acfpublic_act_100ze
---
frac_elec_acfpublic_only
---
frac_elec
---
phase3_ze_frac
---
phase3_ze_frac_off
---
.firstsold_temp
---
CREATE TABLE 
---
.firstsold_temp
            (INDEX idx(Veh_Class_ID, Fuel_ID, model_year))
            SELECT DISTINCT a.Veh_Class_ID, a.Fuel_ID, a.model_year,
                (o.Frac_FirstSold - e.
---
*o.Frac_FirstSold)/
                (o.Frac_FirstSold - e.
---
*o.Frac_FirstSold +
                (1-o.Frac_FirstSold)*(1-f.
---
)) AS frac_firstsold_ACT_adjusted
            FROM 
---
.exh_ber_final a
            INNER JOIN 
---
.def_veh_classification_code b
                ON (a.veh_class_id = b.veh_class_id AND a.fuel_id = b.fuel_id)
            INNER JOIN 
---
.ca_cert_fractions o
                ON ((
---
 - cast(a.model_year AS signed)) = o.Age)
                AND (o.hd_firstsold_class = b.hd_firstsold_class)
            INNER JOIN 
---
.elec_heavy_duty_truck_frac e
                ON (b.vcc = e.vcc_ice_reference) AND a.model_year
                BETWEEN e.MY_Range_Start AND e.MY_Range_End
            INNER JOIN 
---
.hd_phase3 f
                ON (b.veh_category_id = f.veh_category_id) AND
                (a.model_year = f.model_year)
            WHERE a.fuel_id = 1 AND a.veh_class_id IN (7, 13, 17, 20)
                AND a.model_year > 2024
            
---
UPDATE 
---
.exh_ber_final a
        INNER JOIN 
---
.firstsold_temp b
            USING (veh_class_id, fuel_id, model_year)
        INNER JOIN 
---
.lownox_zmr_dr_sf l
            ON (a.model_year BETWEEN l.MY_begin AND l.MY_end)
        SET a.BER_IM = b.frac_firstsold_ACT_adjusted
            * a.BER_IM * l.zmr_scaling
            + (1-b.frac_firstsold_ACT_adjusted) * a.BER_IM,
            a.BER_NO_IM = b.frac_firstsold_ACT_adjusted
            * a.BER_NO_IM * l.zmr_scaling
            + (1-b.frac_firstsold_ACT_adjusted) * a.BER_NO_IM
        WHERE a.fuel_id = 1
        AND a.pol_id = 3
        AND a.mode_id <> 7
        AND a.veh_class_id IN (7, 13, 17, 20)
        AND a.model_year > 2024 AND model_year < 2028
        
---
.lownox_zmr_dr_sf l
            ON (a.model_year BETWEEN l.MY_begin AND l.MY_end)
        SET a.BER_IM = b.frac_firstsold_ACT_adjusted
            * a.BER_IM * l.zmr_scaling
            + (1-b.frac_firstsold_ACT_adjusted) * a.BER_IM * l.zmr_scaling_fed,
            a.BER_NO_IM = b.frac_firstsold_ACT_adjusted
            * a.BER_NO_IM * l.zmr_scaling
            + (1-b.frac_firstsold_ACT_adjusted) * a.BER_NO_IM * l.zmr_scaling_fed
        WHERE a.fuel_id = 1 AND a.pol_id = 3 AND mode_id <> 7
        AND a.veh_class_id IN (7, 13, 17, 20)
        AND a.model_year >= 2028
        
---
.firstsold_temp b
                USING (veh_class_id, fuel_id, model_year)
            SET a.BER_IM = a.BER_IM * if(a.model_year > 2027, 12.14/30.0, 1.0),
                a.BER_NO_IM = a.BER_NO_IM * if(a.model_year > 2027, 12.14/30.0, 1.0)
            WHERE a.fuel_id = 1 AND a.pol_id = 3 AND a.mode_id = 7
            AND a.veh_class_id IN (7,13,17,20)
            AND a.model_year > 2024
            
---
.lownox_zmr_dr_sf l
            ON (a.model_year BETWEEN l.MY_begin AND l.MY_end)
        SET a.BER_IM = b.frac_firstsold_ACT_adjusted
            * a.BER_IM * l.zmr_scaling
            + (1-b.frac_firstsold_ACT_adjusted) * a.BER_IM,
            a.BER_NO_IM = b.frac_firstsold_ACT_adjusted
            * a.BER_NO_IM * l.zmr_scaling
            + (1-b.frac_firstsold_ACT_adjusted) * a.BER_NO_IM
        WHERE a.fuel_id = 1 AND a.pol_id = 3 AND a.mode_id <> 7
        AND a.veh_class_id IN (7,13,17,20)
        AND a.model_year >= 2028
        
---
.firstsold_temp b
                USING (veh_class_id, fuel_id, model_year)
            SET a.BER_IM = b.frac_firstsold_ACT_adjusted
                * a.BER_IM * if(a.model_year > 2027, 5.0/30.0, 10.0/30.0)
                + (1-b.frac_firstsold_ACT_adjusted) * a.BER_IM,
                a.BER_NO_IM = b.frac_firstsold_ACT_adjusted
                * a.BER_NO_IM * if(a.model_year > 2027, 5.0/30.0, 10.0/30.0)
                + (1-b.frac_firstsold_ACT_adjusted) * a.BER_NO_IM
            WHERE a.fuel_id = 1 AND a.pol_id = 3 AND a.mode_id = 7
            AND a.veh_class_id IN (7,13,17,20)
            AND a.model_year > 2024
            
---
```

#### `<module>.lownox_start(mySQL, calyr, myScen)`

```sql

    This function adjusts the start emissions by the Low NOx reductions
    for CA first sold
    
---
frac_elec_acf
---
frac_elec_acfpublic_act_100ze
---
frac_elec_acfpublic_only
---
frac_elec
---
phase3_ze_frac
---
phase3_ze_frac_off
---
.firstsold_temp
---

    CREATE TABLE 
---
.firstsold_temp
    (INDEX idx(Veh_Category_ID, Model_Year))
    SELECT DISTINCT a.Veh_Category_ID, a.Model_Year,
        (o.Frac_FirstSold - b.
---
*o.Frac_FirstSold)/
        (o.Frac_FirstSold - b.
---
*o.Frac_FirstSold +
        (1-o.Frac_FirstSold)*(1-f.
---
)) AS frac_firstsold_ACT_adjusted
    FROM 
---
.hd_start_er a
    INNER JOIN 
---
.def_veh_class_hd as d
        USING (Veh_Category_ID)
    INNER JOIN 
---
.elec_heavy_duty_truck_frac b
        ON (d.vcc = b.vcc_ice_reference) AND a.model_year
        BETWEEN b.MY_Range_Start AND b.MY_Range_End
    INNER JOIN 
---
.ca_cert_fractions o
        ON ((
---
 - cast(a.model_year AS signed)) = o.Age)
        AND (o.hd_firstsold_class = d.hd_firstsold_class)
    INNER JOIN 
---
.hd_phase3 f
        ON (a.veh_category_id = f.veh_category_id) AND
        (a.model_year = f.model_year)
    WHERE a.Veh_Category_ID NOT IN (30,31,32,33,39,40)
    
---

    INSERT INTO 
---
.firstsold_temp
    SELECT DISTINCT a.Veh_Category_ID, a.Model_Year,
        o.Frac_FirstSold AS frac_firstsold_ACT_adjusted
    FROM 
---
 - cast(a.model_year AS signed)) = o.Age)
        AND (o.hd_firstsold_class = d.hd_firstsold_class)
    WHERE Veh_Category_ID IN (30,31,32,33,39,40)
    
---

        UPDATE 
---
.hd_start_er a
        INNER JOIN 
---
.lownox_zmr_dr_sf l
            ON (a.model_year BETWEEN l.MY_begin AND l.MY_end)
        INNER JOIN 
---
.def_veh_class_hd as d
            USING (Veh_Category_ID)
        INNER JOIN 
---
.firstsold_temp b
                USING(Veh_Category_ID, Model_Year)
        SET NOx_start = frac_firstsold_ACT_adjusted*NOx_start*l.zmr_scaling
            + (1-frac_firstsold_ACT_adjusted)*NOx_start
        WHERE a.model_year >= 2025 AND a.model_year < 2028
        
---
.firstsold_temp b
                USING(Veh_Category_ID, Model_Year)
        SET NOx_start = frac_firstsold_ACT_adjusted*NOx_start*l.zmr_scaling
            + (1-frac_firstsold_ACT_adjusted)*NOx_start*l.zmr_scaling_fed
        WHERE a.model_year >= 2028
        
---
.firstsold_temp b
                USING(Veh_Category_ID, Model_Year)
        SET NOx_start = frac_firstsold_ACT_adjusted*NOx_start*l.zmr_scaling
            + (1-frac_firstsold_ACT_adjusted)*NOx_start
        WHERE a.model_year >= 2028
        
---
```

#### `<module>.lownox_idle(mySQL, cyr, myScen)`

```sql

    This function adjusts the start emissions by the Low NOx reductions
    for CA first sold
    
---
frac_elec_acf
---
frac_elec_acfpublic_act_100ze
---
frac_elec_acfpublic_only
---
frac_elec
---
phase3_ze_frac
---
phase3_ze_frac_off
---
.firstsold_temp
---

    CREATE TABLE 
---
.firstsold_temp
    (INDEX idx(Veh_Category_ID, Model_Year))
    SELECT DISTINCT a.Veh_Category_ID, a.Model_Year,
        (o.Frac_FirstSold - b.
---
*o.Frac_FirstSold)/
        (o.Frac_FirstSold - b.
---
*o.Frac_FirstSold +
        (1-o.Frac_FirstSold)*(1-f.
---
)) AS frac_firstsold_ACT_adjusted
    FROM 
---
.hd_idlex_ei_temp2 a
    INNER JOIN 
---
.def_veh_class_hd as d
        USING (Veh_Category_ID)
    INNER JOIN 
---
.elec_heavy_duty_truck_frac b
        ON (d.vcc = b.vcc_ice_reference) AND a.model_year
        BETWEEN b.MY_Range_Start AND b.MY_Range_End
    INNER JOIN 
---
.ca_cert_fractions o
        ON ((
---
 - cast(a.model_year AS signed)) = o.Age)
        AND (o.hd_firstsold_class = d.hd_firstsold_class)
    INNER JOIN 
---
.hd_phase3 f
        ON (a.veh_category_id = f.veh_category_id) AND
        (a.model_year = f.model_year)
    WHERE a.Veh_Category_ID NOT IN (30,31,32,33,39,40)
    
---

    INSERT INTO 
---
.firstsold_temp
    SELECT DISTINCT a.Veh_Category_ID, a.Model_Year,
        o.Frac_FirstSold AS frac_firstsold_ACT_adjusted
    FROM 
---
 - cast(a.model_year AS signed)) = o.Age)
        AND (o.hd_firstsold_class = d.hd_firstsold_class)
    WHERE Veh_Category_ID IN (30,31,32,33,39,40)
    
---

        UPDATE 
---
.hd_idlex_ei_temp2 a
        INNER JOIN 
---
.def_veh_class_hd d USING (Veh_Category_ID)
        INNER JOIN 
---
.firstsold_temp b
            USING (Veh_Category_ID, Model_Year)
        SET NOx = NOx * (12.14/30.0)
        WHERE a.model_year >=2028
        
---
.firstsold_temp b
            USING (Veh_Category_ID, Model_Year)
        SET NOx = frac_firstsold_ACT_adjusted*NOx
        *5.0/30.0
        + (1-frac_firstsold_ACT_adjusted)*NOx
        WHERE a.model_year >= 2028
        
---
```

### `insert_results.pyc`

#### `<module>.insert_results(mySQL, calyr, month, gai, myScen)`

```sql
insert_results.insert_results
---
.tg_frac_ex
---
.tg_frac_ev
---

    CREATE TABLE 
---
.tg_frac_ex
        (PRIMARY KEY (veh_class_id, model_year, tech_group_id, fuel_id))
    SELECT veh_class_id, model_year, fuel_id, vcc, tech_group_id, frac
    FROM 
---
.tg_frac_ev
        (PRIMARY KEY (veh_class_id, model_year, tech_group_id, fuel_id))
    SELECT veh_class_id, model_year, fuel_id, vcc, tech_group_id, frac
    FROM 
---
.emission_rate_temp
---
`speed_bin` tinyint(3) DEFAULT NULL,
---
, speed_bin 
---

        CREATE TABLE 
---
.emission_rate_temp (
            `cal_year` YEAR(4) NOT NULL,
            `month` TINYINT(3) UNSIGNED NOT NULL,
            `gai` TINYINT(3) UNSIGNED NOT NULL,
            `veh_class_id` TINYINT(3) UNSIGNED NOT NULL,
            `fuel_id` TINYINT(3) UNSIGNED NOT NULL,
            `vcc` INT(11) UNSIGNED NOT NULL,
            `model_year` YEAR(4) NOT NULL,
            `hour` TINYINT(3) UNSIGNED NOT NULL,
            
---

            `process_id` TINYINT(3) UNSIGNED NOT NULL,
            `pol_id` TINYINT(3) UNSIGNED NOT NULL,
            `er` DOUBLE NOT NULL
        )
---
.tg_frac_ex_temp
---

            CREATE TABLE 
---
.tg_frac_ex_temp
                (INDEX idx(veh_class_id, model_year, tech_group_id))
            SELECT veh_class_id, model_year, fuel_id, vcc, tech_group_id, frac
            FROM 
---
.tg_frac_ex
            WHERE model_year BETWEEN 
---
 AND
            
---

        INSERT INTO 
---
.emission_rate_temp
        SELECT 
---
 AS cal_year, 
---
 AS month, 
---
 AS gai,
            a.veh_class_id, a.fuel_id, b.vcc, a.model_year, a.hour,
            a.speed_bin, a.process_id, a.pol_id, SUM(a.ber*b.frac) AS er
        FROM 
---
.tg_frac_ex_temp AS b
        INNER JOIN 
---
.emission_rate_exh AS a
            USING (veh_class_id, model_year, tech_group_id)
        WHERE (b.vcc NOT IN (21600,21700,31026,31025,31028,51000,52000) OR a.process_id NOT IN (14))
        GROUP BY a.veh_class_id, a.fuel_id, b.vcc, a.model_year, a.hour,
            a.speed_bin, a.process_id, a.pol_id;
        
---
.emission_rate_temp
        SELECT DISTINCT 
---
 AS gai,
            b.veh_class_id, IF(b.vcc = 52000, 2, 1) AS fuel_id, b.vcc, d.model_year, a.hour,
            f.speed_bin, 14 AS process_id, 6 AS pol_id,
            e.pm_zm*f.pm_scf AS er
        FROM 
---
.def_hours AS a
        INNER JOIN 
---
.def_veh_classification_code AS b
            ON (b.vcc IN (21600,21700,31025,31026,31028,51000,52000))
        INNER JOIN 
---
.def_veh_class_ldv AS c
            ON (b.veh_class_id = c.veh_class_id)
        INNER JOIN 
---
.def_model_year AS d
        INNER JOIN 
---
.hd_bw_zmr AS e
            ON (c.veh_class_brakewear = e.Veh_Class_Brakewear
            AND d.my_range_hd_bw = e.my_range_hd_bw)
        INNER JOIN 
---
.hd_bw_scf AS f
            ON (c.veh_class_brakewear = f.Veh_Class_Brakewear
            AND e.my_range_hd_bw = f.my_range_hd_bw)
        WHERE b.vcc IN (
---
) and
            d.model_year >= 
---
 AND d.model_year <= 
---
;
        
---
 AS gai,
            b.veh_class_id, 3 AS fuel_id, b.vcc, d.model_year, a.hour,
            f.speed_bin, 14 AS process_id, 6 AS pol_id,
            e.pm_zm*f.pm_scf*0.5 AS er
        FROM 
---
.def_veh_classification_code AS b
            ON (b.vcc IN (23600, 23700, 33026, 33028))
        INNER JOIN 
---
.hd_bw_scf AS f
            ON (c.veh_class_brakewear = f.Veh_Class_Brakewear
            AND e.my_range_hd_bw = f.my_range_hd_bw)
        WHERE d.model_year >= 
---
INSERT INTO 
---
.emission_rate_temp
                 SELECT 
---
 as Cal_year,
---
 as month, 
---
 as gai,
                 a.Veh_Class_ID, a.Fuel_ID, b.VCC, a.Model_Year, a.Hour,
                 a.process_id,a.Pol_ID, sum(a.BER*b.Frac) AS ER
                 FROM  
---
.tg_frac_ex as b INNER JOIN 
---
.emission_rate_exh as a
                 USING (Veh_Class_ID,Model_Year,Tech_Group_ID)
                 WHERE (b.vcc NOT IN (21600,21700,31026,31025,31028,51000,52000) OR a.process_id NOT IN (14))
                 GROUP BY a.Veh_Class_ID,a.Fuel_ID,b.VCC,a.Model_Year,a.Hour,a.process_id,a.Pol_ID;
                 
---
.bw_scf_hour
        AS SELECT a.hour, a.veh_class_id, b.vcc, d.model_year,
            SUM(e.PM_SCF * a.Area_Speed_Fraction)/100 AS PM_SCF
        FROM 
---
.computed_area_speed_frac_ld a
        INNER JOIN 
---
.def_veh_classification_code AS b
            ON (a.veh_class_id = b.veh_class_id AND
            b.vcc IN (21600,21700,31025,31026,31028,51000,52000))
        INNER JOIN 
---
.def_veh_class_ldv AS c
            ON (a.veh_class_id = c.veh_class_id)
        INNER JOIN 
---
.def_model_year d
        INNER JOIN 
---
.hd_bw_scf e
            ON (c.veh_class_brakewear = e.veh_class_brakewear
            AND a.speed_bin = e.speed_bin
            AND d.my_range_hd_bw = e.my_range_hd_bw)
        WHERE d.model_year >= 
---

        GROUP BY hour, veh_class_id, model_year, vcc;
        
---
 AS gai,
            a.veh_class_id, IF (a.vcc = 52000,2,1) AS fuel_id, a.vcc, a.model_year, a.hour,
            14 AS process_id, 6 AS pol_id,
            d.pm_zm*a.pm_scf AS er
        FROM 
---
.bw_scf_hour AS a
        INNER JOIN 
---
.def_model_year AS b
            ON (a.model_year = b.model_year)
        INNER JOIN 
---
.def_veh_class_ldv AS c
            ON(a.veh_class_id = c.veh_class_id)
        INNER JOIN 
---
.hd_bw_zmr AS d
            ON (b.my_range_hd_bw = d.my_range_hd_bw
            and c.veh_class_brakewear = d.veh_class_brakewear);
        
---
 AS gai,
            a.veh_class_id, 3 AS fuel_id, a.vcc + 2000, a.model_year, a.hour,
            14 AS process_id, 6 AS pol_id,
            d.pm_zm*a.pm_scf*0.5 AS er
        FROM 
---
.hd_bw_zmr AS d
            ON (b.my_range_hd_bw = d.my_range_hd_bw
            and c.veh_class_brakewear = d.veh_class_brakewear)
        WHERE a.vcc IN (21600,21700,31026,31028);
        
---
.emission_rate_exh
---
.lhdt_er_temp
---
CREATE TABLE 
---
.lhdt_er_temp
        SELECT cal_year, month, gai, veh_class_id, fuel_id, vcc + 1 AS vcc,
            model_year, hour 
---
, process_id, pol_id, er
        FROM 
---
.emission_rate_temp
        WHERE veh_class_id IN (5, 6);
---
.emission_rate_temp
            (cal_year, month, gai, veh_class_id, fuel_id, vcc, model_year, hour
            
---
, process_id, pol_id, er)
        SELECT cal_year, month, gai, veh_class_id, fuel_id, vcc, model_year,
            hour 
---
.lhdt_er_temp;
        
---
 -1 AS speed_bin,
---
model_year
---
```

#### `<module>.emrate_insert_results(mySQL, myScen, calyr, month, gai)`

```sql
insert_results.emrate_insert_results
---
.tg_frac_ex
---
.tg_frac_ev
---

    CREATE TABLE 
---
.tg_frac_ex
        (PRIMARY KEY (veh_class_id, model_year, tech_group_id, fuel_id))
    SELECT veh_class_id, model_year, fuel_id, vcc, tech_group_id, frac
    FROM 
---
;
    
---
.emission_rate_temp
---

        CREATE TABLE 
---
.emission_rate_temp (
            `cal_year` YEAR(4) NOT NULL,
            `month` TINYINT(3) UNSIGNED NOT NULL,
            `gai` TINYINT(3) UNSIGNED NOT NULL,
            `veh_class_id` TINYINT(3) UNSIGNED NOT NULL,
            `fuel_id` TINYINT(3) UNSIGNED NOT NULL,
            `vcc` INT(11) UNSIGNED NOT NULL,
            `model_year` YEAR(4) NOT NULL,
            `pid` SMALLINT(3) NOT NULL,
            `speed_time` SMALLINT(6) DEFAULT NULL,
            `process_id` TINYINT(3) UNSIGNED NOT NULL,
            `pol_id` TINYINT(3) UNSIGNED NOT NULL,
            `er` DOUBLE NOT NULL
        )
---
.tg_frac_ex_temp
---
.tg_frac_ex_temp
        (INDEX idx (veh_class_id, model_year, tech_group_id))
    SELECT veh_class_id, model_year, fuel_id, vcc, tech_group_id, frac
    FROM 
---
.tg_frac_ex
    WHERE model_year BETWEEN 
---

    INSERT INTO 
---
.emission_rate_temp
    SELECT 
---
 AS cal_year, 
---
 AS month, 
---
 AS gai, a.veh_class_id,
        a.fuel_id, b.vcc, a.model_year, a.pid, a.speed_time, a.process_id,
        a.pol_id, SUM(a.ber*b.frac) AS er
    FROM 
---
.tg_frac_ex_temp AS b
    INNER JOIN 
---
.emission_rate_exh AS a
        USING (veh_class_id, model_year, tech_group_id)
    WHERE (a.process_id <> 14 OR b.vcc NOT IN (21600,21700,31026,31025,31028,51000,52000))
    GROUP BY a.veh_class_id, a.model_year, a.fuel_id, b.vcc, a.pol_id, a.pid,
        a.process_id, a.speed_time;
    
---
.emission_rate_temp (cal_year,month,gai,veh_class_id,
        fuel_id,vcc,model_year,pid,speed_time, process_id, pol_id, er)
    SELECT DISTINCT 
---
 AS gai,
        b.veh_class_id, IF(b.vcc = 52000, 2, 1) AS fuel_id, b.vcc, d.model_year, 0 as pid,
        f.speed_bin, 14 AS process_id, 6 AS pol_id,
        e.pm_zm*f.pm_scf AS er
    FROM 
---
.def_hours AS a
    INNER JOIN 
---
.def_veh_classification_code AS b
        ON (b.vcc IN (21600,21700,31026,31025,31028,51000,52000))
    INNER JOIN 
---
.def_veh_class_ldv AS c
        ON (b.veh_class_id = c.veh_class_id)
    INNER JOIN 
---
.def_model_year AS d
    INNER JOIN 
---
.hd_bw_zmr AS e
        ON (c.veh_class_brakewear = e.Veh_Class_Brakewear
        AND d.my_range_hd_bw = e.my_range_hd_bw)
    INNER JOIN 
---
.hd_bw_scf AS f
        ON (c.veh_class_brakewear = f.Veh_Class_Brakewear
        AND e.my_range_hd_bw = f.my_range_hd_bw
        AND f.speed_bin IN(
---
))
    WHERE b.vcc IN (
---
) and
        d.model_year >= 
---
 AND d.model_year <= 
---
 AS gai,
        b.veh_class_id, 3 AS fuel_id, b.vcc, d.model_year, 0 as pid,
        f.speed_bin, 14 AS process_id, 6 AS pol_id,
        e.pm_zm*f.pm_scf*0.5 AS er
    FROM 
---
.def_veh_classification_code AS b
        ON (b.vcc IN (23700, 23600, 33026,33028))
    INNER JOIN 
---
))
    WHERE d.model_year >= 
---
.emission_rate_exh
---
.lhdt_er_temp
---
CREATE TABLE 
---
.lhdt_er_temp
        SELECT cal_year, month, gai, veh_class_id, fuel_id, vcc + 1 AS vcc,
            model_year, pid, speed_time, process_id, pol_id, er
        FROM 
---
.emission_rate_temp
        WHERE veh_class_id IN (5, 6);
---

        INSERT INTO 
---
.emission_rate_temp
            (cal_year, month, gai, veh_class_id, fuel_id, vcc, model_year, pid, speed_time, process_id, pol_id, er)
        SELECT cal_year, month, gai, veh_class_id, fuel_id, vcc, model_year,
            pid, speed_time, process_id, pol_id, er
        FROM 
---
.lhdt_er_temp;
        
---
-1 AS speed_time, 
---
model_year
---
```

### `ldv_activity_post_processing.pyc`

#### `<module>.activity_post_process(mySQL, myScen, gai, cyr)`

```sql
ldv_activity_post_processing.activity_post_process
---
 AND a.model_year IN (
---
.activity_population
---

CREATE TABLE 
---
.activity_population (INDEX idx (cyr, gai, vcc, model_year))
SELECT a.cyr,
       a.gai,
       a.veh_class_id,
       a.model_year,
       a.fuel_id,
       a.vcc,
       a.total_pop
FROM 
---
 a
WHERE a.cyr = 
---

  AND a.gai = 
---

  AND a.veh_class_id IN (
---
)
  AND a.veh_class_id NOT IN (5, 6)
  
---

  AND a.total_pop > 0
    
---

        INSERT INTO 
---
.activity_population
        SELECT a.cyr,
            a.gai,
            a.veh_class_id,
            a.model_year,
            a.fuel_id,
            a.vcc,
            a.total_pop
        FROM 
---
 a
        WHERE a.cyr = 
---

            AND a.gai = 
---

            AND a.veh_class_id IN (
---
)
            
---

            AND a.total_pop > 0
        
---

INSERT INTO 
---
.activity_population
SELECT a.cal_year AS cyr,
       a.gai,
       c.veh_class_id,
       a.model_year,
       c.fuel_id,
       b.vcc,
       SUM(a.pop) AS total_pop
FROM 
---
 a
INNER JOIN 
---
.ubus_fuel_type b USING (fuel_type)
INNER JOIN 
---
.def_veh_classification_code c USING (vcc)
WHERE a.cal_year = 
---

GROUP BY a.cal_year,
         a.gai,
         a.model_year,
         b.vcc,
         c.veh_class_id,
         c.fuel_id;
         
---
.activity_trips
---

        CREATE TABLE 
---
.activity_trips
            (PRIMARY KEY (cyr, gai, vcc, model_year, hour))
        SELECT a.cyr,
               a.gai,
               a.veh_class_id,
               a.model_year,
               a.fuel_id,
               a.vcc,
               c.hour,
               a.total_pop * IF(a.veh_class_id = 18, 1, d.adjustment_scalar) *
                   c.start_run_freq / 100 * b.vehicle_start AS trips
        FROM 
---
.activity_population a
        INNER JOIN 
---
.veh_start b USING (vcc, gai)
        LEFT JOIN 
---
.veh_start_adjustment d
            ON a.cyr = d.cyr AND
               a.veh_class_id = d.veh_class_id
        INNER JOIN 
---
.start_hour_distribution
---
 c USING(vcc)
        WHERE b.vehicle_start > 0
            AND (CAST(a.cyr AS SIGNED) - CAST(a.model_year AS SIGNED) + 1 = CAST(b.age AS SIGNED))
            AND a.vcc NOT IN (15100, 25100, 25200, 25300);
        
---

            INSERT INTO 
---
.activity_trips
                (cyr, gai, veh_class_id, model_year, fuel_id, vcc, hour, trips)
            SELECT a.cyr, a.gai, a.veh_class_id, a.model_year, a.fuel_id,
                a.vcc, c.hour,
                a.total_pop * IF(a.veh_class_id = 18, 1, d.adjustment_scalar) *
                c.start_run_freq / 100 * 
---
 AS trips
            FROM 
---
.activity_population a
            INNER JOIN 
---
 c
                USING (vcc)
            LEFT JOIN 
---
.veh_start_adjustment d
            ON a.cyr = d.cyr AND
               a.veh_class_id = d.veh_class_id
            WHERE CAST(a.cyr AS SIGNED) - CAST(a.model_year AS SIGNED) + 1 > 45
            
---
.activity_trips
                (cyr, gai, veh_class_id, model_year, fuel_id, vcc, hour, trips)
            SELECT 
---
, a.veh_class_id, a.model_year, a.fuel_id, a.vcc,
                a.hour, SUM(a.trips) AS trips
            FROM 
---
.phev_trips a
            WHERE a.blended = "Y" OR (a.blended = "N" AND a.firststart = "Y")
            GROUP BY veh_class_id, model_year, fuel_id, vcc, hour
            
---
.idle_min_per_start
---

    CREATE TABLE 
---
.idle_min_per_start (INDEX idx(vcc,hour))
    SELECT a.veh_class_id,
           a.fuel_id,
           a.vcc,
           a.hour,
           SUM(a.idle_time / 100) AS idle_min_per_start
    FROM 
---
.time_on_idle_freq a
    WHERE a.veh_class_id >= 5
    GROUP BY a.veh_class_id,
             a.fuel_id,
             a.vcc,
             a.hour;
    
---
.trips_day
---
.trips_day (INDEX (vcc))
    SELECT a.cyr,
           a.gai,
           a.veh_class_id,
           a.fuel_id,
           a.vcc,
           a.model_year,
           SUM(a.trips) AS trips_per_day
    FROM 
---
.activity_trips a
    GROUP BY a.cyr,
            a.gai,
            a.veh_class_id,
            a.fuel_id,
            a.vcc,
            a.model_year;
    
---
.activity_idle_hours
---
.activity_idle_hours
        SELECT a.cyr,
            a.gai,
            a.veh_class_id,
            a.model_year,
            a.fuel_id,
            a.vcc,
            b.hour,
            b.idle_min_per_start * a.trips_per_day * c.idle_frac / 60 AS idle_hours
        FROM 
---
.idle_frac c
        INNER JOIN 
---
.idle_min_per_start b USING (vcc)
        INNER JOIN 
---
.trips_day a USING (vcc)
        HAVING idle_hours > 0
        
---
.activity_vmt
---
* d.ld_fuel_matching_scalar
---
INNER JOIN 
---
.fuel_use d ON a.cyr = d.cal_year
---
.activity_vmt (PRIMARY KEY (cyr, gai, vcc, model_year, hour))
        SELECT a.cyr,
            a.gai,
            a.veh_class_id,
            a.model_year,
            a.fuel_id,
            a.vcc,
            b.hour,
            a.vmt 
---

                * IF(b.vmt_run_freq = 0,
                     
---
,
                     b.vmt_run_freq) / 100
                / c.operation_days AS vmt
        FROM 
---
 a
        INNER JOIN 
---
.vmt_hour_distribution b USING (vcc)
        INNER JOIN 
---
.def_veh_classification_code c USING (vcc)
        
---

        WHERE a.cyr = 
---
)
            AND a.veh_class_id NOT IN (5, 6)
            
---

            AND a.vcc NOT IN (15100, 25100, 25200, 25300)
            AND a.vmt > 0
        
---
.activity_vmt
                (cyr, gai, veh_class_id, model_year, fuel_id, vcc, hour, vmt)
            SELECT a.cyr, a.gai, a.veh_class_id, a.model_year, a.fuel_id, a.vcc,
                a.hour, a.gvmt
            FROM 
---
.phev_vmt a
            
---
.activity_vmt
        SELECT a.cyr,
            a.gai,
            a.veh_class_id,
            a.model_year,
            a.fuel_id,
            a.vcc,
            b.hour,
            a.vmt
                * IF(b.vmt_run_freq = 0,
                     
---
.def_veh_classification_code c USING (vcc)
        WHERE a.cyr = 
---

            AND a.vmt > 0
        
---
.activity_vmt
                (cyr, gai, veh_class_id, model_year, fuel_id, vcc, hour, vmt)
            SELECT a.cal_year,
                a.gai,
                c.veh_class_id,
                a.model_year,
                c.fuel_id,
                b.vcc,
                d.hour,
                SUM(a.vmt
                    * IF(d.vmt_run_freq = 0,
                         
---
,
                         d.vmt_run_freq) / 100
                    / c.operation_days)
            FROM 
---
 a
            INNER JOIN 
---
.ubus_fuel_type b USING (fuel_type)
            INNER JOIN 
---
.def_veh_classification_code c USING (vcc)
            INNER JOIN 
---
.vmt_hour_distribution d USING(vcc)
            WHERE a.cal_year = 
---
 AND
                  a.gai = 
---

                  
---

            GROUP BY a.cal_year,
                    a.gai,
                    a.model_year,
                    b.vcc,
                    d.hour,
                    c.veh_class_id,
                    c.fuel_id
            
---
.activity_vmt_spd
---

            CREATE TABLE 
---
.activity_vmt_spd (
                `cyr` year(4) NOT NULL,
                `gai` tinyint(4) NOT NULL,
                `veh_class_id` tinyint(4) NOT NULL,
                `model_year` year(4) NOT NULL,
                `fuel_id` tinyint(4) NOT NULL,
                `vcc` int(11) NOT NULL,
                `hour` tinyint(4) NOT NULL,
                `speed_bin` tinyint(4) NOT NULL,
                `vmt` double NOT NULL,
                PRIMARY KEY (cyr, gai, vcc, model_year, hour, speed_bin)
            )
            
---
.activity_vmt_spd
            SELECT a.cyr,
                a.gai,
                a.veh_class_id,
                a.model_year,
                a.fuel_id,
                a.vcc,
                a.hour,
                b.speed_bin,
                a.vmt * b.area_speed_fraction / 100 AS vmt
            FROM 
---
.computed_area_speed_frac_ld b
            INNER JOIN 
---
.activity_vmt a
                USING (veh_class_id, hour)
            WHERE a.vcc NOT IN (31025, 32025, 33025, 34025,
                                15100, 25100, 25200, 25300,
                                13100, 23100, 23200, 23300)
            
---

                INSERT INTO 
---
.activity_vmt_spd
                SELECT a.cyr, a.gai, a.veh_class_id, a.model_year,
                    a.fuel_id, a.vcc, a.hour, b.speed_bin,
                    a.gvmt * b.area_speed_fraction / 100 AS vmt
                FROM 
---
.computed_area_speed_frac_ld b
                INNER JOIN 
---
.phev_vmt a
                    USING (veh_class_id, hour)
                WHERE a.fuel_id = 5
                
---
.activity_vmt_spd
            SELECT a.cyr, a.gai, a.veh_class_id, a.model_year, a.fuel_id, a.vcc,
                a.hour, b.speed_bin, a.vmt * b.evmt_frac AS vmt
            FROM 
---
.activity_vmt a
            INNER JOIN 
---
.bev_phev_econs b
                USING (vcc)
            WHERE b.type = "BEV" AND
                b.evmt_frac > 0 AND
                a.vcc IN (13100, 23100, 23200, 23300)
            
---
.activity_vmt_spd
                SELECT a.cal_year AS cyr,
                    a.gai,
                    c.veh_class_id,
                    a.model_year,
                    c.fuel_id,
                    b.vcc,
                    d.hour,
                    s.speed_bin,
                    SUM(a.vmt
                        * IF(d.vmt_run_freq = 0,
                             
---
,
                             d.vmt_run_freq) / 100
                        * s.area_speed_fraction / 100) / 327 AS vmt
                FROM 
---
 a
                INNER JOIN 
---
.ubus_fuel_type b USING (fuel_type)
                INNER JOIN 
---
.def_veh_classification_code c USING (vcc)
                INNER JOIN 
---
.vmt_hour_distribution d USING(vcc)
                INNER JOIN 
---
.computed_area_speed_frac_ld s USING (hour)
                WHERE a.cal_year = 
---
 AND
                      a.gai = 
---

                      
---
 AND
                      ((s.veh_class_id = 18 AND a.rank_ubus <> "T5") OR
                       (s.veh_class_id = 6  AND a.rank_ubus =  "T5"))
                GROUP BY a.cal_year,
                        a.gai,
                        a.model_year,
                        b.vcc,
                        d.hour,
                        c.veh_class_id,
                        c.fuel_id,
                        s.speed_bin
                
---
.vmt_hour_electric_lhd
---
.vmt_hour_electric_lhd
        (PRIMARY KEY (vcc, hour))
    SELECT t1.vcc, t1.hour,
        IF(t2.vmt_sum = 0, 0, 100 * t1.vmt / t2.vmt_sum) AS vmt_run_freq
    FROM (
        SELECT vcc, hour, SUM(vmt) AS vmt
        FROM 
---
.activity_vmt
        WHERE vcc IN (23400, 23401, 23500, 23501)
        GROUP BY vcc, hour
    ) t1
    LEFT JOIN (
        SELECT vcc, SUM(vmt) AS vmt_sum
        FROM 
---
.activity_vmt
        WHERE vcc IN (23400, 23401, 23500, 23501)
        GROUP BY vcc
   ) t2
        USING (vcc)
        
---
.activity_operating_hours
---
.activity_operating_hours (
            `cyr` YEAR(4) DEFAULT NULL,
            `gai` TINYINT(4) DEFAULT NULL,
            `veh_class_id` TINYINT(4) DEFAULT NULL,
            `model_year` YEAR(4) DEFAULT NULL,
            `fuel_id` TINYINT(4) DEFAULT NULL,
            `vcc` INT(11) DEFAULT NULL,
            `hour` TINYINT(4) DEFAULT NULL,
            `operating_hours` DOUBLE DEFAULT NULL
        )
        
---
.activity_operating_hours
        SELECT a.cyr,
            a.gai,
            a.veh_class_id,
            a.model_year,
            a.fuel_id,
            a.vcc,
            a.hour,
            SUM(a.trips * b.hours_per_trip) AS operating_hours
        FROM 
---
.activity_trips a
        INNER JOIN (
            SELECT vcc, hour, IF(SUM(time_on_freq) = 0,
                                 0,
                                 SUM(time_on * time_on_freq) / SUM(time_on_freq) / 60)
                AS hours_per_trip
            FROM 
---
.time_on_freq
            GROUP BY vcc, hour
        ) b USING (vcc, hour)
        GROUP BY a.cyr,
                a.gai,
                a.veh_class_id,
                a.model_year,
                a.fuel_id,
                a.vcc,
                a.hour
        
---
.activity_operating_hours
        SELECT a.cyr,
            a.gai,
            a.veh_class_id,
            a.model_year,
            a.fuel_id,
            a.vcc,
            a.hour,
            SUM((a.trips * b.hours_per_trip)*((1-c.UF_Blended)*c.BlendFrac+(1-c.UF_Nonblended)*(1-c.BlendFrac))) AS operating_hours
        FROM 
---
.phev_trips a
        INNER JOIN (
            SELECT
                vcc + 4000 AS vcc,
                hour, IF(SUM(time_on_freq) = 0,
                        0,
                        SUM(time_on * time_on_freq) / SUM(time_on_freq) / 60)
                AS hours_per_trip
            FROM 
---
.time_on_freq
            WHERE (vcc DIV 1000) MOD 10 = 1
            GROUP BY vcc, hour
        ) b USING (vcc, hour)
        INNER JOIN 
---
.phev_fuf_blendfrac3 c USING (model_year, veh_class_id)
        GROUP BY a.cyr,
                a.gai,
                a.veh_class_id,
                a.model_year,
                a.fuel_id,
                a.vcc,
                a.hour
            
---
.activity_coldsoak_hours
---
.activity_coldsoak_hours (
        `cyr` YEAR(4) DEFAULT NULL,
        `gai` TINYINT(4) DEFAULT NULL,
        `veh_class_id` TINYINT(4) DEFAULT NULL,
        `model_year` YEAR(4) DEFAULT NULL,
        `fuel_id` TINYINT(4) DEFAULT NULL,
        `vcc` INT(11) DEFAULT NULL,
        `hour` TINYINT(4) DEFAULT NULL,
        `coldsoak_hours` DOUBLE DEFAULT NULL
        )
        
---
.activity_coldsoak_hours
        SELECT a.cyr, a.gai, a.veh_class_id, a.model_year, a.fuel_id, a.vcc, a.hour,
                AVG((d.total_pop - a.operating_hours) * c.soakactivityfraction) AS coldsoak_hours
        FROM 
---
.activity_operating_hours a
        INNER JOIN 
---
.evap_soakactivityfraction c
            ON c.monthid IN (
---
) AND c.zoneid = 
---
 AND c.hourdayid DIV 10 = a.hour AND c.opModeID = 151
        INNER JOIN 
---
.activity_population d
            USING (cyr, gai, vcc, model_year)
        GROUP BY a.cyr, a.gai, a.veh_class_id, a.model_year, a.fuel_id, a.vcc, a.hour
        
---
.activity_hotsoak_hours
---
.activity_hotsoak_hours (
        `cyr` YEAR(4) DEFAULT NULL,
        `gai` TINYINT(4) DEFAULT NULL,
        `veh_class_id` TINYINT(4) DEFAULT NULL,
        `model_year` YEAR(4) DEFAULT NULL,
        `fuel_id` TINYINT(4) DEFAULT NULL,
        `vcc` INT(11) DEFAULT NULL,
        `hour` TINYINT(4) DEFAULT NULL,
        `hotsoak_hours` DOUBLE DEFAULT NULL
        )
        
---
.activity_hotsoak_hours
        SELECT a.cyr, a.gai, a.veh_class_id, a.model_year, a.fuel_id, a.vcc, a.hour,
                AVG((d.total_pop - a.operating_hours) * c.soakactivityfraction) AS hotsoak_hours
        FROM 
---
 AND c.hourdayid DIV 10 = a.hour AND c.opModeID = 150
        INNER JOIN 
---
.activity_population d
            USING (cyr, gai, vcc, model_year)
        GROUP BY a.cyr, a.gai, a.veh_class_id, a.model_year, a.fuel_id, a.vcc, a.hour
    
---
```

#### `<module>._add_act_lhd_public_other(mySQL, myScen, activity, activity_table)`

```sql
ldv_activity_post_processing._calculate_lhd_public
---
a.vcc AS vcc
---
a.vcc + 1 AS vcc
---
model_year
---
.lhd_public_temp
---

    CREATE TABLE 
---
.lhd_public_temp
    SELECT 
---
 * b.public_ratio AS 
---

    FROM 
---
 a
    INNER JOIN 
---
.lhdt_public_ratio b
        ON a.gai = b.gai_reference AND a.vcc = b.vcc_reference AND a.cyr = b.cal_year AND a.model_year = b.model_year
    
---
.lhd_other_temp
---
.lhd_other_temp
    SELECT 
---
 * b.nonpublic_ratio AS 
---

    DELETE FROM 
---

    WHERE veh_class_id IN (5, 6)
    
---

    INSERT INTO 
---

    SELECT * FROM 
---
.lhd_public_temp
    WHERE vcc in (
---
);
    
---
.lhd_other_temp
    WHERE vcc in (
---
```

### `report/reports.pyc`

#### `<module>.init_emission_tables(mySQL, cat_id)`

```sql
output.reports.init_emission_tables
---
.sg_report_emissions
---

    CREATE TABLE 
---
.sg_report_emissions (
        `cal_year` year(4) NOT NULL,
        `month` tinyint(3) unsigned NOT NULL,
        `gai` tinyint(3) unsigned NOT NULL,
        `vcc` int(11) NOT NULL,
        
---
`cat_id` TINYINT(3) NULL,
---

        `process_id` tinyint(3) unsigned NOT NULL,
        `pol_id` tinyint(3) unsigned NOT NULL,
        `emission` double NOT NULL,
        KEY `idx` (`cal_year`,`gai`,`vcc`,`process_id`,
---
`cat_id`,
---
`pol_id`),
        KEY `SG` (`cal_year`,`gai`))
    
---
```

#### `<module>.init_sg_summarize_activity(mySQL, cat_id)`

```sql
output.reports.init_sg_summarize_activity
---
.activity_summary_sg
---

    CREATE TABLE 
---
.activity_summary_sg (
        `cal_year` YEAR(4) NOT NULL,
        `gai` TINYINT(3) unsigned NOT NULL,
        `vcc` INT(10) unsigned NOT NULL,
        
---
`cat_id` TINYINT(3) NULL,
---

        `cvmt` DOUBLE DEFAULT NULL,
        `evmt` DOUBLE DEFAULT NULL,
        `population` DOUBLE DEFAULT NULL,
        `trips` DOUBLE DEFAULT NULL)
    
---
```

#### `<module>.sg_summarize_activity(mySQL, vmt_table, pop_table, trip_table, cat_id)`

```sql
output.reports.sg_summarize_activity
---
, cat_id
---
.activity_summary
---

    CREATE TABLE 
---
.activity_summary (
        `cal_year` year(4) NOT NULL,
        `gai` tinyint(3) unsigned NOT NULL,
        `vcc` int(10) unsigned NOT NULL,
        
---
cat_id tinyint(3) NOT NULL,
---

        `cvmt` double DEFAULT NULL,
        `evmt` double DEFAULT NULL,
        `population` double DEFAULT NULL,
        `trips` double DEFAULT NULL
    )
    
---

    INSERT INTO 
---
.activity_summary
        (cal_year, gai, vcc
---
, cvmt, evmt)
    SELECT cal_year, gai, vcc
---
, SUM(cvmt) AS cvmt, SUM(evmt) AS evmt
    FROM 
---

    GROUP BY cal_year, gai, vcc
---

    HAVING SUM(cvmt + evmt) > 0
    
---
You shouldn't ever get this message, hopefully...
---
.trips_sum
---
.trips_sum
    SELECT gai, cal_year, vcc
---
, SUM(trips) AS trips
    FROM 
---

    GROUP BY gai, cal_year, vcc
---

    UPDATE 
---
.activity_summary a
    INNER JOIN 
---
.trips_sum t
        USING (cal_year, gai, vcc
---
)
    SET a.trips = t.
---
population
---
.pop_sum
---
.pop_sum
    SELECT gai, cal_year, vcc
---
, SUM(population) AS population
    FROM 
---
.pop_sum t
    USING (cal_year, gai, vcc
---
)
    SET a.population = t.
---
.sg_user_daily_vmt_veh_tech
---
.activity_summary_vmt
---

        CREATE TABLE 
---
.activity_summary_vmt
        SELECT act.gai, act.cal_year, act.vcc, SUM(act.cvmt) AS cvmt,
            SUM(act.evmt) AS evmt
        FROM 
---
.activity_summary act
        GROUP BY gai, cal_year, vcc
        
---
.activity_summary_scalars
---
.activity_summary_scalars
        SELECT act.gai, act.cal_year, act.vcc,
            usr.new_vmt / (act.cvmt + act.evmt) AS fraction
        from 
---
.activity_summary_vmt act,
            
---
.sg_user_daily_vmt_veh_tech usr
        where act.gai = usr.gai AND act.cal_year = usr.cal_year AND
            act.vcc = usr.vcc
        
---

        UPDATE 
---
.activity_summary act
        INNER JOIN 
---
.activity_summary_scalars usr
        USING (cal_year, gai, vcc)
        SET act.trips = act.trips * usr.fraction,
            act.cvmt = act.cvmt* usr.fraction,
            act.evmt = act.evmt* usr.fraction
        
---
.sg_scalar_daily_vmt_total
---
.sg_scalar_daily_vmt_total sclr
        USING (cal_year, gai)
        SET act.trips = act.trips * sclr.scalar,
            act.cvmt = act.cvmt * sclr.scalar,
            act.evmt = act.evmt * sclr.scalar
        
---
.vmt_sg
---
.vmt_sg
    SELECT gai, cal_year, vcc, SUM(cvmt) AS cvmt, SUM(evmt) AS evmt
    FROM 
---
.activity_summary
    GROUP BY gai, cal_year, vcc
    
---
.trips_sg
---
.trips_sg
    SELECT gai, cal_year, vcc, SUM(trips) AS trips
    FROM 
---
.population_sg
---
.population_sg
    SELECT gai, cal_year, vcc, sum(population) AS population
    FROM 
---
.activity_summary_sg
        (cal_year, gai, vcc
---
, cvmt, evmt, population, trips)
    SELECT cal_year, gai, vcc
---
, cvmt, evmt, population, trips
    FROM 
---
.activity_summary
    
---
```

#### `<module>.ctf_report(mySQL, emission_table, myScenario, sg_mode, dump_file)`

```sql
output.reports.ctf_report
---
.ctf_report
---
.activity_summary_sg
---
.activity_summary
---

    CREATE TABLE 
---
  (
        `calyr` smallint(6) DEFAULT NULL,
        `dis` varchar(3) DEFAULT NULL,
        `air_basin` varchar(3) DEFAULT NULL,
        `county` smallint(6) DEFAULT NULL,
        `eic` double DEFAULT NULL,
        `pr` double DEFAULT NULL,
        `hpdy` int(4) DEFAULT '24',
        `dpwk` int(4) DEFAULT '7',
        `jant` double DEFAULT '8.33',
        `febt` double DEFAULT '8.33',
        `mart` double DEFAULT '8.33',
        `aprt` double DEFAULT '8.33',
        `mayt` double DEFAULT '8.33',
        `junt` double DEFAULT '8.33',
        `jult` double DEFAULT '8.33',
        `augt` double DEFAULT '8.33',
        `sept` double DEFAULT '8.33',
        `octt` double DEFAULT '8.33',
        `novt` double DEFAULT '8.33',
        `dect` double DEFAULT '8.33',
        `pol` int(11) DEFAULT NULL,
        `emfact` double DEFAULT NULL,
        `season` varchar(14) DEFAULT NULL,
        `sumems` double DEFAULT NULL,
        `version` varchar(15) DEFAULT NULL,
        `operator` varchar(3) DEFAULT NULL,
        `tdate` datetime DEFAULT NULL,
        `vmt` double DEFAULT NULL,
        `veh_population` double DEFAULT NULL,
        `fuel_consumption` double DEFAULT NULL,
        `fuel_type` varchar(4) DEFAULT NULL,
        `op_days` double DEFAULT NULL
    )
---
.tmp_ems_ctf
---
.tmp_ems_ctf
    SELECT cal_year, gai, vcc, process_id, cat_id, pol_id,
        SUM(emission) AS emission
    FROM 
---

    GROUP BY cal_year, gai, vcc, process_id, cat_id, pol_id
    
---
.ctf_activity_pr
---
.ctf_activity_pr (
        `cal_year` year(4) DEFAULT NULL,
        `gai` tinyint(4) DEFAULT NULL,
        `vcc` int(11) DEFAULT NULL,
        `process_id` int(11) DEFAULT NULL,
        `cat_id` tinyint(4) DEFAULT NULL,
        `pr` double DEFAULT NULL,
        `vmt` double DEFAULT NULL,
        `veh_population` double DEFAULT NULL,
        `fuel_consumption` double DEFAULT NULL,
        `fuel_type` varchar(4) DEFAULT NULL,
        `op_days` double DEFAULT NULL
    )
    
---
process_id
---
cat_id
---
.tmp_gai_cal_year
---
.tmp_gai_cal_year
    SELECT DISTINCT gai, cal_year
    FROM 
---

    INSERT INTO 
---
.ctf_activity_pr (cal_year, gai, vcc, process_id, cat_id)
    SELECT DISTINCT e.cal_year, e.gai, e.vcc, e.process_id, e.cat_id
    FROM 
---
.tmp_ems_ctf e, 
---
.tmp_gai_cal_year t
    WHERE e.gai = t.gai AND e.cal_year = t.cal_year
    
---

    UPDATE 
---
.ctf_activity_pr pr
    INNER JOIN 
---
.tmp_ems_ctf e
        ON pr.cal_year = e.cal_year AND pr.gai = e.gai AND pr.vcc = e.vcc AND
            pr.cat_id = e.cat_id
    SET pr.fuel_consumption = e.emission
    WHERE e.pol_id = 14
    
---
.def_veh_classification_code tmp
    SET pr.fuel_type = tmp.fuel_abbrev
    WHERE pr.vcc = tmp.vcc
    
---
.def_veh_classification_code tmp
    SET pr.op_days = tmp.operation_days
    WHERE pr.vcc = tmp.vcc
    
---
 a
        ON pr.cal_year = a.cal_year AND pr.gai = a.gai AND pr.vcc = a.vcc AND pr.cat_id = a.cat_id
    INNER JOIN 
---
.def_process p USING (process_id)
    SET pr.pr = a.cvmt +a.evmt
    WHERE process_activity = "VMT"
    
---
.def_process p USING (process_id)
    SET pr.pr = a.trips
    WHERE p.process_activity = "Trips"
    
---
.def_process p USING (process_id)
    SET pr.pr = a.population
    WHERE p.process_activity = "Population"
    
---
.def_process p USING (process_id)
    INNER JOIN 
---
.def_veh_classification_code hd USING (vcc)
    SET pr.pr = NULL
    WHERE process_activity = "Trips" AND hd.light_heavy = "Heavy Duty"
    
---
 a
        ON pr.cal_year = a.cal_year AND pr.gai = a.gai AND pr.vcc = a.vcc AND
            pr.cat_id = a.cat_id
    SET pr.veh_population = a.population
    WHERE pr.process_id = 1
    
---
 a
        ON pr.cal_year = a.cal_year AND pr.gai = a.gai AND pr.vcc = a.vcc AND
            pr.cat_id = a.cat_id
    SET pr.veh_population = a.population
    WHERE pr.process_id = 13 and pr.cat_id = -1
    
---
 a
        ON pr.cal_year = a.cal_year AND pr.gai = a.gai AND pr.vcc = a.vcc AND
            pr.cat_id = a.cat_id
    SET pr.vmt = a.cvmt + a.evmt
    WHERE pr.process_id = 1
    
---
 a
        ON pr.cal_year = a.cal_year AND pr.gai = a.gai AND pr.vcc = a.vcc AND
            pr.cat_id = a.cat_id
    SET pr.vmt = a.cvmt + a.evmt
    WHERE pr.process_id = 13 AND pr.cat_id = -1
    
---
.ctf_activity_eic_pr
---
.ctf_activity_eic_pr AS
    SELECT cal_year, gai, eic, fuel_type, SUM(pr) AS pr, SUM(vmt) AS vmt,
        SUM(veh_population) as veh_population,
        SUM(fuel_consumption) AS fuel_consumption, SUM(op_days) AS op_days
    FROM 
---
.ctf_activity_pr pr,
        
---
.def_vcc_process_id_cat_id_to_eic eic
    WHERE eic.vcc = pr.vcc AND eic.process_id = pr.process_id AND
        eic.cat_id = pr.cat_id
    GROUP BY cal_year, gai, eic, fuel_type
    
---
.tmp_ems_eic_ctf
---
.tmp_ems_eic_ctf
    SELECT cal_year, gai, eic, pol_id, SUM(emission) AS emission
    FROM 
---
.tmp_ems_ctf ems,
        
---
.def_vcc_process_id_cat_id_to_eic eic
    WHERE eic.vcc = ems.vcc AND eic.process_id = ems.process_id AND
        eic.cat_id = ems.cat_id
    GROUP BY cal_year, gai, eic, pol_id
    
---

        (calyr, dis, air_basin, county, eic, pr, pol, season, emfact, sumems,
        version, operator, tdate, vmt, veh_population, fuel_consumption, fuel_type,
        op_days)
    SELECT ems.cal_year, air_district_code, air_basin_code, county_code,
        ems.eic, pr.pr * 365 / 1000, p.cefs_code,
        "
---
",
        IF(pr = 0, NULL, emission * 2000 / (pr.pr / 1000)), emission, "0.9",
        "EMF", DATE(NOW()), pr.vmt, pr.veh_population, pr.fuel_consumption,
        pr.fuel_type, pr.op_days
    FROM 
---
.tmp_ems_eic_ctf ems, 
---
.def_pollutant p,
        
---
.def_areas gai, 
---
.ctf_activity_eic_pr pr
    WHERE ems.pol_id = p.pol_id
        AND p.cefs_code > 0 and ems.eic > 0
        AND pr.eic = ems.eic
        AND ems.gai = gai.gai and ems.gai = pr.gai
        AND ems.cal_year = pr.cal_year
    
---
%m/%d/%Y
---
.tmp_ctf
---
.tmp_ctf
    SELECT calyr, dis,air_basin, county, CONV(eic, 10, 10) AS eic_txt, pr,
        hpdy, dpwk, jant, febt, mart, aprt, mayt, junt, jult, augt, sept, octt,
        novt, dect, pol, emfact, "
---
", sumems,
        version, operator, "
---
" AS date, vmt, veh_population,
        fuel_consumption, fuel_type, op_days
    FROM 
---
ctf_output.csv
---
```

### `sg_excel_reader.pyc`

#### `<module>.sg_excel_read_settings(mySQL, xlname)`

```sql
sg_excel_reader.sg_excel_read_settings
---
SG Input file 
---
 not found
---
.settings
---

        CREATE TABLE 
---
.settings (
            attribute VARCHAR(45) NOT NULL ,
            value VARCHAR(45) NOT NULL
        )
        
---
Settings
---
No settings found
---

    INSERT INTO 
---
.settings (attribute, value)
    VALUES 
---
Success
---
```

#### `<module>.sg_excel_read(mySQL, xlname)`

```sql
sg_excel_reader.sg_excel_read
---
SG Input file %s not found
---
Daily_Total_VMT
---
 is Empty
---
Sheet 
---
: Invalid or Misspelled Area Name: 
---
: GAI should be an integer value between 1 and 70
---
Calendar Year must be between 2000 and 2050
---
Calendar Year is not a number
---
New Total VMT is not a numeric value
---
ignoring empty line: 
---
.sg_user_daily_vmt_total
---

            CREATE TABLE 
---
.sg_user_daily_vmt_total (
                area_type VARCHAR(45) NOT NULL,
                area_name VARCHAR(45) NOT NULL,
                gai INT NOT NULL,
                subarea VARCHAR(45) NOT NULL,
                cal_year INT NOT NULL,
                new_total_vmt DOUBLE NULL,
                PRIMARY KEY (gai, cal_year)
            )
            
---

            INSERT INTO 
---
.sg_user_daily_vmt_total
                (area_type, area_name, gai, subarea, cal_year, new_total_vmt)
            VALUES 
---

            
---
.sg_user_areas
---
.sg_user_areas
            SELECT DISTINCT area_type, area_name, gai
            FROM 
---
.sg_user_daily_vmt_total
            
---
Daily_VMT_By_Veh_Tech
---
: Invalid or Misspelled Veh_Tech name: 
---
VMT is not a number
---

                    ('
---
')
                    
---
.sg_user_daily_vmt_veh_tech
---
.sg_user_daily_vmt_veh_tech (
                area_type VARCHAR(45) NOT NULL,
                area_name VARCHAR(45) NOT NULL,
                gai INT(11) NOT NULL,
                subarea VARCHAR(45) NOT NULL,
                cal_year INT(11) NOT NULL,
                ef_veh_tech VARCHAR(45) DEFAULT NULL,
                vcc INT(11) NOT NULL,
                new_vmt DOUBLE DEFAULT NULL,
                PRIMARY KEY (area_name, gai, cal_year, vcc)
            )
            
---
.sg_user_daily_vmt_veh_tech
                (area_type, area_name, gai, subarea, cal_year, ef_veh_tech, vcc,
                new_vmt)
            VALUES 
---
.sg_user_daily_vmt_veh_tech
            
---
Hourly_Fraction_Veh_Tech_Speed
---
Hour is not a number
---
Speed fraction 
---
 is not a number
---
 is empty.
---
Unmatched sub-area or calendar year for speed distribution
---
.sg_user_hourly_fraction_veh_tech_speed
---
.sg_user_hourly_fraction_veh_tech_speed (
                area_type VARCHAR(45) NOT NULL,
                area_name VARCHAR(45) NOT NULL,
                gai INT(11) NOT NULL,
                subarea VARCHAR(45) NOT NULL,
                cal_year INT(11) NOT NULL,
                ef_veh_tech VARCHAR(45) DEFAULT NULL,
                vcc INT(11) NOT NULL,
                hour INT(11) NOT NULL,
                speed_bin INT(11) NOT NULL,
                fraction DOUBLE DEFAULT NULL,
                PRIMARY KEY (area_name, gai, cal_year, vcc, hour, speed_bin),
                KEY idx (gai, cal_year, vcc, hour)
            )
            
---
Loading sg_user_hourly_fraction_veh_tech_speed 
---
 records ...
---

                INSERT INTO 
---
.sg_user_hourly_fraction_veh_tech_speed
                    (area_type, area_name, gai, subarea, cal_year, ef_veh_tech,
                        vcc, hour, speed_bin, fraction)
                VALUES 
---

                
---
.tmp_speed_keys
---
.tmp_speed_keys
            SELECT DISTINCT area_type, area_name, gai, subarea, cal_year, vcc,
                ef_veh_tech, hour
            FROM 
---
.sg_user_hourly_fraction_veh_tech_speed
            
---
.tmp_all_speed_keys
---
.tmp_all_speed_keys
            SELECT area_type, area_name, gai, subarea, cal_year, vcc,
                ef_veh_tech, hour, s.speed_bin, 0.0 AS fraction
            FROM 
---
.tmp_speed_keys k, 
---
.def_speed_bin s
            
---

            DELETE FROM 
---
.tmp_all_speed_keys
            WHERE (gai, cal_year, vcc, hour, speed_bin) IN (
                SELECT s.gai, s.cal_year, s.vcc, s.hour, s.speed_bin
                FROM 
---
.sg_user_hourly_fraction_veh_tech_speed s
            )
            
---
.sg_user_hourly_fraction_veh_tech_speed
                (area_type, area_name, gai, subarea, cal_year, vcc,
                    ef_veh_tech, hour, speed_bin, fraction)
            SELECT area_type, area_name, gai, subarea, cal_year, vcc,
                ef_veh_tech, hour, speed_bin, fraction
            FROM 
---
.tmp_all_speed_keys
            
---

            SELECT gai, cal_year, vcc, hour, SUM(fraction) AS fraction
            FROM 
---
.sg_user_hourly_fraction_veh_tech_speed
            GROUP BY gai, cal_year, vcc, hour
            
---
Sub-Area 
---
 Calendar Year 
---
 Vehicle Class 
---
 Hour 
---
 does not add up to 100 percent
---
VMT sheet is missing
---
Success
---
```

#### `<module>.sg_user_provided(mySQL)`

```sql
sg_excel_reader.sg_user_provided
---
.sg_user_provided
---

    CREATE TABLE 
---
.sg_user_provided (
        `gai` INT(11) NOT NULL,
        `cal_year` INT(11) NOT NULL,
        `vmt_type` VARCHAR(64) DEFAULT NULL,
        `speed_type` VARCHAR(64) DEFAULT NULL,
        PRIMARY KEY (gai, cal_year)
    )
    
---
.sg_user_daily_vmt_total
---

        INSERT IGNORE INTO 
---
.sg_user_provided
        SELECT gai, cal_year, 'Total', 'None'
        FROM 
---
.sg_user_daily_vmt_total
        
---
.sg_user_daily_vmt_veh_tech
---

        INSERT INTO 
---
.sg_user_provided
        SELECT gai, cal_year, 'By Veh Tech', 'None'
        FROM 
---
.sg_user_daily_vmt_veh_tech
        GROUP BY gai, cal_year
        
---
.sg_user_hourly_fraction_veh_tech_speed
---

        UPDATE 
---
.sg_user_provided p,
            
---
.sg_user_hourly_fraction_veh_tech_speed s
        SET p.speed_type = 'Hourly'
        WHERE p.gai = s.gai and p.cal_year = s.cal_year
        
---
```

### `sg_excel_writer.pyc`

#### `<module>.sg_user_areas(mySQL, myScenario)`

```sql
sg_excel_writer.sg_user_areas
---
.sg_user_areas
---

    CREATE TABLE 
---
.sg_user_areas (
        area_type VARCHAR(45) NOT NULL,
        area_name VARCHAR(45) NOT NULL,
        gai INT(11) NOT NULL,
        PRIMARY KEY (gai)
    )
    
---
Area not found
---

    INSERT INTO 
---
.sg_user_areas (area_type, area_name, gai)
    VALUES 
---
```

#### `<module>.sg_hourly_default_speed_fractions(mySQL, vmt_source)`

```sql
sg_excel_writer.sg_hourly_default_speed_fractions
---
cvmt + evmt
---
.tmp_hourly
---

    CREATE TABLE 
---
.tmp_hourly
        (PRIMARY KEY (gai, cal_year, vcc, hour))
    SELECT gai, cal_year, vcc, hour,
        IF(MOD(vcc DIV 1000, 10) = 5,
           SUM(
---
),
           SUM(
---
)) AS vmt
    FROM 
---

    GROUP BY gai, cal_year, vcc, hour
    HAVING SUM(
---
) > 0
    
---
.tmp_hourly_speed
---
.tmp_hourly_speed
        (PRIMARY KEY (gai, cal_year, vcc, hour, speed_bin))
    SELECT gai, cal_year, vcc, hour, speed_bin,
        IF(MOD(vcc DIV 1000, 10) = 5,
           SUM(
---

    GROUP BY gai, cal_year, vcc, hour, speed_bin
    
---
.sg_fraction_hourly_vmt_vehtech_speed
---
.sg_fraction_hourly_vmt_vehtech_speed
        (PRIMARY KEY (gai, cal_year, vcc, hour, speed_bin))
    SELECT s.gai, s.cal_year, s.vcc, s.hour, s.speed_bin,
        s.vmt / t.vmt AS fraction
    FROM 
---
.tmp_hourly t
    INNER JOIN 
---
.tmp_hourly_speed s
        USING (gai, cal_year, vcc, hour)
    ORDER BY s.gai, s.cal_year, s.vcc, s.hour, s.speed_bin;
    
---
```

### `sg_functions.pyc`

#### `<module>.sg_default_activity_by_speed(mySQL, activity_table)`

```sql
sg_functions.sg_default_activity_by_speed
---
.sg_user_hourly_vmt_veh_tech_speed
---
.sg_activity_hourly_vmt_veh_tech_speed
---

        CREATE TABLE 
---
.sg_activity_hourly_vmt_veh_tech_speed
            (PRIMARY KEY (gai, cal_year, vcc, hour, speed_bin))
        SELECT v.gai, v.cal_year, v.vcc, v.hour, v.speed_bin,
            SUM(v.cvmt) AS cvmt, SUM(v.evmt) AS evmt
        FROM 
---
 v
        GROUP BY gai, cal_year, vcc, hour, speed_bin
        HAVING SUM(cvmt + evmt) > 0
        
---
.sg_activity_hourly_vmt_veh_tech
            (PRIMARY KEY (gai, cal_year, vcc, hour))
        SELECT gai, cal_year, vcc, hour, SUM(cvmt) AS cvmt, SUM(evmt) AS evmt
        FROM 
---
.sg_activity_hourly_vmt_veh_tech_speed
        GROUP BY gai, cal_year, vcc, hour
        
---
.sg_user_daily_vmt_veh_tech
---
.sg_activity_daily_vmt_veh_tech
---
.sg_activity_daily_vmt_veh_tech
            (PRIMARY KEY (gai, cal_year, vcc))
        SELECT gai, cal_year, vcc, SUM(cvmt) AS cvmt, SUM(evmt) AS evmt
        FROM 
---

        GROUP BY gai, cal_year, vcc
        HAVING SUM(cvmt + evmt) > 0
        
---
.sg_user_daily_vmt_total
---
.sg_activity_daily_vmt_total
---
.sg_activity_daily_vmt_total
            (PRIMARY KEY (gai, cal_year))
        SELECT gai, cal_year, SUM(cvmt) AS cvmt, SUM(evmt) AS evmt
        FROM 
---

        GROUP BY gai, cal_year
        HAVING SUM(cvmt + evmt) > 0
        
---
```

#### `<module>.sg_adjustment_calculate(mySQL)`

```sql

    Calculate SG scalars using vmt
    
---
sg_functions.sg_adjustment_calculate
---
.sg_user_daily_vmt_total
---
.sg_scalar_daily_vmt_total
---

        CREATE TABLE 
---
.sg_scalar_daily_vmt_total
            (PRIMARY KEY (gai, cal_year))
        SELECT u.area_type, u.area_name, u.gai, u.subarea, u.cal_year,
            IF(d.cvmt + d.evmt > 0, u.new_total_vmt / (d.cvmt + d.evmt), 0) AS scalar
        FROM 
---
.sg_user_daily_vmt_total u
        INNER JOIN 
---
.sg_activity_daily_vmt_total d
            USING (gai, cal_year)
        
---
.sg_user_daily_vmt_veh_tech
---
.sg_scalar_daily_vmt_veh_tech
---
.sg_scalar_daily_vmt_veh_tech
            (PRIMARY KEY (gai, cal_year, vcc))
        SELECT u.area_type, u.area_name, u.gai, u.subarea, u.cal_year, u.vcc,
            u.ef_veh_tech,
            IF(d.cvmt + d.evmt > 0, u.new_vmt / (d.cvmt + d.evmt), 0) AS scalar
        FROM 
---
.sg_user_daily_vmt_veh_tech u
        INNER JOIN 
---
.sg_activity_daily_vmt_veh_tech d
            USING (gai, cal_year, vcc)
        
---
.sg_user_hourly_vmt_veh_tech_speed
---
.sg_activity_hourly_vmt_veh_tech_speed
---
.sg_scalar_hourly_vmt_veh_tech_speed
---
.sg_scalar_hourly_vmt_veh_tech_speed
            (PRIMARY KEY (vcc, gai, cal_year, hour, speed_bin))
        SELECT u.area_type, u.area_name, u.gai, u.subarea, u.cal_year,
            u.ef_veh_tech, u.vcc, u.hour, u.speed_bin,
            IF(d.cvmt > 0, u.cvmt / d.cvmt, 0) AS c_scalar,
            IF(d.evmt + d.cvmt > 0, (u.evmt + u.cvmt)/(d.evmt + d.cvmt), 0) AS scalar
        FROM 
---
.sg_user_hourly_vmt_veh_tech_speed u
        INNER JOIN 
---
.sg_activity_hourly_vmt_veh_tech_speed d
            USING (gai, cal_year, vcc, hour, speed_bin)
        
---
.sg_user_hourly_vmt_veh_tech
---
.sg_scalar_hourly_vmt_veh_tech
---

            CREATE TABLE 
---
.sg_scalar_hourly_vmt_veh_tech
                (PRIMARY KEY (gai, cal_year, vcc, hour))
            SELECT u.area_type, u.area_name, u.gai, u.subarea, u.cal_year,
                u.ef_veh_tech, u.vcc, u.hour,
                (u.cvmt + u.evmt)/(d.cvmt + d.evmt) AS scalar
            FROM 
---
.sg_user_hourly_vmt_veh_tech u
            INNER JOIN 
---
.sg_activity_hourly_vmt_veh_tech d
                USING (gai, cal_year, vcc, hour)
            
---
```

#### `<module>.sg_copy_emissions(mySQL, emissions_table)`

```sql
sg_functions.sg_copy_emissions
---
cat_id
---
, cat_id 
---
, hour 
---
speed_bin
---
, speed_bin 
---
.sg_emissions_adjusted
---

    CREATE TABLE 
---
.sg_emissions_adjusted
    SELECT cal_year, month, gai, vcc 
---
, process_id
        
---
, pol_id, emission
    FROM 
---
```

#### `<module>.sg_adjust_emissions(mySQL, time_stamp)`

```sql
sg_functions.sg_adjust_emissions
---
.sg_emissions_adjusted
---
speed_bin
---
process_id
---
.tmp_user_all_records
---

    CREATE TABLE 
---
.tmp_user_all_records (
        `gai` INT(11) NOT NULL,
        `cal_year` INT(11) NOT NULL,
        `vcc` INT(11) NOT NULL,
        PRIMARY KEY (gai, cal_year, vcc)
    )
    
---
.sg_user_daily_vmt_veh_tech
---

        REPLACE INTO 
---
.tmp_user_all_records
        SELECT DISTINCT gai, cal_year, vcc
        FROM 
---
.sg_user_daily_vmt_veh_tech
        
---
.sg_user_hourly_vmt_veh_tech_speed
---
.sg_user_hourly_vmt_veh_tech_speed
        
---
.sg_user_daily_vmt_total
---
.tmp_user_all_records
        SELECT DISTINCT gai, cal_year, v.vcc
        FROM 
---
.sg_user_daily_vmt_total t,
            
---
.def_veh_classification_code v
        
---
.sg_user_running_not_by_speed
---
.sg_user_running_not_by_speed
        (PRIMARY KEY (gai, cal_year, vcc))
    SELECT gai, cal_year, vcc
    FROM 
---
.tmp_user_all_records;
    
---

    SELECT process_id FROM 
---
.def_process
    WHERE process_activity IN ('VMT', 'Trips') AND process_id NOT IN (1, 14)
    
---
.sg_scalar_hourly_vmt_veh_tech_speed
---

        DELETE FROM 
---
.sg_scalar_hourly_vmt_veh_tech_speed
        WHERE vcc IN (
            SELECT vcc
            FROM 
---
.def_veh_classification_code
            WHERE vcc NOT IN (
---
) AND
                speed_exclude = 'Y'
        )
        
---
.sg_scalar_hourly_vmt_veh_tech_speed
        WHERE vcc IN (
---
) AND
            gai IN (
---
)
        
---
.tmp_hourly_keys
---

        CREATE TABLE 
---
.tmp_hourly_keys
            (PRIMARY KEY (gai, cal_year, vcc))
        SELECT DISTINCT gai, cal_year, vcc
        FROM 
---
.sg_scalar_hourly_vmt_veh_tech_speed
        
---
.sg_user_running_not_by_speed
        WHERE (gai, cal_year, vcc) IN (
            SELECT gai, cal_year, vcc FROM 
---
.tmp_hourly_keys
        )
        
---

        UPDATE 
---
.sg_emissions_adjusted e
        INNER JOIN 
---
.sg_scalar_hourly_vmt_veh_tech_speed u
            USING (vcc, gai, cal_year, hour, speed_bin)
        SET e.emission = e.emission * u.scalar
        WHERE e.process_id = 14;
        
---
.sg_scalar_hourly_vmt_veh_tech_speed u
            USING (vcc, gai, cal_year, hour, speed_bin)
        SET e.emission = e.emission * u.c_scalar
        WHERE e.process_id = 1
        
---
.sg_scalar_hourly_vmt_veh_tech
---
.sg_scalar_hourly_vmt_veh_tech u
            USING (gai, cal_year, vcc, hour)
        SET e.emission = e.emission * u.scalar
        WHERE process_id IN (
---
.sg_scalar_daily_vmt_veh_tech
---

            DELETE FROM 
---
.sg_scalar_daily_vmt_veh_tech
            WHERE (gai, cal_year, vcc) IN (
                SELECT s.gai, s.cal_year, s.vcc
                FROM 
---
.sg_scalar_hourly_vmt_veh_tech s
            )
            
---
.sg_scalar_daily_vmt_veh_tech u
            USING (gai, cal_year, vcc)
        SET e.emission = e.emission * u.scalar
        WHERE process_id IN (
---

            UPDATE 
---
.sg_emissions_adjusted e
            INNER JOIN 
---
.sg_scalar_hourly_vmt_veh_tech u
                USING (vcc, gai, cal_year, hour)
            INNER JOIN 
---
.sg_user_running_not_by_speed spd
                USING (vcc, gai, cal_year)
            SET e.emission = e.emission * u.scalar
            WHERE
                process_id IN (1, 14)
            
---
.sg_scalar_daily_vmt_veh_tech u
            USING (vcc, gai, cal_year)
        INNER JOIN 
---
.sg_user_running_not_by_speed spd
            USING (vcc, gai, cal_year)
        SET e.emission = e.emission * u.scalar
        WHERE
            process_id IN (1, 14)
        
---
.sg_scalar_daily_vmt_total
---
.sg_scalar_daily_vmt_total
            WHERE (gai, cal_year) IN (
                SELECT gai, cal_year
                FROM 
---
.sg_scalar_hourly_vmt_veh_tech
            )
            
---
.sg_scalar_daily_vmt_veh tech
---
.sg_scalar_daily_vmt_veh tech s
            )
            
---
.sg_scalar_daily_vmt_total u
            USING (gai, cal_year)
        SET e.emission = e.emission * u.scalar
        WHERE process_id IN (
---
.sg_scalar_daily_vmt_total u
            USING (gai, cal_year)
        INNER JOIN 
---

    RENAME TABLE
       
---
.sg_emissions_adjusted TO 
---
.emissions_sg_
---
```

#### `<module>.sg_daily_total_to_veh_tech(mySQL, area_agg_level, vmt_source)`

```sql
sg_functions.sg_daily_total_to_veh_tech
---
aggregated
---
a.gai, 
---
.tmp_gai_cal_year_totals
---

    CREATE TABLE 
---
.tmp_gai_cal_year_totals
       (PRIMARY KEY (
---
 cal_year))
    SELECT a.area_name, a.area_type, 
---
 cal_year, SUM(cvmt) AS cvmt, SUM(evmt) AS evmt
    FROM 
---
 d
    INNER JOIN 
---
.sg_user_areas a USING (gai)
    GROUP BY a.area_name, a.area_type, 
---
 cal_year
    HAVING SUM(cvmt + evmt) > 0
    
---
.tmp_gai_cal_year_vcc
---
.tmp_gai_cal_year_vcc
       (PRIMARY KEY (
---
 cal_year, vcc))
    SELECT a.area_name, a.area_type, 
---
 cal_year, d.vcc,
        SUM(cvmt) AS cvmt, SUM(evmt) AS evmt
    FROM 
---
 cal_year, d.vcc
    HAVING SUM(cvmt + evmt) > 0
    
---
.sg_activity_vcc_fractions
---
.sg_activity_vcc_fractions
    SELECT v.gai, v.cal_year, v.vcc,
        (v.cvmt + v.evmt) / (d.cvmt + d.evmt) AS fraction
    FROM 
---
.tmp_gai_cal_year_vcc v
    INNER JOIN 
---
.tmp_gai_cal_year_totals d
        USING (gai, cal_year)
    
---
.sg_user_daily_vmt_veh_tech
---

        CREATE TABLE 
---
.sg_user_daily_vmt_veh_tech
        SELECT a.area_type, a.area_name, 
---
 a.subarea, a.cal_year,
            vcc.emfac_current AS ef_veh_tech, frc.vcc,
            a.new_total_vmt * frc.fraction AS new_vmt
        FROM 
---
.sg_user_daily_vmt_total a,
            
---
.sg_activity_vcc_fractions frc,
            
---
.def_veh_classification_code vcc
        WHERE a.gai = frc.gai AND
            a.cal_year = frc.cal_year AND
            frc.vcc = vcc.vcc
        
---

        SELECT u.gai, u.cal_year
        FROM 
---
.sg_user_daily_vmt_veh_tech u, 
---
 v
        WHERE u.gai = v.gai AND u.cal_year = v.cal_year
        
---
.tmp_daily_vmt_ef
---

            CREATE TABLE 
---
.tmp_daily_vmt_ef
            SELECT a.area_type, a.area_name, 
---
 a.subarea, a.cal_year,
                vcc.emfac_current AS ef_veh_tech, frc.vcc,
                a.new_total_vmt * frc.fraction AS new_vmt
            FROM 
---
.sg_user_daily_vmt_total a,
                
---
.sg_activity_vcc_fractions as frc,
                
---
.def_veh_classification_code vcc
            WHERE a.gai = frc.gai AND
                a.cal_year = frc.cal_year AND
                frc.vcc = vcc.vcc
            
---

            INSERT INTO 
---
.sg_user_daily_vmt_veh_tech
            SELECT * FROM 
---
.tmp_daily_vmt_ef;
            
---
```

#### `<module>.sg_create_hourly_vmt_speed(mySQL, area_agg_level, vmt_table)`

```sql
sg_functions.sg_create_hourly_vmt_speed
---
.sg_user_daily_vmt_total
---
.sg_user_hourly_fraction_veh_tech_speed
---
.tmp_daily_vcc_vmt
---

    CREATE TABLE 
---
.tmp_daily_vcc_vmt
        (PRIMARY KEY (gai, cal_year, vcc))
    SELECT gai, cal_year, vcc, SUM(cvmt) AS cvmt, SUM(evmt) AS evmt
    FROM 
---

    GROUP BY gai, cal_year, vcc
    
---
.tmp_hourly_vcc_vmt
---
.tmp_hourly_vcc_vmt
        (PRIMARY KEY (gai, cal_year, vcc, hour))
    SELECT gai, cal_year, vcc, hour, SUM(cvmt) AS cvmt, SUM(evmt) AS evmt
    FROM 
---

    GROUP BY gai, cal_year, vcc, hour
    HAVING SUM(cvmt + evmt) > 0
    
---
.tmp_hourly_vcc_fraction
---
.tmp_hourly_vcc_fraction
        (PRIMARY KEY (gai, cal_year, vcc, hour))
    SELECT h.gai, h.cal_year, h.hour, h.vcc,
        h.cvmt/(d.cvmt + d.evmt) AS c_fraction,
        h.evmt/(d.cvmt + d.evmt) AS e_fraction
    FROM 
---
.tmp_daily_vcc_vmt d, 
---
.tmp_hourly_vcc_vmt h
    WHERE d.gai = h.gai AND d.cal_year = h.cal_year AND d.vcc = h.vcc;
    
---
.sg_user_hourly_vmt_veh_tech
---
.sg_user_hourly_vmt_veh_tech
    SELECT d.area_type, d.area_name, d.gai, d.subarea, d.cal_year,
        d.ef_veh_tech, d.vcc, h.hour,
        d.new_vmt * h.c_fraction AS cvmt,
        d.new_vmt * h.e_fraction AS evmt
    FROM 
---
.sg_user_daily_vmt_veh_tech d,
        
---
.tmp_hourly_vcc_fraction h
    WHERE d.gai = h.gai AND d.cal_year = h.cal_year AND d.vcc = h.vcc;
    
---
.tmp_vcc_evmt_scalar
---
.tmp_vcc_evmt_scalar
    SELECT u.vcc, new_vmt / (cvmt + evmt) AS evmt_scalar
    FROM 
---
.sg_user_daily_vmt_veh_tech u,
        
---
.tmp_daily_vcc_vmt a
    WHERE u.gai = a. gai AND u.cal_year = a.cal_year AND u.vcc = a.vcc AND
        a.evmt > 0
    
---
.sg_user_hourly_vmt_veh_tech_speed
---
.sg_user_hourly_vmt_veh_tech_speed
    SELECT d.area_type, d.area_name, d.gai, d.subarea, d.cal_year,
        d.ef_veh_tech, d.vcc, d.hour, s.speed_bin,
        d.cvmt * s.fraction AS cvmt,
        CAST(0 AS DOUBLE) AS evmt
    FROM 
---
.sg_user_hourly_vmt_veh_tech d,
        
---
.sg_user_hourly_fraction_veh_tech_speed s
    WHERE d.gai = s.gai AND d.cal_year = s.cal_year AND d.vcc = s.vcc AND
        d.hour = s.hour;
    
---

    UPDATE 
---
.sg_user_hourly_vmt_veh_tech_speed s
    INNER JOIN 
---
 vm
        USING (gai, cal_year, vcc, hour, speed_bin)
    INNER JOIN 
---
.tmp_vcc_evmt_scalar es
        USING (vcc)
    SET s.evmt = vm.evmt * es.evmt_scalar;
    
---
```

#### `<module>.sg_drop_unneeded_tables(mySQL, vmt_source)`

```sql
sg_functions.sg_drop_unneeded_tables
---
.vmt_gai_cal_year
---

    CREATE TABLE 
---
.vmt_gai_cal_year
    SELECT gai, cal_year
    FROM 
---

    GROUP BY gai, cal_year;
    
---
```

### `speciation_og_pm.pyc`

#### `<module>.speciation(mySQL, pollutant_id_list, calyr, myScen, pl)`

```sql
speciation_og_pm.speciation
---
a.pid, a.speed_time, 
---
a.hour, 
---
a.speed_bin, 
---
.emission_rate_hc_temp
---

            CREATE TABLE 
---
.emission_rate_hc_temp
                (INDEX (veh_class_ID, model_year, process_id)) AS
            SELECT * FROM 
---
.emission_rate_temp
            WHERE pol_id = 1;
            
---
cal_year
---
process_id
---
fuel_id
---
.cat_ncat_split
---
.cat_ncat_split
                (PRIMARY KEY (veh_class_id, model_year, cat_id)) AS
            SELECT a.veh_class_id, b.model_year, c.cat_id, CAST(1 AS DOUBLE) AS split
            FROM 
---
.def_veh_class_ldv a,
                 
---
.def_model_year b,
                 
---
.def_cat_ncat c
            WHERE c.cat_id IN (1, 2);
            
---

            UPDATE 
---
.cat_ncat_split a
            SET a.split = 0
            WHERE a.cat_id = 2;
            
---
.cat_ncat_split a
            INNER JOIN 
---
.ncat_split b
            USING (veh_class_id, model_year)
            SET a.split = IF(cat_id = 1, a.split - b.percent_ncat, b.percent_ncat)
            WHERE b.pol_id = 1;
            
---
.hc_exh_gas_speciation
---
.hc_exh_gas_speciation
                (PRIMARY KEY (veh_class_id, model_year, process_id, pol_id, cal_year)) AS
            SELECT a.cal_year, b.veh_class_id, b.model_year, a.process_id,
                a.pol_id, SUM(a.factor * b.split) AS factor
            FROM 
---
.hc_exh_gas_spec a
            INNER JOIN 
---
.cat_ncat_split b USING (cat_id)
            WHERE cal_year = 
---

            GROUP BY a.cal_year, b.veh_class_id, b.model_year, a.process_id, a.pol_id;
            
---

            INSERT INTO 
---
.emission_rate_temp
            SELECT a.cal_year, a.month, a.gai, a.veh_class_id, a.fuel_id,
                a.vcc, a.model_year, 
---
 a.process_id, b.pol_id,
                a.er * b.factor AS er
            FROM 
---
.emission_rate_hc_temp a
            INNER JOIN 
---
.hc_exh_gas_speciation b ON
                b.veh_class_id = a.veh_class_id AND
                b.model_year   = a.model_year   AND
                b.process_id   = a.process_id   AND
                b.pol_id <> 11
            WHERE a.fuel_id = 1;
---
 a.process_id, 11 AS pol_id,
                0.15 * POWER(a.er, 0.8644) AS er
            FROM 
---
.emission_rate_hc_temp a
            WHERE a.fuel_ID IN (1, 5) AND process_id IN (1, 2, 3, 4);
            
---
.hc_evap_gas_spec b
                ON a.cal_year = b.cal_year AND
                    CASE
                        WHEN a.process_id IN (101, 104, 107) THEN b.process_id = 12
                        WHEN a.process_id IN (102, 105, 108) THEN b.process_id = 5
                        WHEN a.process_id IN (103, 106, 109) THEN b.process_id = 6
                        ELSE a.process_id = b.process_id
                    END
            WHERE a.fuel_id IN (1, 5);
            
---
.emission_rate_hc_temp a,
                 
---
.hc_exh_dsl_spec b
            WHERE a.fuel_id = 2;
            
---
 a.process_id, 15 AS pol_id,
                0.0612 * POWER(a.er, 0.6973) AS er
            FROM 
---
.emission_rate_temp a
            WHERE a.pol_id = 3 and a.fuel_ID IN (1, 5) AND process_id IN (1, 2, 3, 4);
            
---
.ncat_split b
            USING (veh_class_id, model_year)
            SET a.split = IF(cat_id = 1, a.split - b.percent_ncat, b.percent_ncat)
            WHERE b.pol_id = 6;
            
---
.emission_rate_pm_temp;
---
.emission_rate_pm_temp
                (INDEX idx (veh_class_id, model_year, process_id),
                 INDEX fuel_id (fuel_id)) AS
            SELECT * FROM 
---
.emission_rate_temp
            WHERE pol_id = 6;
            
---
.pm_frac_temp
---
.pm_frac_temp
                (INDEX idx(process_id, cat_id))
            SELECT process_id, IF(cat_ncat = 'CAT', 1, 2) AS cat_id,
                12 AS pol_id, pm10 AS factor
            FROM 
---
.pm_frac
            WHERE cat_ncat IN ('CAT', 'NCAT')
            
---
.pm_frac_temp
            SELECT process_id, IF(cat_ncat = 'CAT', 1, 2) AS cat_id,
                13 AS pol_id, pm2_5 AS factor
            FROM 
---
.pm_gas_speciation
---
.pm_gas_speciation
                (PRIMARY KEY (veh_class_id, model_year, process_id, pol_id)) AS
            SELECT b.veh_class_id, b.model_year, a.process_id, a.pol_id,
                SUM(a.factor * b.split) AS factor
            FROM 
---
.pm_frac_temp a
                INNER JOIN 
---
.cat_ncat_split b USING (cat_id)
            WHERE model_year BETWEEN 
---

            GROUP BY b.veh_class_id, b.model_year, a.process_id, a.pol_id;
            
---
.pm_dsl_speciation
---
.pm_dsl_speciation
                (PRIMARY KEY (process_id, pol_id)) AS
            SELECT process_id, 12 AS pol_id, pm10 AS factor
            FROM 
---
.pm_frac
            WHERE cat_ncat = 'DSL';
            
---
.pm_dsl_speciation
            SELECT process_id, 13 AS pol_id, pm2_5 AS factor
            FROM 
---
.pm_elec_speciation
                (PRIMARY KEY (process_id, pol_id)) AS
            SELECT process_id, 12 AS pol_ID, PM10 AS factor
            FROM 
---
.pm_frac
            WHERE cat_ncat = 'ELEC';
            
---
.pm_elec_speciation
            SELECT process_id, 13 AS pol_ID, PM2_5 AS factor
            FROM 
---
 a.process_id, b.pol_id,
                a.er * b.factor AS ER
            FROM 
---
.emission_rate_pm_temp a
            INNER JOIN 
---
.pm_gas_speciation b
                USING(veh_class_id, model_year, process_id)
            WHERE a.fuel_id = 1;
            
---
.pm_dsl_speciation b
                USING (process_id)
            WHERE a.fuel_id = 2;
            
---
.pm_elec_speciation b
                USING (process_ID)
            WHERE a.fuel_ID = 3;
            
---
```

### `start_cf.pyc`

#### `<module>.start_base_cf(mySQL)`

```sql

    start base correction factors (StartBCF) convert the UC bag one gram-per-mile emission rate
    to cold start (ie., start after an overnight soak) emission rate in grams per trip.

    This function relate base start correction factors and start TCF boundaries
    to exhaust technology group through base start catalyst group and
    soak catalyst group.

    
---
start_cf.start_base_cf
---
%s.tech_group_ex_start_cat
---

        CREATE table 
---
.tech_group_ex_start_cat (INDEX idx(tech_group_id))
        SELECT a.Tech_Group_ID,Fuel_ID,TG_CAT,b.CYCLE,b.BASE_CF_CAT
        FROM 
---
.def_tech_group_ex a
        LEFT JOIN 
---
.start_base_cf_cat_group b
        USING (TG_CAT)
        WHERE ((a.TG_Use_UC_Mode='T' and b.CYCLE='UC')
        OR (a.TG_Use_UC_Mode='F' and b.CYCLE='FTP'))
        AND Fuel_ID = 1;
    
---
%s.tech_group_ex_start_soak_cat
---

        create table 
---
.tech_group_ex_start_soak_cat (INDEX idx(tech_group_id))
        select c.*,d.SOAK_CAT
        from 
---
.tech_group_ex_start_cat c
        left join 
---
.soakcf_cat_group d
        on(d.TG_CAT=c.TG_CAT)
    
---
%s.computed_start_base_cf
---

        CREATE TABLE 
---
.computed_start_base_cf (INDEX (Tech_Group_ID, Fuel_ID))
        SELECT a.Tech_Group_ID, a.Fuel_ID, a.Cycle, a.BASE_CF_CAT,
        c.Pol_ID, c.TCF_Bound
        FROM 
---
.tech_group_ex_start_soak_cat as a
        INNER JOIN
            (select s.*, d.Pol_ID from 
---
.startcf_variables as s
            INNER JOIN 
---
.def_pollutant as d
            USING (Pollutant))as c
        USING (BASE_CF_CAT,CYCLE)
    
---
```

#### `<module>.time_off_frac(mySQL)`

```sql

    Normalize the time off fractions so fractions add up t0 1 for each vehicle
    and hour (i.e., period).

    JH: soak time distribution. Time off before starting engines
    
---
start_cf.time_off_frac
---
%s.time_off_freq_sum_by_hour
---

        CREATE TABLE 
---
.time_off_freq_sum_by_hour
            (INDEX (veh_class_id, fuel_id, hour)) AS
        SELECT veh_class_id, fuel_id,hour, SUM(time_off_freq) AS hour_freq
        FROM 
---
.time_off_freq
        GROUP BY veh_class_id, fuel_id, hour
        
---
DELETE FROM 
---
.time_off_freq_sum_by_hour WHERE hour_freq = 0
---
%s.time_off_freq_hour
---
.time_off_freq_hour
            (INDEX (time_off_id, fuel_id)) AS
        SELECT a.veh_class_id, a.fuel_id, a.hour, a.time_off_id, a.time_off,
            time_off_freq / hour_freq AS time_off_freq
        FROM 
---
.time_off_freq a
        INNER JOIN 
---
.time_off_freq_sum_by_hour b
            USING (veh_class_id, fuel_id, hour);
        
---
```

#### `<module>.start_soak_cf(mySQL)`

```sql

    This function create start soak correction factor, which adjust for
    the effect of shorter soak duration. The start soak correction factors are calculated
    as a polynomial of soak duration:

            StartSCF=a_0+a_1*t+a_2*t^2

    and are aggregated across all soak durations for any hour of a day using soak time
    frequency distribution.

    
---
start_cf.start_soak_cf
---
.soak_cfs1
---

        CREATE TABLE 
---
.soak_cfs1
            (INDEX idx(pol_id))
        SELECT a.pol_id, a.soak_cat, a.highlow_id, a.a0, a.a1, a.a2, b.bound
        FROM 
---
.soakcf_coefficients a
        INNER JOIN 
---
.soakcf_bound b
            USING (pollutant, soak_cat)
        
---
.soak_cfs2
---
.soak_cfs2 AS
        SELECT c.pol_id, c.soak_cat, d.time_off_id,
            IF(d.time_off >= 720,
               1,
               c.a0 + c.a1 * d.time_off + c.a2 * d.time_off * d.time_off)
            AS t_off_soak_cf
        FROM 
---
.soak_cfs1 c
        JOIN 
---
.def_time_off d
        WHERE (highlow_id = 1 AND d.time_off <= bound) OR
              (highlow_id = 2 AND d.time_off >  bound)
        
---
time_off_id
---
.computed_soak_cf
---
.computed_soak_cf
        SELECT a.pol_id, a.soak_cat, b.veh_class_id, b.fuel_id, b.hour,
            SUM(a.t_off_soak_cf * b.time_off_freq) AS soak_cf_wghtd
        FROM 
---
.soak_cfs2 a
        INNER JOIN 
---
.time_off_freq_hour b
            ON a.time_off_id = b.time_off_id AND b.fuel_id = 1
        GROUP BY veh_class_id, fuel_id, soak_cat, pol_id, hour;
        
---
.soak_cf_rev2016
---
.soak_cf_rev2016
        SELECT c.tech_group_id, c.pol_id, d.time_off_id, d.time_off,
            IF(d.time_off >= 720,
               1,
               c.a0 + c.a1 * d.time_off + c.a2 * d.time_off * d.time_off)
            AS t_off_soak_cf
        FROM 
---
.soakcf_coefficients_rev_2016 c
        JOIN 
---
.computed_soak_cf_rev2016
---
.computed_soak_cf_rev2016
            (PRIMARY KEY (veh_class_id, tech_group_id, fuel_id, pol_id, hour))
        SELECT a.tech_group_id, a.pol_id, b.veh_class_id, b.fuel_id, b.hour,
            SUM(a.t_off_soak_cf * b.time_off_freq) AS soak_cf_wghtd
        FROM 
---
.soak_cf_rev2016 a
        INNER JOIN 
---
.time_off_freq_hour b
            ON a.time_off_id = b.time_off_id AND b.fuel_id = 1
        GROUP BY tech_group_id, pol_id, b.veh_class_id, b.fuel_id, hour;
        
---
.soak_cf_acc2
---
 CREATE TABLE 
---
.soak_cf_acc2
        SELECT c.tech_group_id, c.pol_id, d.time_off_id, d.time_off,
            IF(d.time_off >= 720,
               1.13502,
               c.a0 + c.a1 * d.time_off + c.a2 * d.time_off * d.time_off)
            AS t_off_soak_cf
        FROM 
---
.soakcf_coefficients_rev_acc2 c
        JOIN 
---
.def_time_off d
        WHERE c.Pol_ID = 1 AND ((highlow_id = 1 AND d.time_off <= bound) OR
            (highlow_id = 2 AND d.time_off >  bound));
        
---
 INSERT INTO 
---
.soak_cf_acc2
        SELECT c.tech_group_id, c.pol_id, d.time_off_id, d.time_off,
            IF(d.time_off >= 424,
              1.06578,
               c.a0 + c.a1 * d.time_off + c.a2 * d.time_off * d.time_off)
            AS t_off_soak_cf
        FROM 
---
.def_time_off d
        WHERE c.Pol_ID = 3 AND ((highlow_id = 1 AND d.time_off <= bound) OR
            (highlow_id = 2 AND d.time_off >  bound));
        
---
.computed_soak_cf_acc2
---
.computed_soak_cf_acc2
            (PRIMARY KEY (veh_class_id, tech_group_id, fuel_id, pol_id, hour))
        SELECT a.tech_group_id, a.pol_id, b.veh_class_id, b.fuel_id, b.hour,
            SUM(a.t_off_soak_cf * b.time_off_freq) AS soak_cf_wghtd
        FROM 
---
.soak_cf_acc2 a
        INNER JOIN 
---
```

#### `<module>.start_soak_cf_emrate(mySQL)`

```sql

    This function create start soak correction factor, which adjust for
    the effect of shorter soak duration. The start soak correction factors are calculated
    as a polynomial of soak duration:

            StartSCF=a_0+a_1*t+a_2*t^2

    and are aggregated across all soak durations for any hour of a day using soak time
    frequency distribution.

    
---
start_cf.start_soak_cf_emrate
---
.soak_cfs1
---

        CREATE TABLE 
---
.soak_cfs1 (INDEX idx(pol_id))
        SELECT a.pol_id, a.soak_cat, a.highlow_id, a.a0, a.a1, a.a2, b.bound
        FROM 
---
.soakcf_coefficients a
        INNER JOIN 
---
.soakcf_bound b
            USING (pollutant, soak_cat)
        
---
.computed_soak_cf
---
.computed_soak_cf AS
        SELECT c.pol_id, c.soak_cat, d.time_off_id, d.time_off,
            IF(d.time_off >= 720,
               1,
               c.a0 + c.a1 * d.time_off + c.a2 * d.time_off * d.time_off)
            AS t_off_soak_cf
        FROM 
---
.soak_cfs1 c
        JOIN 
---
.def_time_off d
        WHERE (highlow_id = 1 AND d.time_off <= bound) OR
              (highlow_id = 2 AND d.time_off >  bound AND d.time_off <= 720)
        
---
.computed_soak_cf_rev2016
---
CREATE TABLE 
---
.computed_soak_cf_rev2016
            (INDEX (tech_group_id, pol_id))
            SELECT c.tech_group_id, c.pol_id, d.time_off_id, d.time_off,
            IF(d.time_off >= 720,
               1,
               c.a0 + c.a1 * d.time_off + c.a2 * d.time_off * d.time_off)
            AS t_off_soak_cf
        FROM 
---
.soakcf_coefficients_rev_2016 c
        JOIN 
---
.def_time_off d
        WHERE (highlow_id = 1 AND d.time_off <= bound) OR
              (highlow_id = 2 AND d.time_off >  bound AND d.time_off <= 720);
        
---
.computed_soak_cf_acc2
---
.computed_soak_cf_acc2
            (INDEX (tech_group_id, pol_id))
            SELECT a.tech_group_id, a.pol_id, b.time_off_id, b.time_off,
            IF(b.time_off >= 720, 1.13502,
            a.a0 + a.a1 * b.time_off + a.a2 * b.time_off * b.time_off) AS t_off_soak_cf
        FROM 
---
.soakcf_coefficients_rev_acc2 a
        INNER JOIN 
---
.def_time_off b
        WHERE a.pol_id = 1 AND ((a.highlow_id = 1 AND b.time_off <= a.bound) OR
              (a.highlow_id = 2 AND b.time_off >  a.bound AND b.time_off <= 720));
        
---
INSERT INTO 
---
.computed_soak_cf_acc2
            SELECT a.tech_group_id, a.pol_id, b.time_off_id, b.time_off,
            IF(b.time_off >= 720, 1.06578,
            a.a0 + a.a1 * b.time_off + a.a2 * b.time_off * b.time_off) AS t_off_soak_cf
        FROM 
---
.def_time_off b
        WHERE a.pol_id = 3 AND ((a.highlow_id = 1 AND b.time_off <= a.bound) OR
              (a.highlow_id = 2 AND b.time_off >  a.bound AND b.time_off <= 720));
        
---
```

#### `<module>.start_tcf_b1(mySQL, ex_tg_frac_fuel)`

```sql

    Start temperature correction factor is a weighted average between the TCF for cold starts
    and the one for warm start. This function create the weight to weight the TCF by mode for
    a specific tech group, vehicle class, pollutant and hour.

    The weights for mode code start is computed as the ratio of
    the sum of fraction of Time_off less than the soak time boundary related with TCF
    and the sum of fraction of time_off in that hour.

    
---
start_cf.start_tcf_b1
---
.ex_techgroups_by_model_year
---
.ex_tg_frac
---

        CREATE TABLE 
---
.ex_tg_frac
        SELECT DISTINCT veh_class_id, model_year, tech_group_id, fuel_id
        FROM 
---

        WHERE fuel_id = 1;
        
---
.start_tcfwt_1
---
.start_tcfwt_1
        SELECT a.fuel_id, a.veh_class_id, a.hour, b.tcf_bound,
            SUM(time_off_freq) AS start_tcf_b1
        FROM 
---
.time_off_freq_hour a
            JOIN (SELECT DISTINCT tcf_bound FROM 
---
.startcf_variables) b
        WHERE a.time_off <= b.tcf_bound
        GROUP BY a.fuel_id, a.veh_class_id, a.hour, b.tcf_bound;
        
---
fuel_id
---
tcf_bound
---
.start_tcfwt_2
---
.start_tcfwt_2
        SELECT a.veh_class_id, b.tech_group_id, b.pol_id, a.hour, a.start_tcf_b1
        FROM 
---
.start_tcfwt_1 a
        INNER JOIN 
---
.computed_start_base_cf b
            USING (fuel_id, tcf_bound);
        
---
tech_group_id
---
veh_class_id
---
.start_tcfwt_final
---
.start_tcfwt_final (INDEX idx(tech_group_iD, hour, pol_id))
        SELECT a.*, b.model_year FROM 
---
.start_tcfwt_2 a
        INNER JOIN 
---
.ex_tg_frac b
            USING (tech_group_id, veh_class_id)
        
---
```

#### `<module>.start_weighted_tcf(mySQL)`

```sql

    This function weights the TCF by mode using the weights computed by start_tcf_b1()
    for start emissions.
    
---
start_cf.start_weighted_tcf
---
%s.computed_start_tcf_cold
---

        CREATE TABLE 
---
.computed_start_tcf_cold
        SELECT a.Tech_Group_ID, a.Pol_ID, b.hour,
        b.Veh_Class_ID, b.Model_Year,
        a.TCF*(1-b.Start_TCF_B1) as weighted_TCF_cold
        from 
---
.computed_tcf a
        INNER JOIN
            (SELECT c.*, d.Use_UC_Mode FROM 
---
.start_tcfwt_final  c
            INNER JOIN 
---
.def_veh_class_ldv d
            USING (Veh_Class_ID)
            WHERE Use_UC_Mode='F') as b
        ON a.mode_id = 1 AND a.tech_group_id = b.tech_group_id AND a.pid = b.hour AND a.pol_id = b.pol_id;
    
---

        INSERT INTO 
---
.def_veh_class_ldv d
            USING (Veh_Class_ID)
            WHERE d.Use_UC_Mode='T') as b
        ON a.mode_id = 4 AND a.tech_group_id = b.tech_group_id AND a.pid = b.hour AND a.pol_id = b.pol_id;
    
---
%s.computed_start_tcf_warm
---
.computed_start_tcf_warm
        SELECT a.Tech_Group_ID, a.Pol_ID, b.hour,
        b.Veh_Class_ID, b.Model_Year,
        a.TCF *b.Start_TCF_B1 as weighted_TCF_warm
        from 
---
.computed_tcf a
        INNER JOIN 
---
.start_tcfwt_final b
        ON a.mode_id = 3 AND a.tech_group_id = b.tech_group_id AND a.pid = b.hour AND a.pol_id = b.pol_id;
    
---
.computed_start_tcf_cold
---
.computed_start_tcf_warm
---
%s.computed_start_tcf
---
.computed_start_tcf
        SELECT a.Tech_Group_ID, a.Veh_Class_ID, a.Model_Year, a.Pol_ID, a.hour,
        (a.weighted_TCF_cold + b.weighted_TCF_warm) Start_TCF
        from 
---
.computed_start_tcf_cold a
        INNER JOIN 
---
.computed_start_tcf_warm b
        USING (tech_group_id, hour, pol_id, veh_class_id, model_year);
    
---
.computed_start_tcf
---
```

### `ui/emission_output_management.pyc`

#### `<module>.EmissionOutputManagement.__init__(self, mySQL, myScen, emission_output_table)`

```sql
.saved_tables
---
Creating 
---

            CREATE TABLE IF NOT EXISTS 
---
 (
                `id` VARCHAR(256) NOT NULL,
                `type` VARCHAR(50) NULL DEFAULT NULL,
                `gai_cal_year_list` TEXT NULL,
                `month` TINYINT(4) NULL DEFAULT NULL,
                `vcc_list` TEXT NULL,
                `cal_year_model_year_list` TEXT NULL,
                `pollutant_id_list` TEXT NULL,
                `agg_list` VARCHAR(256) NULL,
                `controls_im` CHAR(5) NULL DEFAULT NULL,
                `controls_pavley_acc` CHAR(5) NULL DEFAULT NULL,
                `controls_lcfs` CHAR(5) NULL DEFAULT NULL,
                `controls_smartway` CHAR(5) NULL DEFAULT NULL,
                `last_updated` DATETIME NULL DEFAULT NULL,
                PRIMARY KEY (`id`)
            )
        
---
```

#### `<module>.EmissionOutputManagement.get_existing_table(self)`

```sql

        Check if existing saved tables can be used, returns False if not, returns final processed table name if yes
        
---
eom check table :: 
---
SELECT * FROM 
---
 WHERE id = '
---
eom checked controls_im :: 
---
gai_cal_year_list
---
eom checked gai_cal_year_list :: 
---
subset
---
vcc_list
---
model_year
---
agg_list
---
cal_year_model_year_list
---
pollutant_id_list
---
controls_im
---
controls_pavley_acc
---
controls_lcfs
---
controls_smartway
---
eom usable_tables: 
---
eom table_agg_lists: 
---
eom found the exact table: 
---

        cal_year IN (
---
) AND
        gai IN (
---
)
        
---
vcc IN (
---
model_year IN (%s)
---
pol_id IN (
---
Generating 
---
 from a saved table: 
---
CREATE TABLE 
---

        SELECT cal_year, month, gai, 
---
, pol_id, SUM(emission) AS Emission
        FROM 
---

        WHERE 
---

        GROUP BY cal_year, month, gai, 
---
, pol_id
        HAVING SUM(emission) > 0
        
---
```

### `ui/run.pyc`

#### `<module>.ThreadedTaskRunEmfac._run_emission_rates(self)`

```sql
run.ThreadedTaskRunEmfac._run_emission_rates
---
Starting ...
---
.pl_activity
---
.pl_emissions
---
Generated vehicle activity
---
Activity done in %s seconds
---
Generated Light Duty emission rates
---
Generated Heavy Duty emission rates
---
_uncorrected
---

                        CREATE TABLE 
---

                        LIKE 
---
.er_emission;
                    
---

                    DELETE FROM 
---

                    WHERE gai = 
---

                    
---

                INSERT INTO 
---

                SELECT * FROM 
---
.er_emission
                WHERE process_id IN (
---
)
                ON DUPLICATE KEY UPDATE emission = 
---
.emission + VALUES(emission);
                
---

                SELECT a.* FROM 
---
.er_emission a
                JOIN 
---
.def_veh_classification_code
                USING (vcc)
                WHERE process_id = 3 AND light_heavy = "Heavy Duty";
                
---
_uncorrected
                SELECT * FROM 
---
.er_emission
                WHERE process_id = 1;
                
---
_uncorrected
                SELECT a.* FROM 
---
.def_veh_classification_code
                USING (vcc)
                WHERE process_id = 3 AND light_heavy = "Light Duty";
                
---
--no-data
---

                        DELETE FROM 
---

                        WHERE gai = 
---

                        
---
--no-create-info
---
Generating with preprocessed data
---
Preprocessed activity table not found: 
---
Preprocessed emission table not found: 
---
calc_rates_emrate.get_temp_rhum() in 
---
 seconds
---
AND vcc IN (
---
AND model_year IN (
---
.er_emission
---

            CREATE TABLE 
---
.er_emission
                (KEY (vcc, gai, model_year, pid, speed_time, process_id, pol_id))
            SELECT cal_year, month, gai, vcc, model_year, pid, speed_time,
                process_id, pol_id, emission
            FROM 
---

            WHERE gai = 
---
 AND process_id != 14
            
---
(SELECT pid FROM 
---
.run_temp_rhum) pids
---
AND speed_time IN (
---

            INSERT INTO 
---
.er_emission
            SELECT cal_year, month, gai, vcc, model_year, pid, speed_time,
                process_id, pol_id, emission
            FROM 
---
 AND process_id = 14 
---

            
---
.er_emission_dependent
                (INDEX (process_id))
            SELECT cal_year, month, gai, vcc, model_year, pids.pid, speed_time,
                process_id, pol_id, emission
            FROM 
---
_uncorrected
            INNER JOIN 
---
 AND process_id = 1 
---
.er_emission_dependent
            SELECT cal_year, month, gai, vcc, model_year, pids.temperature, speed_time,
                process_id, pol_id, emission
            FROM 
---
_uncorrected
            INNER JOIN (SELECT DISTINCT temperature FROM 
---
.run_temp_rhum) pids
            WHERE gai = 
---
 AND process_id = 3
                
---

                UPDATE 
---
.er_emission_dependent AS a
                INNER JOIN 
---
_pl.pol_id_parent c USING (pol_id)
                INNER JOIN 
---
_pl.computed_accf_web_
---
 b
                    ON (b.pid = a.pid AND
                        b.model_year = a.model_year AND
                        b.vcc = a.vcc AND
                        b.pol_id = c.pol_id_parent)
                SET emission = emission * b.accf
                WHERE process_id = 1
                
---
.er_emission_dependent a
                INNER JOIN 
---
_pl.computed_rhcf_web AS b
                ON (b.pid = a.pid AND b.vcc = a.vcc AND b.pol_id = c.pol_id_parent)
                SET a.emission = a.emission * b.rhcf
                WHERE a.process_id = 1;
---
_pl.master_pid d USING (pid)
                INNER JOIN 
---
_pl.computed_tcf_runex_web b
                    ON (b.temperature = d.temperature AND
                        b.vcc = a.vcc AND
                        b.pol_id = c.pol_id_parent AND
                        b.model_year = a.model_year)
                SET emission = emission * tcf
                WHERE a.process_id = 1;
---
_pl.computed_tcf_startex_web b
                    ON (b.temperature = a.pid AND
                        b.vcc = a.vcc AND
                        b.pol_id = c.pol_id_parent  AND
                        b.model_year = a.model_year AND
                        b.time_off = a.speed_time)
                SET emission = emission * tcf
                WHERE a.process_id = 3;
---
generated 
---
.er_emission from 
---
Aggregation done in 
---

                RENAME TABLE 
---
.activity_agg
                          TO 
---

                
---
.activity_agg
                        
---

                    INSERT INTO 
---

                    SELECT * FROM 
---
.activity_agg
                    
---
PL Preprocessing Done for Cal Year 
---
 - GAI 
---
emission_rates
---

            RENAME TABLE 
---
.final_emission_rate
            TO 
---
Generated outputs
---
RENAME TABLE 
---

                              TO 
---
Generated report
---
CSV generated in %s seconds
---
```

#### `<module>.ThreadedTaskRunEmfac._run_emissions(self)`

```sql
emissions
---
Running for SG SB375 org :: 
---
Running for SG SB375 new :: 
---
Starting ...
---
Check with eom :: 
---
No proper data from eom :: 
---
, run emission module and do not use preprocessed activity
---
Preprocessed data doesn't exist!
---
Generating activities
---
Generated vehicle activity
---
Saving emissions into eom... 
---
Using 
---
 derived from eom
---
run_mpo
---

                SELECT process_id FROM 
---
.def_process
                WHERE process_activity IN ('VMT', 'Trips')
                
---

            UPDATE 
---
 a
            JOIN 
---
.mpo_ratios b
                ON b.cyr = a.cal_year AND b.gai = a.gai AND b.vcc = a.vcc
            SET emission = emission * ratio
            WHERE a.process_id IN (
---
)
            
---
.mpo_ratios b
                ON b.cyr = a.cal_year AND b.gai = a.gai and b.vcc = a.vcc
            SET cvmt = cvmt * ratio, evmt = evmt * ratio
            # 
---
.mpo_ratios b
                ON b.cyr = a.cal_year AND b.gai = a.gai AND b.vcc = a.vcc
            SET trips = trips * ratio
            
---
Default
---
GHG and Fuel
---
--no-data
---
--no-create-info
---
CREATE TABLE 
---
 LIKE 
---
INSERT INTO 
---
 SELECT * FROM 
---
Done preprocessing emissions 
---
RENAME TABLE 
---
Population
---
population
---
process_id, 
---
model_year, 
---
hour, 
---
speed_bin, 
---
cat_id, 
---
WHERE vcc IN (
---
_aggregated
---

                    CREATE TABLE 
---

                    SELECT cal_year, month, gai, vcc, 
---

                        pol_id, SUM(emission) AS emission
                    FROM 
---

                    
---

                    GROUP BY cal_year, month, gai, vcc, 
---
 pol_id;
---
, SUM(h2_cons) AS h2_cons
---

                    SELECT cal_year, gai, vcc, 
---
 SUM(cvmt) AS cvmt,
                        SUM(evmt) AS evmt, SUM(energy_cons) AS energy_cons
---

                    FROM 
---

                    GROUP BY cal_year, gai, vcc, 
---
 SUM(trips) AS trips
                    FROM 
---

                        SUM(population) AS population
                    FROM 
---
Generated emissions
---
Generated SG emissions
---
Generating Outputs...
---
Outputs generated in 
---
.emissions_default_
---
Generated report
---
```

#### `<module>.ThreadedTaskRunEmfac._run_sg(self, mySQL, default_emissions_table, vmt_table, pop_table, trips_table)`

```sql

        Insert SG entry function here
        The function needs to return the final sg table name in the format: emissions_sg_timestamp
        
---
run.ThreadedTaskRunEmfac._run_sg
---
Processing SG starts ...
---
.activity_summary_
---

        CREATE TABLE 
---

        SELECT * FROM 
---
.activity_summary
        
---
.activity_summary_sg_
---
.activity_summary_sg
        
---

        ALTER TABLE 
---
.population_sg
        RENAME TO 
---
.population_sg_
---

        
---
.trips_sg
        RENAME TO 
---
.trips_sg_
---
.vmt_sg
        RENAME TO 
---
.vmt_sg_
---
Processing SG done in 
---
 minutes
---
.emissions_sg_
---
```

#### `<module>.ThreadedTaskRunEmfac._generate_reports(self, mySQL, emissions_table, sg_mode)`

```sql
run.ThreadedTaskRunEmfac._generate_reports
---
.activity_summary_pir
---

            CREATE TABLE 
---
.activity_summary_pir AS
            SELECT cal_year, gai, vcc, SUM(cvmt) AS cvmt, SUM(evmt) AS evmt,
                SUM(population) AS population, SUM(trips) AS trips
            FROM 
---
.activity_summary_sg
            GROUP BY cal_year, gai, vcc
            
---

            UPDATE 
---
.activity_summary_pir
                SET population = 0
            WHERE population IS NULL
            
---
Planning Inventory
---
Saving emissions output for Planning Inventory Report...
---

                    CREATE TABLE 
---

                        LIKE 
---

                    
---

                INSERT INTO 
---

                SELECT * FROM 
---

                
---
.activity_summary_pir
                        LIKE 
---
.activity_summary_pir
                    
---
.activity_summary_pir
                SELECT * FROM 
---
.activity_summary_pir
                
---
.ctf_activity_eic_pr
---
.ctf_activity_pr
---
Generating Planning Inventory Report...
---
_planning_
---
_sb375_
---
.sg_report_emissions
---
SB375 generated
---
```

#### `<module>.ThreadedTaskRunEmfac.split_bev_fcev_emissions(self, final_ei_table)`

```sql
split elec emissions between bev and fcev by model year
---
.bev_emission
---

            CREATE TABLE 
---
.bev_emission
            LIKE 
---

            INSERT INTO 
---
.bev_emission
            SELECT *
            FROM  
---

            WHERE MOD(vcc DIV 1000, 10) = 3 and emission > 0 and model_year >= 2024
            
---

            DELETE FROM  
---
.fcev_emission
---
.fcev_emission
            LIKE 
---
.fcev_emission
            SELECT *
            FROM  
---
.bev_emission
            
---

            UPDATE 
---
.fcev_emission
            SET vcc = vcc + 3000
            
---
.bev_emission act
            INNER JOIN 
---
.bev_fcev_split fac
                ON act.vcc = fac.vcc_bev_reference AND
                   act.model_year BETWEEN fac.my_range_start AND fac.my_range_end
            SET act.emission = act.emission * (1 - fac.fcev_frac)
            
---
.fcev_emission act
            INNER JOIN 
---
.bev_fcev_split fac
                ON act.vcc = fac.vcc AND
                   act.model_year BETWEEN fac.my_range_start AND fac.my_range_end
            SET act.emission = act.emission  * fac.fcev_frac
            
---

            SELECT *
            FROM 
---
.bev_emission bev
            WHERE bev.emission > 0
            
---
.fcev_emission fcev
            WHERE fcev.emission > 0
            
---
```

#### `<module>.ThreadedTaskRunEmfac.drop_model_year(self, final_ei_table)`

```sql
drop model_year from `final_ei_table`; used for SG preprocessing
        final emission outputs as model_year not needed in preprocessed table
---
model_year
---
RENAME TABLE 
---

        SET TRANSACTION ISOLATION LEVEL READ UNCOMMITTED;
        START TRANSACTION;

        CREATE TABLE 
---

            (PRIMARY KEY (cal_year, gai, 
---
, pol_id))
        SELECT 
---
, SUM(emission) AS emission
        FROM 
---
_old
        GROUP BY cal_year, month, gai, 
---
, pol_id;

        COMMIT;
        
---
```

