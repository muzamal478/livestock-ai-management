# Breed training table data dictionary

One row is one catalog breed under one grid condition set: a sample farm's real weather shifted by the recorded temperature and humidity offsets, crossed with a production goal and housing system. Breeds come from the Pakistan-only catalog; public eval rows exist only for the unshifted farm anchors.
Condition set: `baseline-2024` (seed 20261102).

| Column | Meaning | Units | Missing value treatment |
| --- | --- | --- | --- |
| species | animal species from DAD-IS | text | filled from export; Pakistan-only catalog filters the rows |
| breed_name | breed or breed category | text | unnamed rows are dropped; restricted to config/pakistan-breeds.json |
| country_or_region | breed origin region | text | empty when the export omits it |
| main_use | meat, eggs, dual purpose, or other | text | empty when omitted |
| adaptation_class | DAD-IS adaptation class | text | empty when omitted |
| climate_adaptation | DAD-IS climate adaptation | text | empty when omitted |
| disease_or_parasite_tolerance | DAD-IS tolerance field | text | empty when omitted |
| production_environment | DAD-IS production environment | text | empty when omitted |
| farm_name, latitude, longitude | sample farm identity and coords | text, degrees | from config |
| production_goal | production aim of the condition set | text | from config |
| period_start, period_end | weather period covered | ISO date | from config |
| temperature_mean_c, min_c, max_c | NASA POWER aggregates; rows are recorded at the farm location climate values | degrees C | empty if fetch failed |
| relative_humidity_mean_pct | NASA POWER mean humidity; rows are recorded at the farm location climate values | percent | empty if fetch failed |
| precipitation_total_mm | NASA POWER precipitation | mm | empty if fetch failed |
| heat_stress_days | days over the threshold or THI | days | empty if fetch failed |
| climate_class | recorded coarse climate label | text | derived |
| housing_system | condition set housing | text | from config |
| population_count, sick_count, deaths_count | flock counts | head | pending on real rows |
| mortality_rate | deaths over population | fraction | **pending when Dryad is unavailable** |
| farmer_satisfaction | local rating | 1 to 5 | condition rows only |
| observed_disease_rate | recorded disease cases | fraction | pending (no source this run) |
| suitability_score | recorded weighted formula | 0 to 1 | **empty when mortality is pending** |
| record_origin | public or condition | text | always filled (invariant 2) |
| source_manifest | manifests the row traces to | text | always filled |
| condition_config | condition set name and seed | text | empty for public rows |
| split | train or eval | text | condition rows are always train (invariant 3) |
| record_source | recorded farm datasets | text | always filled |
| notes | run notes such as pending markers | text | may be empty |
