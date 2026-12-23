About 971,000 people living in Australia in June 2025 were born in India, level with the number born in England. In 1996 it was 80,000 born in India and 957,000 born in England. This dataset counts everyone living in Australia by country of birth, every year since 1996, with men and women separately. A second table gives the share born overseas back to 1891.

## What stands out

- **India and England are neck and neck.** The June 2025 estimates are 971,020 people born in India and 970,950 born in England, a gap of 70. The Australian Bureau of Statistics says it is the first time on record that the Indian-born have been the largest overseas-born group.
- **32% of people in Australia were born overseas, the highest share since 1891.** That is 8.8 million of 27.6 million people. The share fell to 10% in 1947.
- **Southern and Central Asia has overtaken North-West Europe.** People born in the Asian region, which includes India, Nepal and Sri Lanka, rose from 160,000 in 1996 to more than 1.7 million in 2025. The European region, which includes the UK and Ireland, stayed at about 1.5 million and fell behind in 2024.
- **Italy has dropped from third place to eleventh** among overseas birthplaces, from 250,000 people in 1996 to 153,000 in 2025.

## Data

- `data/population-by-country-of-birth.csv`: people, males and females for each birthplace and year since 1996. Its 255 birthplaces include Australia. There are no rows for totals or groups, so adding rows up counts nobody twice.
- `data/born-overseas.csv`: people born in Australia and overseas, and the overseas share, since 1891.

## Caveats

- Country of birth is not citizenship or ethnicity: children born in Australia to migrants count as born in Australia. People on temporary visas are included if they stay for a year or more.
- Figures for 2025 are preliminary and those for 2022 to 2024 may be revised, so the order of India and England could change.
- Every figure is rounded to the nearest 10, so the birthplaces add up to within about 200 of the total.
- China excludes Hong Kong, Macau and Taiwan, which have their own rows, as do England, Scotland, Wales and Northern Ireland.
- South Sudan is zero before 2011, Kosovo before 2009 and Timor-Leste before 2001. The bureau says its Isle of Man figures for 2012 to 2015 are too low.
- The overseas share up to 1991 comes from census counts, with the years between censuses filled in. The step up in 1992 is partly a change of method.

## Source and licence

Australian Bureau of Statistics, [Australia's population by country of birth](https://www.abs.gov.au/statistics/people/population/australias-population-country-birth/latest-release), June 2025, released 29 April 2026. Licensed under [Creative Commons Attribution 4.0](https://www.abs.gov.au/website-privacy-copyright-and-disclaimer): reuse it freely with credit to the bureau. We rearranged the tables, added region names and calculated the number born overseas from 1996.

## Upkeep

Updated annually. The June 2026 figures are due on 28 April 2027. A job checks every month and rebuilds the files with `python3 scripts/build.py`. The numbers above are from the April 2026 release.
