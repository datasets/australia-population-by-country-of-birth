# Provenance

Retrieved 23 December 2026 with User-Agent `DataHub (datahub.io)`. ABS release: June 2025, 29 April 2026.

| File | URL | sha256 of the download |
| --- | --- | --- |
| `ERP_COB-2025.csv.gz` | https://data.api.abs.gov.au/rest/data/ABS,ERP_COB/TOT.1+2+3..AUS.A?format=csvfilewithlabels&startPeriod=1996 | `94b2546c6139ad7a8243af6dcf81d4a7743a02913435d3a9312c8d9aef254ba0` (uncompressed, 5,180,040 bytes) |
| `release-page-2026-04-29.html.gz` | https://www.abs.gov.au/statistics/people/population/australias-population-country-birth/latest-release | `02f64463c847a658a624ee76010f468f518bd0f1f3b901c1d6dd408f643190ba` (uncompressed, before two page tokens were replaced with REDACTED) |

The API starts in 1996. `data/born-overseas.csv` takes its yearly shares, and its counts before 1996, from the first table on the release page.

Checks at build time: the country counts also match, cell for cell, Table 1.1 of the ABS workbook 34090DO001_2025.xlsx (sha256 `8193a2ad115e51cc6ecf2d2dd2e2743362edf616be393f01b78fbdfced77cce1`). Between the census years 1891 to 1991 the overseas-born count moves at a constant rate of growth, which is why we describe those years as filled in; the ABS page says only "Prior to 1992 based on Census counts".

## Licence

https://www.abs.gov.au/website-privacy-copyright-and-disclaimer (page dated 13 April 2026, read 23 December 2026):

> All material presented on this website is provided under a Creative Commons Attribution 4.0 International licence, with the exception of: the Commonwealth Coat of Arms; the ABS logo; material protected by a trade mark; unit record data (microdata); content supplied by third parties; sub-brands for ABS data products and projects (e.g. DataLab, SEAD); 'Our story, our future' artwork and brand; Census branding and artwork; Occupation Standard Classification for Australia (OSCA) branding and artwork

None of the exceptions applies to these tables. "Material obtained from this website is to be attributed to this department."

robots.txt on www.abs.gov.au allows these pages. The API host answers 403 for its own robots.txt; its data endpoint answers our User-Agent, and the ABS Data API user guide says "The Data API is freely accessible without the need for an API key."
