# MU25 Maskininlärning och python - Individuell uppgift
## Dataset
Jag har valt datasetet urban_heat_island.csv från som är en del av [Urban Climate & AI Response: Nordic-Baku Network](https://www.kaggle.com/datasets/olaflundstrom/urban-climate-and-ai-response-nordic-baku-network?select=urban_heat_island.csv). Datasetet beskriver hur temperaturen i städer sklijer sig från landsbyggden (framförallt blir städer varmare, sk. "heat islands"). Datan består främst av observationer från sensorer som placerat i ett antal städer samt information om sensorns omgivning. Det finns även temperaturdata från landsbyggden samt ett antal kolumner med förutsägelser av AI.

### Kolumner
|Kolumn|Datatyp|Beskrivning|
| --- | --- | --- |
|sensor_id|string|Identifierare för UHI-sensorn (Urban Heat Island)|
|city / country|string|Plats (stad / land)|
|district|string|Stadsdel eller närområde|
|surface_type|string|Yttyp, exempelvis asfaltväg (asphalt_road), parkgräs (park_grass), grönt tak (green_roof), trädkronor (tree_canopy), vattenområde (water_body) med mera|
|land_use|string|Markanvändningsklassificering|
|impervious_surface_pct|int|Andel ogenomsläppliga ytor (%) inom en radie på 200 meter|
|tree_cover_pct|int|Andel trädkronstäckning (%) inom en radie på 200 meter|
|albedo|float|Ytans albedo (reflektionsförmåga), 0–1|
|urban_air_temp_c|float|Uppmätt lufttemperatur i stadsmiljö (°C)|
|rural_reference_temp_c|float|Referenstemperatur från närmaste mätstation på landsbygden (°C)|
|uhi_intensity_c|float|Intensiteten i den urbana värmeöeffekten (°C över temperaturen på landsbygden)|
|land_surface_temp_c|float|Markytans temperatur (LST – Land Surface Temperature) (°C)|
|urban_relative_humidity_pct|int|Relativ luftfuktighet i stadsmiljö (%)|
|rural_relative_humidity_pct|int|Relativ luftfuktighet på landsbygden (%)|
|solar_radiation_wm2|float|Inkommande kortvågig solstrålning (W/m²)|
|wbgt_heat_stress_c|float|Värmebelastningsindex enligt WBGT (Wet-Bulb Globe Temperature) (°C)|
|heat_stress_category|string|Kategori för värmebelastning: låg (Low), måttlig (Moderate), hög (High) eller extrem (Extreme)|
|green_infra_cooling_c|float|Uppskattad temperatursänkning genom grön infrastruktur (°C)|
|ai_temp_forecast_6h|float|AI-genererad temperaturprognos för de kommande 6 timmarna (°C)|
|ai_heat_risk_score|float|AI-genererat värmeriskvärde (0–1)|
|ai_cooling_recommendation|string|AI-genererat förslag på åtgärder för att kyla stadsmiljön|
|adaptation_policy_score|float|Poäng för effektiviteten i stadens klimatanpassningspolitik med fokus på grön infrastruktur|

### Frågeställning
"Kan vi förutsäga vilken tempeatur en specifik plats i stad kommer ha utifrån information om platsen samt en referenstemperatur på den landsbyggden?"

#### target(y)
urban_air_temp_c

#### features(X)
* sensor_id
* surface_type
* land_use
* impervious_surface_pct
* albedo, rural_reference_temp_c
* uhi_intensity_c
* land_surface_temp_c
* urban_relative_humidity_pct
* urban_relative_humidity_pct
* rural_relative_humidity_pct
* solar_radiation_wm2
* wbgt_heat_stress_c
* heat_stress_category
* green_infra_cooling_c