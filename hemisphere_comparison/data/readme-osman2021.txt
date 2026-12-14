# Globally Resolved Surface Temperatures Since the Last Glacial Maximum
#----------------------------------------------------------------------- 
#                World Data Service for Paleoclimatology, Boulder 
#                                  and 
#                     NOAA Paleoclimatology Program 
#             National Centers for Environmental Information (NCEI)
#----------------------------------------------------------------------- 
# Template Version 4.0
# Encoding: UTF-8
# NOTE: Please cite original publication, online resource and date accessed when using this data.
# If there is no publication information, please cite Investigator, study title, NOAA Landing Page URL, and date accessed.
#
# Description/Documentation lines begin with '#' followed by a space
# Data lines have no '#'
#
# NOAA_Landing_Page: https://www.ncdc.noaa.gov/paleo/study/33112
#   Landing_Page_Description: NOAA Landing Page of this file's parent study, which includes all study metadata.
#
# Study_Level_JSON_Metadata: https://www.ncei.noaa.gov/pub/data/metadata/published/paleo/json/noaa-recon-33112.json
#   Study_Level_JSON_Description: JSON metadata of this data file's parent study, which includes all study metadata.
#
# Data_Type: Climate Reconstructions
#
# Dataset_DOI: 10.25921/njxd-hg08
#
# Science_Keywords: Air Temperature Reconstruction, Sea Surface Temperature Reconstruction, Last Glacial Maximum, Earth Surface Conditions, Glacial, centennial resolution
#---------------------------------------
# Resource_Links
#
# Data_Download_Resource: https://www.ncei.noaa.gov/pub/data/paleo/reconstructions/osman2021/readme-osman2021.txt 
#   Data_Download_Description: NOAA Template; Data Description
#
#---------------------------------------
# Contribution_Date
#   Date: 2021-11-10
#---------------------------------------
# File_Last_Modified_Date
#   Date: 2021-11-10
#---------------------------------------
# Title
#   Study_Name: Globally Resolved Surface Temperatures Since the Last Glacial Maximum
#---------------------------------------
# Investigators
#   Investigators: Osman, M.B.; Tierney, J.E.; Zhu, J.; Tardif, R.; Hakim, G.J.; King, J.; Poulsen, C.J.
#---------------------------------------
# Description_Notes_and_Keywords
#   Description: This dataset contains gridded global climate reconstructions of annual mean surface air temperature (SAT), sea surface temperature (SST), d18O of precipitation (d18Op), and global mean surface temperature (GMST) from the Last Glacial Maximum Reanalysis (LGMR).  The LGMR spans the interval 24 to 0 ka BP at 200 year mean resolution, based on paleoclimate data assimilation of equilibrium "time-slice" simulations conducted at 0, 3, 6, 9, 12, 14, 16, 18, and 21 ka BP using the water isotope-enabled Community Earth System Model, versions 1.2 and 1.3 (iCESM1.2 and iCESM1.3; c.f., Methods section).   All LGMR files are provided in netCDF (.nc) format, with two files for each climate variable: an ensemble file (ens) containing all (n = 500) LGMR ensemble members, and a climatology file (climo) containing the ensemble mean and standard deviation.  Note that, due to the large size of the SST output, SST ensemble members are broken up into 10 different files each containing n = 50 ensemble members.  LGMR SAT and d18Op are provided at a horizontal resolution of 1.9deg x 2.5deg (latitude x longitude) and SST at a nominal resolution of 1deg near the equator (note both gridding schemes represent the native resolutions used by the iCESM's component atmosphere and ocean models).  In addition, all marine geochemical sea surface temperature proxy data (d18Oc, Mg/Ca, TEX86, and UK37) used in the LGMR are available in proxyDatabase.nc. Full file list: LGMR_d18Op_climo.nc, LGMR_d18Op_ens.nc, LGMR_GMST_climo.nc, LGMR_GMST_ens.nc, LGMR_SAT_climo.nc, LGMR_SAT_ens.nc, LGMR_SST_climo.nc, LGMR_SST_ens_101-150.nc, LGMR_SST_ens_1-50.nc, LGMR_SST_ens_151-200.nc, LGMR_SST_ens_201-250.nc, LGMR_SST_ens_251-300.nc, LGMR_SST_ens_301-350.nc, LGMR_SST_ens_351-400.nc, LGMR_SST_ens_401-450.nc, LGMR_SST_ens_451-500.nc, LGMR_SST_ens_51-100.nc, proxyDatabase.nc. All files available at: https://www.ncei.noaa.gov/pub/data/paleo/reconstructions/osman2021/. MATLAB code used to generate the LGMR reconstruction are available at https://github.com/JonKing93/DASH. The accompanying Bayesian proxy forward models (BAYSPAR, BAYSPLINE, BAYFOX, and BAYMAG) are at https://github.com/jesstierney. The iCESM model code is available at https://github.com/NCAR/iCESM1.2. 
#---------------------------------------
# Publication
#   Authors: Matthew B. Osman, Jessica E. Tierney, Jiang Zhu, Robert Tardif, Gregory J. Hakim, Jonathan King, Christopher J. Poulsen
#   Published_Date_or_Year: 2021-11-10
#   Published_Title: Globally resolved surface temperatures since the Last Glacial Maximum
#   Journal_Name: Nature
#   Volume: 599
#   Edition: 
#   Issue: 
#   Pages: 239-244
#   Report_Number: 
#   DOI: 10.1038/s41586-021-03984-4
#   Online_Resource: https://www.nature.com/articles/s41586-021-03984-4
#   Full_Citation: 
#   Abstract: Climate changes across the past 24,000 years provide key insights into Earth system responses to external forcing. Climate model simulations and proxy data have independently allowed for study of this crucial interval; however, they have at times yielded disparate conclusions. Here, we leverage both types of information using paleoclimate data assimilation to produce the first proxy-constrained, full-field reanalysis of surface temperature change spanning the Last Glacial Maximum to present at 200-year resolution. We demonstrate that temperature variability across the past 24 thousand years was linked to two primary climatic mechanisms: radiative forcing from ice sheets and greenhouse gases; and a superposition of changes in the ocean overturning circulation and seasonal insolation. In contrast with previous proxy-based reconstructions our results show that global mean temperature has slightly but steadily warmed, by ~0.5C, since the early Holocene (around 9 thousand years ago). When compared with recent temperature changes, our reanalysis indicates that both the rate and magnitude of modern warming are unusual relative to the changes of the past 24 thousand years.
#---------------------------------------
# Funding_Agency
#   Funding_Agency_Name: US National Science Foundation
#   Grant: AGS-1602301, AGS-1602223 
#---------------------------------------
# Funding_Agency
#   Funding_Agency_Name: Heising-Seimons Foundation
#   Grant: 2016-012, 2016-014, 2016-015
#---------------------------------------
# Site_Information
#   Site_Name: Global
#   Location: Geographic Region>Global
#   Northernmost_Latitude: 90
#   Southernmost_Latitude: -90
#   Easternmost_Longitude: 180
#   Westernmost_Longitude: -180
#   Elevation_m: 
#---------------------------------------
# Data_Collection
#   Collection_Name: Osman2021Reanalysis
#   First_Year: 24000
#   Last_Year: 0
#   Time_Unit: calendar year before present
#   Core_Length_m: 
#   Parameter_Keywords: 
#   Notes: 200 year mean resolution
#---------------------------------------
# Chronology_Information 
# Chronology: 
# 
#---------------------------------------
# Variables
# PaST_Thesaurus_Download_Resource: https://www.ncdc.noaa.gov/paleo/skos/past-thesaurus.rdf
#   PaST_Thesaurus_Download_Description: Paleoenvironmental Standard Terms (PaST) Thesaurus terms, definitions, and relationships in SKOS format.
#
# Data variables follow that are preceded by "##" in columns one and two.
# Variables list, one per line, shortname-tab-var components: what, material, error, units, seasonality, data type, detail, method, C or N for Character or Numeric data)
#
## age	age,,,calendar year before present,,climate reconstructions;paleoclimatic modeling;paleoceanography,,,N,
##	lat	latitude,,,degree north,,climate reconstructions;paleoclimatic modeling;paleoceanography,,,N,
##	lon	longitude,,,degree east,,climate reconstructions;paleoclimatic modeling;paleoceanography,,,N,
## gmst	air temperature,,,degree Celsius,annual,climate reconstructions;paleoclimatic modeling;paleoceanography,averaged,,N,ENSEMBLE MEAN (n = 500) global mean annual temperature at reference height; in file "LGMR_GMST_climo.nc"
##	gmst_std	air temperature,,one standard deviation,degree Celsius,annual,climate reconstructions;paleoclimatic modeling;paleoceanography,,,N,ENSEMBLE STANDARD DEVIATION (n = 500) global mean annual temperature at reference height; in file "LGMR_GMST_climo.nc"
##	gmst	air temperature,,ensemble member,degree Celsius,annual,climate reconstructions;paleoclimatic modeling;paleoceanography,,,N,ENSEMBLE MEMBERS (n = 500) global mean annual temperature at reference height; in file "LGMR_GMST_ens.nc"
## sat	air temperature,,,degree Celsius,annual,climate reconstructions;paleoclimatic modeling;paleoceanography,averaged,,N,ENSEMBLE MEAN (n = 500) mean annual temperature at reference height by lat and lon; in file "LGMR_SAT_climo.nc"
##	sat_std	air temperature,,one standard deviation,degree Celsius,annual,climate reconstructions;paleoclimatic modeling;paleoceanography,,,N,ENSEMBLE STANDARD DEVIATION (n = 500) mean annual temperature at reference height by lat and lon; in file "LGMR_SAT_climo.nc"
##	sat	air temperature,,ensemble member,degree Celsius,annual,climate reconstructions;paleoclimatic modeling;paleoceanography,,,N,ENSEMBLE MEMBERS (n = 500) mean annual temperature at reference height by lat and lon; in file "LGMR_SAT_ens.nc"
## sst	sea surface temperature,,,degree Celsius,annual,climate reconstructions;paleoclimatic modeling;paleoceanography,averaged,,N,ENSEMBLE MEAN (n = 500) mean annual sea surface temperature by lat and lon; in file "LGMR_SST_climo.nc"
##	sst_std	sea surface temperature,,one standard deviation,degree Celsius,annual,climate reconstructions;paleoclimatic modeling;paleoceanography,,,N,ENSEMBLE STANDARD DEVIATION (n = 500) mean annual sea surface temperature by lat and lon; in file "LGMR_SST_climo.nc"
##	sst	sea surface temperature,,ensemble member,degree Celsius,annual,climate reconstructions;paleoclimatic modeling;paleoceanography,,,N,ENSEMBLE MEMBERS (n = 500) mean annual sea surface temperature by lat and lon; in files "LGMR_SAT_ens*.nc"
## d18Op	delta 18O,precipitation,,per mil VSMOW,annual,climate reconstructions;paleoclimatic modeling;paleoceanography,averaged,,N,ENSEMBLE MEAN (n = 500) mean annual d18O of precipitation by lat and lon; in file "LGMR_d18Op_climo.nc"
##	d18Op_std	delta 18O,precipitation,one standard deviation,per mil VSMOW,annual,climate reconstructions;paleoclimatic modeling;paleoceanography,,,N,ENSEMBLE STANDARD DEVIATION (n = 500) mean annual d18O of precipitation by lat and lon; in file "LGMR_d18Op_climo.nc"
##	d18Op	delta 18O,precipitation,ensemble member,per mil VSMOW,annual,climate reconstructions;paleoclimatic modeling;paleoceanography,,,N,ENSEMBLE MEMBERS (n = 500) mean annual d18O of precipitation by lat and lon; in file "LGMR_d18Op_ens.nc"
#------------------------
# Data:
# Data lines follow (have no #)
# Data line format - tab-delimited text, variable short name as header
# Missing_Values: 
# 
# Data in 18 netCDF files at https://www.ncei.noaa.gov/pub/data/paleo/reconstructions/osman2021/ 
# 
