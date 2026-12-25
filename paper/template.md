# When does the temperature of early 20th-century higan come today? A Japanese equinox proverb and daily temperatures at 13 stations

Mizuki Shirai, MHS

Specified Nonprofit Corporation Rehabilitation Collaboration, Suita, Osaka, Japan

Corresponding author: Mizuki Shirai, rehabilitation.collaboration@gmail.com. ORCID: 0009-0005-3615-0670

Running title: The temperature of higan, then and now

## Abstract

Background: A Japanese proverb says that lingering heat and cold ease by higan, the seven days centred on each equinox. The equinox stays in place while the climate warms. We asked how many days from the equinox the temperature of higan a century ago now comes.

Methods: We used daily mean temperatures at 13 stations of the Japan Meteorological Agency, from Hokkaido to Okinawa. For 1901–1930 and 1991–2020 we made daily normals by the agency's method. At each station, the reference was the mean temperature of the higan week in 1901–1930. We found the day on which the 1991–2020 normal reaches it, after the summer peak or the winter trough. The main analysis was fixed before the calculation.

Results: The autumn higan temperature of 1901–1930 now comes {{heat.median.days|d}} days after the equinox (median of stations; 95% CI {{heat.median.low|d}} to {{heat.median.high|d}}), around {{x.autumn_date|t}}. The spring one now comes {{cold.median.days|d}} days before the equinox ({{cold.median.low|d}} to {{cold.median.high|d}}), around {{x.spring_date|t}}. At all 13 stations, dates were after the equinox in autumn ({{x.heat_min|d}} to {{x.heat_max|d}} days) and before it in spring ({{x.cold_min|d}} to {{x.cold_max|d}} days). If the uncorrected early records were all 0.5 °C too low or too high, the medians would change by 3 to 6 days.

Conclusions: At the median of these stations, the temperatures of early 20th-century higan now come after the autumn higan week and before the spring one. We did not test whether the proverb is true.

Keywords: weather proverb; equinox; higan; seasonal timing; climate change; Japan

## Introduction

"Atsusa samusa mo higan made" is a common Japanese proverb. Its words are "heat and cold, too, until higan", and its meaning is that they ease by then. Higan is a Buddhist observance of seven days, from three days before each equinox to three days after [1]. A standard dictionary explains that even severe lingering heat weakens markedly by the autumn higan, and that even severe lingering cold eases still further around the spring one. Its earliest cited source is a collection of 1797 [2]. In 1883 a member of the Meteorological Society of Japan defended the proverb by the lag of temperature behind the sun [3].

The equinoxes hardly move in the calendar, but temperature has changed. The annual mean temperature of Japan has risen by 1.44 °C per century since 1898 [4]. A rise in temperature can be read as a shift in seasonal timing: the same temperature comes later in autumn and earlier in spring [5]. In China, the temperatures typical of the solar terms, a set of traditional calendar dates, came 5 to 6 days later around autumn and more than 6 days earlier around spring over 1960 to 2008 [6]. Chinese proverbs tied to calendar dates have been studied in the same spirit [7]. In a limited search we found no such study of the Japanese proverb.

The proverb gives no temperature, and a proverb scholar notes that it is about how warm or cold the air feels [8]. We measured only air temperature, and did not ask whether the proverb is true. We took the temperature of higan in the early 20th century at each place as a reference, and asked how many days from the equinox that temperature now comes.

## Methods

### Data

The Japan Meteorological Agency calculates the anomaly of the national mean temperature from 15 stations with long records, little influence of urbanization and even regional spread [9]. We left out Miyazaki and Iida, where the agency corrects for station moves in 2000 and 2002 [9]. We did not trace moves of the other stations before that. For the other 13 we used daily mean temperatures from the agency's website [10]. Values marked as nearly complete were used like complete ones, and values marked as insufficient were treated as missing. No station lacked more than {{x.missing|n}} days in either period.

### Daily normals

Daily normals are 30-year averages for each calendar day. We compared 1901–1930 with 1991–2020, the period of the agency's current normals. Following the agency's guidelines, we averaged each calendar day over the 30 years, without 29 February, and smoothed the result with a 9-day running mean applied three times [11]. The largest difference between our 1991–2020 normals and those published by the agency to one decimal place was {{x.gap|g}} °C.

### Days from the equinox

The reference temperature was the mean of the 1901–1930 normal over the seven days of higan, averaged over the equinox dates of those 30 years. In autumn, we found the day on which the 1991–2020 normal first falls to this temperature after its summer peak. In spring, we found the day on which it first rises to it after its winter trough. We interpolated between days on a straight line. The result is the number of days from the mean equinox date of 1991–2020, given as days after it in autumn and days before it in spring. These are the directions expected from warming. Calendar dates are rounded to the nearest day. Equinox dates in Japan Standard Time came from a published algorithm [12].

A station whose winter no longer reached the spring reference temperature would have been kept and ranked as the largest value. This did not happen.

### Analysis

The two main results were the medians of the 13 stations in autumn and in spring. The 95% confidence intervals came from 4,000 bootstrap samples, in which we resampled the years of each period and the stations. The same years were drawn for every station. Intervals for single stations reflect the resampling of years only.

Before the calculation we tested the method on artificial data, with variation taken from eight other stations, uniform warming of 0, 1 or 1.5 °C, fixed equinox dates and 400 bootstrap samples per run. In 80 runs per setting, 94% to 98% of the intervals contained the true value. Their mean width was about 7 days in autumn and 9 to 13 in spring. We expected this to be too wide to compare the seasons, and planned no such comparison.

### Planning and earlier work

We wrote down the meaning of the proverb and the method, and saved them in version control, before the calculation. The study was not registered. It was not our first look at these data. An earlier paper, based on statistical change points at eight other stations, was retracted because its bootstrap was not valid and its conclusions depended on settings it had not varied [13]. We then measured when the warmest and coldest 91 days of the year end at the present stations, and set that analysis aside unpublished because it did not match the meaning of the proverb. After seeing the present results, we added the mean of the stations, the median rise in temperature during higan and five checks. We repeated the calculation within 1901–1930, left out one station at a time, resampled years only, resampled blocks of 3, 5 and 10 years, and assumed that all early records were 0.5 °C too low or too high. The 0.5 °C is an example, not an estimate of the actual error.

## Results

In autumn, the temperature of higan in 1901–1930 now comes {{heat.median.days|d}} days after the equinox (95% CI {{heat.median.low|d}} to {{heat.median.high|d}}), around {{x.autumn_date|t}}. In spring, it now comes {{cold.median.days|d}} days before the equinox ({{cold.median.low|d}} to {{cold.median.high|d}}), around {{x.spring_date|t}}. Both intervals lie wholly outside the higan week.

At all 13 stations, the date was after the equinox in autumn and before it in spring, and no station's interval included zero (Table 1, Figure 1). The differences were smallest at Suttsu, at {{heat.stations.suttsu.days|d}} days in autumn and {{cold.stations.suttsu.days|d}} in spring. They were largest at Ishigakijima, at {{heat.stations.ishigaki.days|d}} and {{cold.stations.ishigaki.days|d}} days. The means of the stations were {{posthoc.heat.mean|d}} and {{posthoc.cold.mean|d}} days. The temperature of the higan week itself was higher than in 1901–1930 by a median of {{posthoc.heat.median_warming_of_higan|d}} °C in autumn and {{posthoc.cold.median_warming_of_higan|d}} °C in spring.

Within 1901–1930 the same calculation gave dates within {{x.then_max|c}} days of the equinox at every station. In the other checks, the medians stayed on the same side of the equinox. Leaving out any one station gave medians of {{posthoc.heat.without_one_station.0|d}} to {{posthoc.heat.without_one_station.1|d}} days in autumn and {{posthoc.cold.without_one_station.0|d}} to {{posthoc.cold.without_one_station.1|d}} days in spring. Resampling years only, for these 13 stations, gave intervals of {{posthoc.heat.same_13_stations_years_only.low|d}} to {{posthoc.heat.same_13_stations_years_only.high|d}} and {{posthoc.cold.same_13_stations_years_only.low|d}} to {{posthoc.cold.same_13_stations_years_only.high|d}} days. With blocks of years, the lower limits were at least {{x.block_low_heat|f}} and {{x.block_low_cold|f}} days.

The results were more sensitive to the early records. If these had read 0.5 °C too low at every station, the medians would be {{x.low_heat|d}} days in autumn and {{x.low_cold|d}} in spring. If they had read 0.5 °C too high, the medians would be {{x.high_heat|d}} and {{x.high_cold|d}} days.

## Discussion

The mean temperature of an early 20th-century autumn higan now comes around the start of October, and that of a spring higan around {{x.spring_date|t}}. The direction is what a warming climate would give, and it was the same at every station.

The number of days depends on two things: how much the temperature rose, and how fast the season changes at that time of year [5]. A given rise moves the date further where temperature changes slowly from day to day. Suttsu and Ishigakijima show the difference. Autumn higan warmed by {{x.suttsu_rise|d}} °C at Suttsu and {{x.ishigaki_rise|d}} °C at Ishigakijima, about twice as much, but the date moved almost six times as far. For the same reason, days are easier to picture than degrees but can make the change look larger in places with mild seasons.

The shifts in China had the same directions [6]. They cannot be compared directly with ours, because the periods and the reference temperatures differ.

These results do not show that the proverb has become false. It says that heat and cold have weakened by higan, not that a certain temperature has been reached. People may also judge heat and cold against what they are used to. What has moved is the temperature that went with the date a century ago.

This study has five main limitations. First, we did not correct the early records for changes in instruments, observation methods, surroundings or sites. The confidence intervals do not include such errors. Second, the proverb was written down by 1797, and we do not know the temperature of higan at that time. Third, we used mean temperature and not humidity, wind or reported comfort. Fourth, the 13 stations do not include large cities and were not a random sample of places. Fifth, we had seen other results from the same data, and the study was not registered.

In conclusion, at the median of these stations, the temperatures of early 20th-century higan now come about nine days after the autumn equinox and eleven days before the spring one.

## Declarations

**Relation to a retracted paper:** This is a new study with a new question, other stations and another method. It does not correct or replace our earlier paper on the same proverb (EarthArXiv, doi:10.31223/X5XZ0F), which was retracted in December 2026 [13].

**Use of AI:** Claude Opus 5.6 (Anthropic) proposed the design, wrote the code, ran the analyses and drafted the text under the direction of the author, who chose the topic and the question and approved the design and the main statements. Claude Sonnet 5.6 helped to search the literature and check the references. ChatGPT (OpenAI) and separate Claude sessions reviewed the design and the draft. The author takes responsibility for the content.

**Ethics:** This study used only public weather records and involved no human participants or personal data.

**Author contributions (CRediT):** Mizuki Shirai: Conceptualization, Methodology, Writing - review and editing.

**Conflict of interest:** The author declares no conflicts of interest per ICMJE guidelines.

**Funding:** This research received no external funding.

**Data and code availability:** The temperatures are available from the Japan Meteorological Agency [10]. The code, the design saved before the calculation, a list of additions to it, the results and a checksum of the data are at https://github.com/rehabilitation-collaboration/higan-date-shift.

## References

1. National Astronomical Observatory of Japan. The 24 solar terms (in Japanese). https://eco.mtk.nao.ac.jp/koyomi/faq/24sekki.html. Accessed 24 December 2026.
2. Atsusa samusa mo higan made. In: Nihon Kokugo Daijiten, concise edition (in Japanese). Shogakukan; via Kotobank. https://kotobank.jp/word/%E6%9A%91%E3%81%95%E5%AF%92%E3%81%95%E3%82%82%E5%BD%BC%E5%B2%B8%E3%81%BE%E3%81%A7-425482. Accessed 24 December 2026.
3. 武林貞二郎. Atsusa samusa mo higan made (in Japanese). Journal of the Meteorological Society of Japan. Ser. I. 1883;1(11):12-17. doi:10.2151/jmsj1882.1.11_12
4. Japan Meteorological Agency. Annual mean temperature of Japan (in Japanese). https://www.data.jma.go.jp/cpdinfo/temp/an_jpn.html. Accessed 24 December 2026.
5. Burrows MT, Schoeman DS, Buckley LB, et al. The pace of shifting climate in marine and terrestrial ecosystems. Science. 2011;334(6056):652-655. doi:10.1126/science.1210288
6. Qian C, Yan Z, Fu C. Climatic changes in the Twenty-four Solar Terms during 1960–2008. Chin Sci Bull. 2012;57(2-3):276-286. doi:10.1007/s11434-011-4724-4
7. Guo J. Data and code for "Climate change is decoupling fixed calendrical knowledge from the natural events it once predicted" [data set]. Zenodo; 2026. https://zenodo.org/records/23591019
8. Kitamura Y. The background of "Atsusa samusa mo higan made" (in Japanese). Kotowaza Kanyoku no Hyakka Jiten; 2024. https://proverb-encyclopedia.com/atusasamusamohiganmade-haikei/. Accessed 24 December 2026.
9. Japan Meteorological Agency. How the mean temperature anomaly of Japan is calculated (in Japanese). https://www.data.jma.go.jp/cpdinfo/temp/clc_jpn.html. Accessed 24 December 2026.
10. Japan Meteorological Agency. Past weather data (in Japanese). https://www.data.jma.go.jp/stats/etrn/. Downloaded 24 and 25 December 2026 and processed by the author.
11. Japan Meteorological Agency. Guidelines for meteorological observation statistics (in Japanese). https://www.data.jma.go.jp/stats/data/kaisetu/shishin/shishin_all.pdf. Accessed 25 December 2026.
12. Meeus J. Astronomical Algorithms. 2nd ed. Richmond, VA: Willmann-Bell; 1998. Chapter 27.
13. Shirai M. Atsusa samusa mo higan made: statistical validation of a Japanese weather proverb across eight stations over 76 years. EarthArXiv; 2026. doi:10.31223/X5XZ0F. Retracted December 2026.

## Table and figure

**Table 1.** Temperature of the higan week in 1901–1930 and 1991–2020, and the day on which the 1901–1930 temperature comes in the 1991–2020 normal. Days are counted from the equinox. CI, confidence interval.

[[Table 1: ../results/table1.md]]

**Figure 1.** Day on which the temperature of the 1901–1930 higan week comes in the 1991–2020 normal, with 95% confidence intervals. Stations run from north to south, and the shaded band is the higan week.

[[Figure 1: ../results/figure1.png]]
