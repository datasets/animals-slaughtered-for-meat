About 79 billion chickens were killed for meat in 2024, nearly ten for every person alive. In 1961 it was 6.6 billion, or about two each. This dataset counts the chickens, pigs, cattle, sheep and other land animals slaughtered for meat in each country every year since 1961, from the UN's Food and Agriculture Organization (FAO).

Updated annually, after FAO's release around the end of December (see Upkeep). The newest year is 2024.

## What stands out

- **Nine in ten land animals killed for meat are chickens.** In 1961 it was just under eight in ten. All 17 kinds together came to about 88 billion in 2024.
- **The number of chickens has risen every single year since 1961.** It is now about 215 million a day.
- **China, the United States and Brazil account for over a third of the chickens.** China slaughtered an estimated 12 billion, the US almost 10 billion and Brazil 6.5 billion.
- **The number of cattle has not kept up with population.** About 305 million were slaughtered in 2024, one for every 27 people, against one for every 18 in 1961. Beef per person is only slightly lower, about 8.5 kg against 9, because the animals are heavier: 229 kg of meat each, up from 160.
- **Nearly half of all pigs are slaughtered in China.** The number there fell from 694 million in 2018 to 527 million in 2020, during an [outbreak of African swine fever](https://ers.usda.gov/publications/107924), but has recovered.

## Data

- `data/world.csv`: world totals by kind of animal and year, with animals per person. Start here.
- `data/countries.csv`: one row per country, kind of animal and year, with `animals` and `status`, such as official or estimated.
- `data/regions.csv`: FAO's totals for continents, the European Union and other groups. They overlap.

For the number of animals alive at one time, see [livestock numbers](https://datahub.io/core/livestock-numbers).

## Caveats

- **Only animals slaughtered for meat are counted.** Fish and game are not included. Nor are animals that die before slaughter, or are killed but not used for meat, such as male chicks at egg hatcheries.
- **Animals count where they are slaughtered**, not where the meat is eaten.
- **Many figures are estimates.** About a third of the country figures for 2024 are official. China's chicken, duck and goose figures are official only for 1991 and 1992.
- **India's cattle drop out after 1990.** They are in the 1961 world total (6.3 million) but not today's, which is too low. Without India in either year, the world rise since 1961 is 83%, not 76%.
- **Some jumps look like changes in counting.** Indonesia's estimate for chickens goes from 2.8 to 4.5 billion in 2017, more than half of that year's world rise. Brazil's cattle go from 40.7 million (unofficial) in 2019 to 29.9 million (official) in 2020, most of that year's world fall.
- **Some series stop early**, such as chickens in Austria after 2021.
- **Borders.** Mainland China, Hong Kong, Macao and Taiwan have separate rows. Former states such as the USSR stop when their successors start.

## Source and licence

Source: FAO. 2025. FAOSTAT: [Crops and livestock products](https://www.fao.org/faostat/en/#data/QCL) ([method](https://files-faostat.fao.org/production/QCL/QCL_methodology_e.pdf)), and FAO. 2026. FAOSTAT: [Annual population](https://www.fao.org/faostat/en/#data/OA), from the UN's World Population Prospects 2024. Accessed on 23 December 2026. Licence: CC-BY-4.0. The rows used are in [`archive/`](https://github.com/datasets/animals-slaughtered-for-meat/tree/main/archive).

Licence: CC BY 4.0. FAO's [database terms](https://www.fao.org/contact-us/terms/db-terms-of-use/en) say its datasets "are licensed under the Creative Commons Attribution-4.0 International licence (CC BY 4.0)". Its additional terms rule out using them to promote a company or its products, or suggesting FAO's endorsement. DataHub reshaped the tables and worked out the totals, shares and animals per person; FAO does not endorse this copy.

## Upkeep

Living: a [GitHub Actions workflow](https://github.com/datasets/animals-slaughtered-for-meat/blob/main/.github/workflows/update.yml) checks FAO's file on the 9th of each month. The build stops if FAO's file changes shape or its totals don't add up. To refresh by hand, run `scripts/fetch.py`, then `scripts/build.py`.
