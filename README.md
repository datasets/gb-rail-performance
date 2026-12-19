Britain's trains are no more punctual than they were before Covid, and they are cancelled more often. In the year to November 2026, 65% of station stops were reached on time to the minute, level with 2019-20 and the 62-64% of 2015-19, after a brief high of 80% in 2020-21, when timetables were cut, and a slide from 67-68% in 2022-25. 4.0% of trains were cancelled (counting part cancellations as half), against 3.4% in 2019-20. This dataset gives punctuality and cancellations for every passenger operator and for Great Britain as a whole, every four-week rail period, from the Office of Rail and Road.

## What stands out

- **Long-distance operators are the least punctual.** Over the year to November 2026, Avanti West Coast reached 36% of stops on time, Grand Central 41% and CrossCountry 42%; Greater Anglia (78%), the Elizabeth line (77%) and Heathrow Express (75%) did best.
- **CrossCountry and Avanti cancel most**: 8.6% and 7.3% of trains, against 1.5% for Hull Trains and 1.8% for Chiltern.
- **Almost every stop is within 15 minutes**: 98% across the network over the year, so most delays are short; 83% of stops are within 3 minutes.

## Data

- `data/punctuality.csv`: one row per operator and rail period since April 2014 (about 4,000 rows): recorded station stops and the share reached early, on time (within 59 seconds), within 3, 5, 10, 15, 20 and 30 minutes, and 15, 20 or 30 minutes or more late, plus annual averages for on time and within 3 minutes.
- `data/cancellations.csv`: one row per operator and rail period since April 2019 (about 2,400 rows): trains planned, part and fully cancelled, the cancellations score (a part cancellation counts as half), its split by who was responsible (Network Rail or the operator) and the cancellation percentage with its annual average.

The rail year runs from April to March in thirteen four-week periods, so a period is not a calendar month. "On time" is ORR's measure of trains arriving at each recorded station stop early or less than a minute late. Annual averages cover the last 13 periods. ORR shows today's operators back in time where it can map earlier franchises; some operators started later (Lumo) or stopped reporting for a time.

## Source and licence

Office of Rail and Road, [Table 3138: train punctuality at recorded station stops by operator](https://dataportal.orr.gov.uk/statistics/performance/passenger-rail-performance/table-3138-train-punctuality-at-recorded-station-stops-by-operator-periodic/) and [Table 3124: trains planned and cancellations by operator](https://dataportal.orr.gov.uk/statistics/performance/passenger-rail-performance/table-3124-trains-planned-and-cancellations-by-operator-periodic/), periodic. Contains public sector information licensed under the [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

## Upkeep

Updated every rail period. A scheduled job (`scripts/build.py`) downloads both tables from the ORR data portal each week, rebuilds the files and commits them when the data has changed, after a data check.
