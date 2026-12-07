# Documentação do GLEAM 4.3a (lida do próprio servidor SFTP)

## README_GLEAM4.3.pdf

```
GLEAM4.3 Datasets
1. – GENERAL
The Global Land Evaporation Amsterdam Model1,2 (GLEAM) is a set of algorithms
that separately estimate the different components of terrestrial evaporation (i.e.
'evapotranspiration') based on satellite observations: transpiration (Et), interception
loss  (Ei),  bare-soil  evaporation  (Eb),  snow  sublimation  (Es)  and  open-water
evaporation (Ew). Intermediate outputs of the model include potential evaporation
(Ep), root-zone soil moisture (SMrz), surface soil moisture (SMs), evaporative stress
(S), and surface sensible heat flux (H). The rationale of the method is to maximize
the recovery of information about evaporation contained in the available data stack
of climatic and environmental observations from space. 
Penman's equation calculates  Ep based on observations of surface net radiation,
near-surface air temperature, wind speed, vegetation height, and vapour pressure
deficit3.  Potential  evaporation  estimates  are  converted  into  actual  evaporation
based on a multiplicative, evaporative stress factor S. The derivation of S is based
on microwave vegetation optical depth (used as a proxy for the vegetation water
content), vapour pressure deficit, incoming solar radiation, air temperature, CO2
concentration, wind, leaf area index, fraction of absorbed photosynthetically active
radiation, and root-zone soil moisture estimates4. The latter is calculated using a
multi-layer  running  water  balance  that  describes  the  infiltration  of  observed
precipitation through the vertical soil profile, including a linear reservoir model to
account for plant access to groundwater5. Information on the spatial distribution and
seasonal timing of irrigation is incorporated by combining global irrigation maps
with crop phenology data to explicitly represent irrigation dynamics6. To correct for
random forcing errors and improve the realism of irrigation dynamics, microwave
observations  of  surface  soil  moisture  are  assimilated  into  the  soil  profile.
Interception loss is calculated based on an observation-constrained version of the
van  Dijk-Bruijnzeel  model  of  rainfall  interception  driven  by  precipitation  and
vegetation characteristics7. Estimates of actual evaporation for regions covered by
ice and/or snow are derived using the Penman equation adapted for ice and super-
cooled waters. For a detailed description, the reader is directed to Miralles  et al.
(2025)8.
Compared to  GLEAM v3, GLEAM4.3 includes the following updates:
1. Hybrid learning of evaporative stress from eddy-covariance and sapflow data4
2. Improved representation of interception, including short vegetation7
3. Potential evaporation based on Penman's3 instead of Priestley and Taylor's
equation
4. Explicit consideration of plant access to groundwater5
5. Higher spatial resolution (0.1°) and longer record (1980–2025)

6. Explicit representation of irrigation practices in evaporation and soil moisture
estimates6
Two datasets are being produced using  GLEAM4:  GLEAM4.3a and  GLEAM4.3b.
Both datasets are already available via www.gleam.eu.
2. – DATA CHARACTERISTICS
The two datasets available on this server differ only in their forcing and temporal
coverage:
1. GLEAM4.3a: a global dataset spanning the 46-year period 1980–2025. The
dataset is based on reanalysis radiation and air temperature, a combination
of gauge-based, reanalysis  and satellite-based precipitation,  and satellite-
based vegetation optical depth (see Table 1).
2. GLEAM4.3b: a global dataset spanning the 23-year period 2003–2025. The
dataset is (mostly) driven by satellite data (see Table 1).
Table 1 provides more information on the forcing variables used to produce these
datasets. All GLEAM4 datasets are provided on a 0.1° x 0.1° latitude–longitude grid
and with a daily temporal resolution.
Table 1: Overview of forcing datasets.
Variable GLEAM4.2a GLEAM4.2b
Net radiation MSWX9 CERES10
Shortwave incoming MSWX9 CERES10
Air temperature MSWX9 AIRS11
Precipitation MSWEP12 IMERG12
Wind speed ERA514 ERA514
Vapor pressure deficit MSWX9 AIRS11
Carbon dioxide concentration CAMS15 CAMS15
Snow water equivalent GlobSnow16/NSIDC17 GlobSnow16/NSIDC17
Surface soil moisture ESA CCI18 ESA CCI18
Vegetation optical depth VODCA19 VODCA19
Fraction of absorbed 
photosynthetically active radiation
MOD15A2H20 MOD15A2H20
Leaf area index MOD15A2H20 MOD15A2H20
Vegetation height GEDI/Landsat21 GEDI/Landsat21
Land cover fractions MEaSURES22/
MOD44B23
MEaSURES22/
MOD44B23
Soil properties SoilGrids24 SoilGrids24

3. – FILE ORGANISATION
Datasets are organised in netCDF files. There is one netCDF file per variable and per
year, and they are stored as a 3D array with dimensions n-days x 1800 x 3600
(n-days is the number of days in the corresponding year). Therefore, the first cell
corresponds to the 1st of January of the corresponding year, and it is centered at
latitude 89.95 and longitude –179.95. The following variables are available:
1. E - Actual evaporation [mm/day]
2. Ep - Potential evaporation [mm/day]
3. Ei - Interception loss [mm/day]
4. Eb - Bare-soil evaporation [mm/day]
5. Es - Snow sublimation [mm/day]
6. Et - Transpiration [mm/day]
7. Ew - Open-water evaporation [mm/day]
8. Ec - Surface condensation [mm/day]
9. S - Evaporative stress factor [-]
10.SMrz - Root-zone soil moisture [m3/m3]
11.SMs - Surface soil moisture [m3/m3]
12.H - Sensible heat flux [W/m2]
Note that by definition: E = Et + Eb + Ew + Ei + Es + Ec and S = E/Ep. Missing
values in the files are masked with –999. *Some NaN values can be found in deserts
for both Et and Eb, which will be set to zero in future updates.
Next to the daily data, temporally aggregated files (monthly and yearly) are also
available. There is one netcdf file per variable with the entire record at either
monthly (dimensions n-months x 1800 x 3600), or yearly (dimensions 1 x 1800 x
3600) temporal resolution, date stamps are set to roughly the end (i.e. the end of
the aggregation period) of the month or year, respectively.
4. – DATA POLICY
Datasets are freely available and can be downloaded from this server. Whenever
GLEAM4  datasets  are  used  in  a  scientific  publication,  the  following  references
should be cited:
a. GLEAM:  Miralles,  D.G.,  Holmes,  T.R.H.,  de  Jeu,  R.A.M.,  Gash,  J.H.,
Meesters,  A.G.C.A.,  Dolman,  A.J.  Global  land-surface  evaporation
estimated  from  satellite-based  observations,  Hydrology  and  Earth
System Sciences, 15, 453–469, doi: 10.5194/hess-15-453-2011, 2011.
b. GLEAM4  datasets:  Miralles,  D.G.,  Bonte,  O.,  Koppa,  A.,  Baez-
Villanueva,  O.M.,  Tronquo,  E.,  Zhong,  F.,  Beck,  H.E.,  Hulsman,  P.,
Haghdoost,  S.,  Dorigo,  W.A.  GLEAM4:  global  evaporation  and  soil

moisture  datasets  at  0.1°  resolution  from  1980  to  near  present,
Scientific Data 12, no. 1, 2025.
c. Interception module: Zhong, F., Jiang, S., Dijk, A.I.J.M. van, Ren, L.,
Schellekens,  J.,  Miralles,  D.G.  Revisiting  large-scale  interception
patterns  constrained  by  a  synthesis  of  global  experimental  data,
Hydrology and Earth System Sciences, 26, 5647–5667, 2022.
d. Soil  module:  Hulsman,  P.,  Keune,  J.,  Koppa,  A.,  Schellekens,  J.  &
Miralles, D. G.  Incorporating Plant Access to Groundwater in Existing
Global,  Satellite‐Based  Evaporation  Estimates, Water  Resources
Research, 59, 2023.
e. Stress  module:  Koppa,  A.,  Rains,  D.,  Hulsman,  P.,  Poyatos,  R.,
Miralles, D.G. A deep learning-based hybrid model of global terrestrial
evaporation, Nature Communications, 13, 1912, 2022.
f. Representation of irrigation: Baez-Villanueva, O.M., Crespo-Otero,
A., Modanesi, S., Laluet, P., Vicente-Serrano, S., Schellekens, J., Dari, J.,
Beck,  H.E.,  Dorigo,  W.,  Massari,  C.  and  Corbari,  C.  Incorporating
irrigation effects into high-resolution daily land evaporation estimates
over  the  Iberian  Peninsula.  EGUsphere  [preprint],  under  review  in
Hydrology and Earth System Sciences, 2026.
5. – FINAL REMARKS
The reader is referred to the references above for more detailed information
about the model, and to the FAQ section at www.gleam.eu. Any feedback about the
datasets and/or  website is highly appreciated and can be sent through email to
info@gleam.eu.
6. – REFERENCES
1. Miralles,  D.G.,  Holmes,  T.R.H.,  de  Jeu,  R.A.M.,  Gash,  J.H.,  Meesters,  A.G.C.A.  and
Dolman,  A.J.:  Global  land-surface  evaporation  estimated  from  satellite-based
observations, Hydrology and Earth System Sciences, 15, 453–469, doi: 10.5194/hess-
15-453-2011 (2011a).
2. Miralles, D.G., de Jeu, R.A.M., Gash, J.H., Holmes, T.R.H. and Dolman, A.J.: Magnitude
and variability of land evaporation and its components at the global scale, Hydrology
and Earth System Sciences, 15, 967–981, doi: 10.5194/hess-15-967-2011 (2011b).
3. Penman, H. L. Natural evaporation from open water, bare soil and grass. Proc. Royal
Soc. Lond. Ser. A-Mathematical Phys. Sci. 193, 120–145 (1948).
4. Koppa, A., Rains, D., Hulsman, P., Poyatos, R. & Miralles, D. G. A deep learning-based
hybrid  model  of  global  terrestrial  evaporation.  Nat.  Commun.  13,  1912,
10.1038/s41467-022-29543-7 (2022).
5. Hulsman, P., Keune, J., Koppa, A., Schellekens, J. & Miralles, D. G. Incorporating Plant
Access to  Groundwater  in  Existing  Global,  Satellite‐Based  Evaporation  Estimates,
Water Resources Research, 59 (2023).

6. Baez-Villanueva, O.M., Crespo-Otero, A., Modanesi, S., Laluet, P., Vicente-Serrano, S.,
Schellekens,  J.,  Dari,  J.,  Beck,  H.E.,  Dorigo,  W.,  Massari,  C.  and  Corbari,  C.
Incorporating irrigation effects into high-resolution daily land evaporation estimates
over the Iberian Peninsula. EGUsphere [preprint],  under review in Hydrology and
Earth System Sciences, (2026).
7. Zhong, F., Jiang, S., Dijk, A.I.J.M. van, Ren, L., Schellekens, J., Miralles, D.G. Revisiting
large-scale interception patterns constrained by a synthesis of global experimental
data, Hydrology and Earth System Sciences, 26, 5647–5667 (2022).
8. Miralles, D.G., Bonte, O., Koppa, A., Baez-Villanueva, O.M., Tronquo, E., Zhong, F.,
Beck, H.E., Hulsman, P., Haghdoost, S., Dorigo, W.A. GLEAM4: global evaporation and
soil moisture datasets at 0.1° resolution from 1980 to near present, Scientific Data
12, no. 1, https://doi.org/10.1038/s41597-025-04610-y (2025).
9. Beck, H. E., van Dijk, A. I. J. M., Larraondo, P. R., McVicar, T. R., Pan, M., Dutra, E., &
Miralles,  D.  G..  MSWX:  Global  3-Hourly  0.1°  Bias-Corrected  Meteorological  Data
Including Near-Real-Time Updates and Forecast Ensembles, Bulletin of the American
Meteorological  Society,  103(3),  E710-E732.  Retrieved  from
http://www.gloh2o.org/mswx/ (2022).
10. Wielicki, B.A.:  Clouds  and the  Earth’s  Radiant  Energy System (CERES):  An earth
observing system experiment, Bulletin of the American Meteorological Society, 77,
853–868 (1996).
11. Aumann, H.H., Chahine, M.T., Gautier, C., Goldberg, M.D., Kalnay, E., McMillin, L.M.,
Revercomb, H., Rosenkranz, P.W., Smith,W.L., Staelin, D.H., Strow, L.L., and Susskind,
J.: AIRS/AMSU/HSB on the Aqua mission: design, science objectives, data products,
and processing systems, IEEE Transactions on Geoscience and Remote Sensing, 41,
253–264, doi: 10.1109/TGRS.2002.808356 (2003).
12. Beck, H.E., van Dijk, A.I.J.M., Levizzani, V., Schellekens, J., Miralles, D.G., Martens, B.
and de Roo, A.: MSWEP: 3-hourly 0.25° global gridded precipitation (1979–2015) by
merging gauge, satellite and reanalysis data, Hydrology and Earth System Sciences,
21, 589–615, doi: 10.5194/hess-21-589-2017 (2017).
13. Hou, A. Y. et al. The global precipitation measurement mission. Bull. Am. Meteorol.
Soc. 95, 701–722, 10.1175/bams-d-13-00164.1 (2014).
14. Hersbach, H. et al. The ERA5 global reanalysis. Q. J. Royal Meteorol. Soc. 146, 1999–
2049, 10.1002/qj.3803 (2020).
15. Inness, A. Cams global reanalysis (eac4). copernicus atmosphere monitoring service
(cams) atmosphere data store (ads).305 (2019).
16. Luojus, K., Pulliainen, J., Takala, M., Lemmetyinen, J., Kangwa, M., Smolander, T., and
Derksen, C.: Global snow monitoring for climate research: Algorithm theoretical basis
document (ATBD) - SWE-algorithm, Tech. Rep. Version/Revision 1.0/02 (2013).
17. Armstrong, R., Brodzik, M., Knowles, K., and Savoie, M.: Global Monthly EASE-Grid
Snow  Water  Equivalent  Climatology,  Version  1,  doi:
http://dx.doi.org/10.5067/KJVERY3MIBPS (2005).
18. Dorigo, W.A., Wagner, W., Albergel, C., Albrecht, F., Balsamo, G., Brocca, L., Chung,
D., Ertl, M., Forkel, M., Gruber, A., Haas, E.,Hamer, D. P. Hirschi, M., Ikonen, J., De Jeu,
R. Kidd, R. Lahoz, W., Liu, Y.Y., Miralles, D., Lecomte, P. ESA CCI Soil Moisture for
improved Earth system understanding: State-of-the art and future directions, Remote
Sensing  of  Environment,  185–215,  doi:  https://doi.org/10.1016/j.rse.2017.07.001
(2017).

19. Moesinger, L., Dorigo, W., Jeu, R. D., Schalie, R. V. D., Scanlon, T., Teubner, I., &
Forkel, M. The global long-term microwave vegetation optical depth climate archive
(VODCA). Earth System Science Data, 12(1), 177-196. doi: 10.5194/essd-12-177-2020
(2020).
20. Yan, K. et al. Evaluation of modis lai/fpar product collection 6. part 2: Validation and
intercomparison. Remote. Sens. 8,10.3390/rs8060460 (2016).
21. Potapov, P. et al. Mapping global forest canopy height through integration of gedi and
landsat  data.  Remote.  Sens.  Environ.  253,  112165,  10.1016/j.rse.2020.112165
(2021).
22. Hansen, M., Song, X.P.: Vegetation Continuous Fields (VCF) yearly global 0.05 deg,
NASA  EOSDIS  Land  Processes  DAAC,  doi:  10.5067/MEaSUREs/VCF/VCF5KYR.001
(2018).
23. DiMiceli,  C.,  Carroll,  M.,  Sohlberg,  R.,  Kim,  D.,  Kelly,  M.,  Townshend,  J.  MOD44B
MODIS/Terra Vegetation  Continuous  Fields Yearly L3 Global  250m SIN  Grid  V006
[Data  set].  NASA  EOSDIS  Land  Processes  DAAC.
https://doi.org/10.5067/MODIS/MOD44B.006     (2015).
24. Hengl, T. et al. Soilgrids 250m: Global gridded soil information based on machine
learning. PLOS ONE 12, 1–40,10.1371/journal.pone.0169748 (2017).
```

## Log_file_GLEAM4.3.pdf

```
GLEAM4.3 Datasets Log file
This log file provides an organized summary of the key updates, modifications, and
methodological  refinements  across  sub-versions  of the  Global  Land  Evaporation
Amsterdam Model version 4 (GLEAM4)1. 
The table below highlights specific updates to model processes, parameterizations,
and input datasets, ensuring transparency and traceability for users working with
the  GLEAM4  datasets.  This  detailed  documentation  supports  reproducibility  and
facilitates a clear understanding of changes impacting data quality, scope, and
application potential.
Version Release date Observations
4.1 1st of August, 2024 ----
4.2 14th of January, 2025  Updated aerodynamic component 
adapting the roughness length of 
momentum following Rigden et al., 
(2015)2.
 Removal of potential evaporation 
scaling defined in Eq. 4 of Koppa et 
al. (2022).3
4.2 14th of February, 2025  Masked lakes  in monthly and yearly 
files.
4.2 18th of June, 2025  Year 2024 updated.
4.3 18th of May, 2026  Replaced the deep neural network 
vegetative stress (S) framework with 
an XGBoost implementation.
 Enforced monotonic relationship 
between PAW and S during training.
 Updated the depths of the first and 
second soil layers to 5 cm and 95 cm 
to improve consistency during soil 
moisture data assimilation.
 Represented explicitly irrigation 
practices in evaporation and soil 
moisture estimates⁴.
4.3 22nd of September, 2026  Release of GLEAM4.3b
4.3 1st of December, 2026  Updated the 2024 and 2025 
GLEAM4.3b outputs following the 
reprocessing of net radiation data.
2. – REFERENCES
1. Miralles, D.G., Bonte, O., Koppa, A., Baez-Villanueva, O.M., Tronquo, E., Zhong, F.,
Beck, H.E., Hulsman, P., Haghdoost, S., Dorigo, W.A. GLEAM4: global evaporation and
soil moisture datasets at 0.1° resolution from 1980 to near present, Scientific Data,
12, no. 1, doi:10.1038/s41597-025-04610-y, (2025).
2. Rigden, Angela J., and Guido D. Salvucci. Evapotranspiration based on equilibrated
relative humidity (ETRHEQ): Evaluation over the continental US. Water Resources
Research 51, no. 4, doi:10.1002/2014WR016072, (2015).
3. Koppa, Akash, Dominik Rains, Petra Hulsman, Rafael Poyatos, and Diego G. Miralles.
A  deep  learning-based  hybrid  model  of  global  terrestrial  evaporation.  Nature
communications 13, no. 1, doi:10.1038/s41467-022-29543-7, (2022).
4. Baez-Villanueva, O.M., Crespo-Otero, A., Modanesi, S., Laluet, P., Vicente-Serrano, S.,
Schellekens, J., Dari, J., Beck, H.E., Dorigo, W., Massari, C. Corbari, C., Massant, J.,
Delbare, K., Bonte, O., Boone, A., Miralles, D. G. Incorporating irrigation effects into
high-resolution  daily  land  evaporation  estimates  over  the  Iberian  Peninsula.
EGUsphere [preprint], under review in Hydrology and Earth System Sciences, (2026).
```

## Atributos dos arquivos anuais de 2020 (variável, unidade, nome longo, dimensões)

- **E** → `E` {'standard_name': 'Actual evaporation', 'long_name': 'Actual evaporation from GLEAM 4.3a', 'units': 'mm.year-1'} dims {'time': 1, 'lat': 1800, 'lon': 3600}
  - atributos globais: {'Dataset': 'Global Land Evaporation Amsterdam Model', 'Version': '4.3a', 'Authors': 'Hydro-Climate Extremes Lab (H-CEL)', 'Institution': 'Ghent University', 'Contact': 'info@gleam.eu', 'Reference1': 'Miralles, D.G. et al. 2025: global land evaporation and soil moisture dataset at 0.1° resolution from 1980 to near present, Scientific Data, 12, 416, doi: 10.1038/s41597-025-04610-y', 'Reference2': 'Miralles, D.G. et al. 2011: Global land-surface evaporation estimated from satellite-based observations, Hydrology and Earth System Sciences, 15, 453-469, doi: 10.5194/hess-15-453-2011'}
- **Eb** → `Eb` {'standard_name': 'Bare soil evaporation', 'long_name': 'Bare soil evaporation from GLEAM 4.3a', 'units': 'mm.year-1'} dims {'time': 1, 'lat': 1800, 'lon': 3600}
  - atributos globais: {'Dataset': 'Global Land Evaporation Amsterdam Model', 'Version': '4.3a', 'Authors': 'Hydro-Climate Extremes Lab (H-CEL)', 'Institution': 'Ghent University', 'Contact': 'info@gleam.eu', 'Reference1': 'Miralles, D.G. et al. 2025: global land evaporation and soil moisture dataset at 0.1° resolution from 1980 to near present, Scientific Data, 12, 416, doi: 10.1038/s41597-025-04610-y', 'Reference2': 'Miralles, D.G. et al. 2011: Global land-surface evaporation estimated from satellite-based observations, Hydrology and Earth System Sciences, 15, 453-469, doi: 10.5194/hess-15-453-2011'}
- **Ec** → `Ec` {'standard_name': 'Condensation', 'long_name': 'Condensation from GLEAM 4.3a', 'units': 'mm.year-1'} dims {'time': 1, 'lat': 1800, 'lon': 3600}
  - atributos globais: {'Dataset': 'Global Land Evaporation Amsterdam Model', 'Version': '4.3a', 'Authors': 'Hydro-Climate Extremes Lab (H-CEL)', 'Institution': 'Ghent University', 'Contact': 'info@gleam.eu', 'Reference1': 'Miralles, D.G. et al. 2025: global land evaporation and soil moisture dataset at 0.1° resolution from 1980 to near present, Scientific Data, 12, 416, doi: 10.1038/s41597-025-04610-y', 'Reference2': 'Miralles, D.G. et al. 2011: Global land-surface evaporation estimated from satellite-based observations, Hydrology and Earth System Sciences, 15, 453-469, doi: 10.5194/hess-15-453-2011'}
- **Ei** → `Ei` {'standard_name': 'Interception loss', 'long_name': 'Interception loss from GLEAM 4.3a', 'units': 'mm.year-1'} dims {'time': 1, 'lat': 1800, 'lon': 3600}
  - atributos globais: {'Dataset': 'Global Land Evaporation Amsterdam Model', 'Version': '4.3a', 'Authors': 'Hydro-Climate Extremes Lab (H-CEL)', 'Institution': 'Ghent University', 'Contact': 'info@gleam.eu', 'Reference1': 'Miralles, D.G. et al. 2025: global land evaporation and soil moisture dataset at 0.1° resolution from 1980 to near present, Scientific Data, 12, 416, doi: 10.1038/s41597-025-04610-y', 'Reference2': 'Miralles, D.G. et al. 2011: Global land-surface evaporation estimated from satellite-based observations, Hydrology and Earth System Sciences, 15, 453-469, doi: 10.5194/hess-15-453-2011'}
- **Ep** → `Ep` {'standard_name': 'Potential evaporation', 'long_name': 'Potential evaporation from GLEAM 4.3a', 'units': 'mm.year-1'} dims {'time': 1, 'lat': 1800, 'lon': 3600}
  - atributos globais: {'Dataset': 'Global Land Evaporation Amsterdam Model', 'Version': '4.3a', 'Authors': 'Hydro-Climate Extremes Lab (H-CEL)', 'Institution': 'Ghent University', 'Contact': 'info@gleam.eu', 'Reference1': 'Miralles, D.G. et al. 2025: global land evaporation and soil moisture dataset at 0.1° resolution from 1980 to near present, Scientific Data, 12, 416, doi: 10.1038/s41597-025-04610-y', 'Reference2': 'Miralles, D.G. et al. 2011: Global land-surface evaporation estimated from satellite-based observations, Hydrology and Earth System Sciences, 15, 453-469, doi: 10.5194/hess-15-453-2011'}
- **Ep_aero** → `Ep_aero` {'standard_name': 'Potential evaporation - aerodynamic component', 'long_name': 'Potential evaporation from the aerodynamic component from GLEAM 4.3a', 'units': 'mm.year-1'} dims {'time': 1, 'lat': 1800, 'lon': 3600}
  - atributos globais: {'Dataset': 'Global Land Evaporation Amsterdam Model', 'Version': '4.3a', 'Authors': 'Hydro-Climate Extremes Lab (H-CEL)', 'Institution': 'Ghent University', 'Contact': 'info@gleam.eu', 'Reference1': 'Miralles, D.G. et al. 2025: global land evaporation and soil moisture dataset at 0.1° resolution from 1980 to near present, Scientific Data, 12, 416, doi: 10.1038/s41597-025-04610-y', 'Reference2': 'Miralles, D.G. et al. 2011: Global land-surface evaporation estimated from satellite-based observations, Hydrology and Earth System Sciences, 15, 453-469, doi: 10.5194/hess-15-453-2011'}
- **Ep_rad** → `Ep_rad` {'standard_name': 'Potential evaporation - radiative component', 'long_name': 'Potential evaporation from the radiative component from GLEAM 4.3a', 'units': 'mm.year-1'} dims {'time': 1, 'lat': 1800, 'lon': 3600}
  - atributos globais: {'Dataset': 'Global Land Evaporation Amsterdam Model', 'Version': '4.3a', 'Authors': 'Hydro-Climate Extremes Lab (H-CEL)', 'Institution': 'Ghent University', 'Contact': 'info@gleam.eu', 'Reference1': 'Miralles, D.G. et al. 2025: global land evaporation and soil moisture dataset at 0.1° resolution from 1980 to near present, Scientific Data, 12, 416, doi: 10.1038/s41597-025-04610-y', 'Reference2': 'Miralles, D.G. et al. 2011: Global land-surface evaporation estimated from satellite-based observations, Hydrology and Earth System Sciences, 15, 453-469, doi: 10.5194/hess-15-453-2011'}
- **Es** → `Es` {'standard_name': 'Snow sublimation', 'long_name': 'Snow sublimation from GLEAM 4.3a', 'units': 'mm.year-1'} dims {'time': 1, 'lat': 1800, 'lon': 3600}
  - atributos globais: {'Dataset': 'Global Land Evaporation Amsterdam Model', 'Version': '4.3a', 'Authors': 'Hydro-Climate Extremes Lab (H-CEL)', 'Institution': 'Ghent University', 'Contact': 'info@gleam.eu', 'Reference1': 'Miralles, D.G. et al. 2025: global land evaporation and soil moisture dataset at 0.1° resolution from 1980 to near present, Scientific Data, 12, 416, doi: 10.1038/s41597-025-04610-y', 'Reference2': 'Miralles, D.G. et al. 2011: Global land-surface evaporation estimated from satellite-based observations, Hydrology and Earth System Sciences, 15, 453-469, doi: 10.5194/hess-15-453-2011'}
- **Et** → `Et` {'standard_name': 'Transpiration', 'long_name': 'Transpiration from GLEAM 4.3a', 'units': 'mm.year-1'} dims {'time': 1, 'lat': 1800, 'lon': 3600}
  - atributos globais: {'Dataset': 'Global Land Evaporation Amsterdam Model', 'Version': '4.3a', 'Authors': 'Hydro-Climate Extremes Lab (H-CEL)', 'Institution': 'Ghent University', 'Contact': 'info@gleam.eu', 'Reference1': 'Miralles, D.G. et al. 2025: global land evaporation and soil moisture dataset at 0.1° resolution from 1980 to near present, Scientific Data, 12, 416, doi: 10.1038/s41597-025-04610-y', 'Reference2': 'Miralles, D.G. et al. 2011: Global land-surface evaporation estimated from satellite-based observations, Hydrology and Earth System Sciences, 15, 453-469, doi: 10.5194/hess-15-453-2011'}
- **Ew** → `Ew` {'standard_name': 'Open-water evaporation', 'long_name': 'Open-water evaporation from GLEAM 4.3a', 'units': 'mm.year-1'} dims {'time': 1, 'lat': 1800, 'lon': 3600}
  - atributos globais: {'Dataset': 'Global Land Evaporation Amsterdam Model', 'Version': '4.3a', 'Authors': 'Hydro-Climate Extremes Lab (H-CEL)', 'Institution': 'Ghent University', 'Contact': 'info@gleam.eu', 'Reference1': 'Miralles, D.G. et al. 2025: global land evaporation and soil moisture dataset at 0.1° resolution from 1980 to near present, Scientific Data, 12, 416, doi: 10.1038/s41597-025-04610-y', 'Reference2': 'Miralles, D.G. et al. 2011: Global land-surface evaporation estimated from satellite-based observations, Hydrology and Earth System Sciences, 15, 453-469, doi: 10.5194/hess-15-453-2011'}
- **H** → `H` {'standard_name': 'Sensible heat flux', 'long_name': 'Sensible heat flux from GLEAM 4.3a', 'units': 'W.m-2'} dims {'time': 1, 'lat': 1800, 'lon': 3600}
  - atributos globais: {'Dataset': 'Global Land Evaporation Amsterdam Model', 'Version': '4.3a', 'Authors': 'Hydro-Climate Extremes Lab (H-CEL)', 'Institution': 'Ghent University', 'Contact': 'info@gleam.eu', 'Reference1': 'Miralles, D.G. et al. 2025: global land evaporation and soil moisture dataset at 0.1° resolution from 1980 to near present, Scientific Data, 12, 416, doi: 10.1038/s41597-025-04610-y', 'Reference2': 'Miralles, D.G. et al. 2011: Global land-surface evaporation estimated from satellite-based observations, Hydrology and Earth System Sciences, 15, 453-469, doi: 10.5194/hess-15-453-2011'}
- **S** → `S` {'standard_name': 'Evaporative stress', 'long_name': 'Evaporative stress from GLEAM 4.3a', 'units': '-'} dims {'time': 1, 'lat': 1800, 'lon': 3600}
  - atributos globais: {'Dataset': 'Global Land Evaporation Amsterdam Model', 'Version': '4.3a', 'Authors': 'Hydro-Climate Extremes Lab (H-CEL)', 'Institution': 'Ghent University', 'Contact': 'info@gleam.eu', 'Reference1': 'Miralles, D.G. et al. 2025: global land evaporation and soil moisture dataset at 0.1° resolution from 1980 to near present, Scientific Data, 12, 416, doi: 10.1038/s41597-025-04610-y', 'Reference2': 'Miralles, D.G. et al. 2011: Global land-surface evaporation estimated from satellite-based observations, Hydrology and Earth System Sciences, 15, 453-469, doi: 10.5194/hess-15-453-2011'}
- **SMrz** → `SMrz` {'standard_name': 'Root-zone soil moisture', 'long_name': 'Root-zone soil moisture from GLEAM 4.3a', 'units': 'm3.m-3'} dims {'time': 1, 'lat': 1800, 'lon': 3600}
  - atributos globais: {'Dataset': 'Global Land Evaporation Amsterdam Model', 'Version': '4.3a', 'Authors': 'Hydro-Climate Extremes Lab (H-CEL)', 'Institution': 'Ghent University', 'Contact': 'info@gleam.eu', 'Reference1': 'Miralles, D.G. et al. 2025: global land evaporation and soil moisture dataset at 0.1° resolution from 1980 to near present, Scientific Data, 12, 416, doi: 10.1038/s41597-025-04610-y', 'Reference2': 'Miralles, D.G. et al. 2011: Global land-surface evaporation estimated from satellite-based observations, Hydrology and Earth System Sciences, 15, 453-469, doi: 10.5194/hess-15-453-2011'}
- **SMs** → `SMs` {'standard_name': 'Surface soil moisture', 'long_name': 'Surface soil moisture from GLEAM 4.3a', 'units': 'm3.m-3'} dims {'time': 1, 'lat': 1800, 'lon': 3600}
  - atributos globais: {'Dataset': 'Global Land Evaporation Amsterdam Model', 'Version': '4.3a', 'Authors': 'Hydro-Climate Extremes Lab (H-CEL)', 'Institution': 'Ghent University', 'Contact': 'info@gleam.eu', 'Reference1': 'Miralles, D.G. et al. 2025: global land evaporation and soil moisture dataset at 0.1° resolution from 1980 to near present, Scientific Data, 12, 416, doi: 10.1038/s41597-025-04610-y', 'Reference2': 'Miralles, D.G. et al. 2011: Global land-surface evaporation estimated from satellite-based observations, Hydrology and Earth System Sciences, 15, 453-469, doi: 10.5194/hess-15-453-2011'}
