# Performance Metrics

## Purpose
Define the calculations, reference baselines, and comparison rules used to analyze publicly observable content performance.

Apply the methodology to Niche Discovery and Niche Benchmark according to the research objectives and available evidence.

Use the evidence-handling, precision, missing data, and confidence rules defined in `references/data-confidence.md`.

Do not perform editorial interpretation, revenue estimation, or private analytics analysis.

## Contents
1. Analytical Groups
2. Metric Selection
3. Descriptive Statistics
4. Publication Age
5. Performance Metrics
6. Reference Baseline
7. Performance Classification
8. Publishing Frequency
9. Metric Coverage
10. Comparative Analysis
11. Output and Validation

## 1. Analytical Groups
Establish suitable analytical groups before calculating or comparing performance metrics.

Consider:

- Platform.
- Platform publication format.
- Channel or profile.
- Relative audience size.
- Publication age.
- Research period.
- Sample membership and selection method.
- Metric definition and unit.
- Observation dates.

Keep YouTube long-form videos, YouTube Shorts, TikTok videos, and other platform formats separate.

Do not aggregate incompatible metrics or publication formats.

Compare creator sizes within the relevant platform and reference population.

When creator size is used as a grouping criterion, document the grouping method, audience count observations, and relevant limitations.

Do not assign creators with unavailable audience counts to unsupported size groups.

Define analytical groups according to the research scope and evidence availability.

Do not force comparisons between incompatible groups merely to produce aggregate results.

## 2. Metric Selection
Calculate only indicators that:

- Address the research objectives.
- Have sufficient supporting evidence.
- Use compatible metric definitions.
- Can be interpreted meaningfully.

Treat derived indicators as analytical measurements, not official platform analytics.

Do not infer unavailable private analytics from public observations, including:

- Audience retention.
- Watch time.
- Click-through rate.
- Unique viewers.
- Subscriber or follower conversion.
- Revenue.
- Impressions.

### Niche Discovery
Use a reduced metric set appropriate to exploratory research.

Prioritize:

- Sample size.
- Median views for comparable publications.
- Average views per day when appropriate.
- Reference baseline, when sufficient observations exist.
- View-to-audience ratio, when relevant and supported.
- Metric coverage.

Calculate additional indicators only when necessary to support the discovery decision.

### Niche Benchmark
Calculate the relevant indicators supported by the collected evidence.

Do not calculate every available metric solely to fill the report.

## 3. Descriptive Statistics
Prefer medians when describing typical performance.

### Median
Sort valid observations in ascending order.

- For an odd sample size, select the middle value.
- For an even sample size, calculate the arithmetic mean of the two middle values.

### Arithmetic Mean

Mean = Sum of Valid Values / Number of Valid Values

Use the mean when it provides additional analytical value.

Do not assume that the mean represents typical performance when the distribution is strongly influenced by extreme observations.

### Quartiles and Percentiles
Unless otherwise specified, calculate percentiles using inclusive linear interpolation.

Rank Position = 1 + (n - 1) × p

Where:

- n is the number of sorted valid observations.
- p is the desired percentile expressed between 0 and 1.

Interpolate between adjacent observations when the rank position is not an integer.

Calculate the interquartile range:

IQR = Q3 - Q1

Use the interquartile range when the sample supports meaningful interpretation, generally with eight or more comparable observations.

### Relative Interquartile Dispersion

Relative IQR = (Q3 - Q1) / Median

Requirements:

- Sufficient comparable observations.
- Available first and third quartiles.
- Positive median.

Interpret higher values as greater relative dispersion within the observed sample.

Mark the indicator as unavailable when its requirements are not met.

### Sample Requirements
Report the sample size and relevant descriptive statistics.

Use the following operational guidelines:

| Valid observations | Analytical treatment |
| --- | --- |
| Fewer than 3 | Report individual observations rather than aggregate performance statistics. |
| 3 to 4 | Treat aggregate performance statistics as exploratory. |
| 5 or more | Preferred minimum for reference baseline construction. |
| 8 or more | Consider quartiles and dispersion analysis when appropriate. |

These thresholds are operational conventions, not guarantees of statistical representativeness or significance.

Apply sample requirements to the relevant unit of analysis, whether publications, creators, or derived observations.

Do not remove unusually high or low values solely because they are extreme.

Document exclusions based on data validity, eligibility, or comparability.

## 4. Publication Age
Calculate publication age using the publication date and the observation date associated with the metric.

Publication Age = Observation Date - Publication Date

Express age in days.

For timestamp-based observations, calculate elapsed time using compatible timezone information.

For date-only observations, use the calendar-day difference and identify the reduced temporal precision.

Do not substitute the collection date for an unknown historical observation date.

Mark publication age as unavailable when the required dates cannot be reliably established.

Do not calculate age-based rates for observations with non-positive publication age.

### Minimum Age
Define a minimum publication age for baseline inclusion and mature-publication comparisons.

Unless the evidence supports a different threshold, use seven days as a conventional minimum.

Document the selected threshold and its rationale.

Calculate indicators for younger publications when they are relevant to the research objectives, but identify them as immature observations.

Do not include immature observations in mature-publication baselines.

Do not interpret the minimum age threshold as evidence that a publication has completed its distribution lifecycle.

### Age Comparability
Cumulative performance depends on elapsed time and distribution conditions.

When publication ages differ materially:

- Prefer publication groups with comparable age ranges.
- Define and document age bands when useful.
- Consider age-based indicators when appropriate.
- Preserve relevant temporal limitations.

Meeting the minimum age requirement does not establish comparability by itself.

Do not treat age normalization as a substitute for accounting for distribution differences, audience behavior, or changing platform conditions.

## 5. Performance Metrics

### 5.1 Average Views Per Day
Calculate average accumulated views per elapsed day.

Average Views Per Day = Views / Publication Age in Days

Requirements:

- Available view count.
- Valid publication date.
- Valid observation date.
- Positive publication age.

Interpret the result as an average since publication.

Do not describe the result as current viewing velocity or predicted future performance.

Identify immature publications and relevant age-related limitations.

### 5.2 Engagement-to-View Ratios
Calculate relevant public interaction ratios independently.

Like-to-View Ratio = (Likes / Views) × 100

Comment-to-View Ratio = (Comments / Views) × 100

Share-to-View Ratio = (Shares / Views) × 100

Favorite-to-View Ratio = (Favorites / Views) × 100

Requirements:

- Available numerator and denominator.
- Positive view count.
- Compatible metric definitions.
- Suitable observation date alignment.

Report results as percentages.

Do not assume unavailable interaction counts are zero.

These ratios represent recorded interactions relative to recorded views, not the proportion of unique viewers who interacted.

### 5.3 Combined Interaction Ratio
Calculate a combined ratio only when all selected interaction components and the denominator are available and compatible.

Combined Interaction Ratio = (Sum of Selected Interactions / Views) × 100

Document the included interaction types.

Do not compare ratios constructed from different interaction components as equivalent measurements.

Do not describe the result as a standardized platform engagement rate or a percentage of unique engaged viewers.

### 5.4 View-to-Audience Ratio
Contextualize publication views relative to the observed audience size.

View-to-Audience Ratio = Views / Subscribers or Followers

Requirements:

- Available view count.
- Available and positive subscriber or follower count.
- Known and suitable observation dates.

Record the observation date of the audience count.

When historical audience size is unavailable, identify the denominator as the currently observed audience size.

At the creator level, use one of the following methods:

- A comparable view-count baseline divided by the observed audience count.
- The median of valid publication-level view-to-audience ratios.

Document the selected method and apply it consistently across comparable creators.

Do not divide an age-normalized baseline by the audience count and report it as a view-to-audience ratio.

Do not directly compare subscriber-based and follower-based ratios across platforms.

Do not interpret the result as the proportion of subscribers or followers who viewed the publication.

Do not infer unique reach, audience growth, or audience conversion from this indicator.

### 5.5 Median Duration
Calculate the median duration of comparable publications with available duration observations.

Apply the descriptive statistics sample requirements.

Report the result in seconds or an appropriate human-readable duration format.

Keep platform formats separate.

Do not interpret an observed association between duration and performance as evidence of optimal publication duration.

### 5.6 Observed View Growth
When multiple comparable observations of the same publication are available, calculate the change in cumulative views.

Observed View Growth = Later View Count - Earlier View Count

Average Views Added Per Day = Observed View Growth / Elapsed Days Between Observations

Requirements:

- Confirmed publication identity.
- Compatible metric definitions.
- Valid observation dates.
- Positive elapsed time.

Account for rounding, estimation, and other input limitations.

Investigate negative differences before interpreting them as changes in audience behavior.

Do not assume that a difference between rounded counts represents an exact number of views gained or lost.

Distinguish observed growth between snapshots from average views per day since publication.

Do not extrapolate short observation intervals into future performance forecasts.

## 6. Reference Baseline
Establish typical performance using the eligible chronological sample collected for the corresponding analytical group.

Prefer the median view count or another relevant comparable performance indicator.

Baseline = Median of Valid Observations in the Reference Group

Requirements:

- Comparable platform and publication format.
- Comparable publication ages or a justified age-based indicator.
- Documented research period and selection method.
- Sufficient valid observations.
- Suitable metric definitions and observation dates.

Apply the minimum sample requirements defined in section 3.

Treat baselines based on three or four observations as exploratory.

Prefer creator-level baselines for evaluating individual publication performance.

Do not include popularity-selected publications solely because they were selected for their observed performance.

A publication belonging to both sample groups may contribute to the baseline if it independently satisfies chronological sample eligibility.

Evaluate pinned publications according to chronological eligibility.

Exclude immature publications from mature-publication baselines.

Keep extended-period observations identifiable.

Calculate separate baselines when research period extensions, age differences, or distribution conditions materially affect comparability.

A zero baseline may be a valid descriptive statistic but cannot be used as a multiplier denominator.

When a meaningful baseline cannot be established, mark it as unavailable.

For each baseline, preserve:

- Baseline indicator and unit.
- Analytical group.
- Included publications.
- Research period.
- Sample size and coverage.
- Calculation method.
- Precision and confidence.
- Relevant exclusions and limitations.

## 7. Performance Classification
Evaluate publication performance only after establishing a suitable reference baseline.

Preserve the distinction between collection membership and analytical classification.

A popularity-selected publication is a candidate for analysis, not a confirmed high-performing publication.

### Typical Publications
Identify representative examples from valid chronological observations.

Prefer publications whose relevant performance indicators are close to the observed median baseline.

When multiple examples are needed, consider representative observations from the central portion of the distribution when supported by the sample.

Document the selection method and relevant ties.

Do not select typical publications based on subjective impressions, popularity, or editorial characteristics.

Do not classify typical publications when a suitable baseline is unavailable.

### Performance Multiplier

Performance Multiplier = Publication Metric / Reference Baseline Metric

Requirements:

- Available publication metric.
- Available and positive baseline.
- Compatible metric definitions and units.
- Suitable analytical group membership.
- Comparable publication age or justified age-based measurement.

Interpret the multiplier relative to the specific reference baseline.

Example:

| Publication Views | Baseline Views | Multiplier |
| --- | --- | --- |
| 10000 | 10000 | 1.0x |
| 15000 | 10000 | 1.5x |
| 30000 | 10000 | 3.0x |

Values above 1.0 indicate performance above the observed baseline.

Do not interpret values above 1.0 as evidence of statistically significant outperformance.

Use the publication's own creator-level baseline by default.

Use a size-group or niche-level baseline only when cross-creator comparison is intended and the comparison is supported.

Identify the baseline used for every multiplier.

### Notable Outperformance
Define explicit thresholds when classifying notable outperformance.

Unless the research objectives justify a different threshold, use 3.0x as a conventional marker of notable outperformance against a suitable baseline.

Document the selected threshold and identify it as an analytical convention.

Report the actual multiplier, not only the resulting classification.

Do not classify a publication as notably outperforming when baseline limitations or incompatible observations prevent a meaningful comparison.

Qualify classifications based on exploratory baselines or materially uncertain measurements.

Do not interpret the threshold as proof of statistical significance, exceptional market performance, or future success.

### Self-comparison
When evaluating a publication that belongs to its own reference sample, consider a leave-one-out baseline.

A leave-one-out baseline excludes the evaluated publication from the baseline calculation.

Apply the method only when the remaining observations satisfy the minimum sample requirements.

Document whether a shared baseline or a leave-one-out baseline was used.

Apply baseline methods consistently within a comparison group.

Do not combine multipliers calculated using materially different baseline methods in the same ranking without documenting the limitation.

### Analytical Handoff
Provide typical-publication examples and supported outperformance classifications for subsequent editorial analysis.

Preserve the supporting metric records, baseline references, and relevant limitations.

Do not attribute performance differences to editorial or production characteristics during metric calculation.

## 8. Publishing Frequency
Calculate publication frequency when the observed publication history provides sufficient temporal coverage.

Publishing Frequency = Number of Eligible Publications / Observation Period

Express the result using an appropriate time unit, such as publications per week or month.

Use the actual period, time-unit convention, and publication eligibility criteria represented by the collection.

Calculate frequency for a defined research window only when publication coverage within that window is sufficiently complete.

Do not divide the size of an incomplete or capped sample by the entire research window and report the result as observed publishing frequency.

### Publication Interval
When using a limited but consecutive chronological sample, consider observed publication intervals instead.

Median Publication Interval = Median of Time Differences Between Consecutive Eligible Publications

Apply the minimum sample requirements to the number of valid intervals.

Identify gaps, temporal precision, incomplete coverage, and research period extensions.

Do not calculate consecutive intervals from popularity-selected publications.

Keep formats separate when relevant.

Do not treat historical publishing frequency or publication intervals as an automatically recommended production schedule.

## 9. Metric Coverage
Report metric availability for each relevant analytical group.

Metric Coverage = (Number of Valid Observations / Number of Eligible Sample Items) × 100

Calculate coverage only when the number of eligible items is positive.

When no eligible items exist, mark coverage as not applicable.

Define the eligible sample independently of whether the metric is available.

Do not remove items from the coverage denominator solely because their metric values are missing.

For derived indicators, count an observation as valid only when all essential inputs are available and compatible.

Example:

| Metric | Valid Observations | Eligible Items | Coverage |
| --- | --- | --- | --- |
| Views | 10 | 10 | 100% |
| Likes | 8 | 10 | 80% |
| Shares | 4 | 10 | 40% |
| Average Views Per Day | 7 | 10 | 70% |

Report both the percentage and the underlying counts.

Distinguish metric coverage from chronological completeness and market representativeness.

High metric coverage does not establish that the selected sample represents the entire niche.

Consider coverage differences when comparing aggregated metrics.

## 10. Comparative Analysis
Compare indicators within suitable analytical groups.

### Creator Comparison
Consider:

- Relative audience size.
- Platform format.
- Publication age.
- Research period.
- Metric definitions.
- Observation dates.
- Data precision and coverage.
- Sample selection method.

Prefer creator-level summaries before combining results across creators.

Do not compare creator-level baselines derived from incompatible performance indicators.

### Niche-level Aggregation
When combining creator-level observations, document the aggregation method and weighting unit.

By default, give each eligible creator equal weight.

Summarize observed niche-level typical performance using the median of comparable creator-level baselines.

Report:

- Number of eligible creators.
- Number of creators with valid baselines.
- Median, when supported.
- Minimum and maximum.
- Interquartile range, when supported.

Apply descriptive statistics sample requirements to the number of valid creator-level observations.

Do not allow highly active creators to dominate aggregate results unintentionally.

Use publication-weighted aggregation only when the research objectives justify it, and explain the resulting interpretation.

Do not present reference-set aggregates as representative population estimates without supporting evidence.

### Platform Comparison
Preserve separate platform-level metrics and baselines.

Verify metric definitions before comparing measurements across platforms.

Avoid direct comparisons of incompatible metrics.

Preserve separate performance observations for cross-posted publications.

Do not treat duplicate creative content as independent editorial evidence.

Document relevant differences in distribution, audience context, and measurement methodology.

Keep different observation snapshots identifiable.

Do not calculate historical growth from unrelated publications or incompatible snapshots.

## 11. Output and Validation
For each derived indicator, preserve:

- Metric name and definition.
- Calculation method.
- Supporting evidence references.
- Supporting metric references, when applicable.
- Result and unit.
- Analytical group.
- Relevant creator and publication references.
- Sample size.
- Eligible sample size and coverage, when applicable.
- Baseline reference, when applicable.
- Precision classification.
- Confidence level.
- Material assumptions and limitations.

Assign precision and confidence according to the corresponding methodology defined in `references/data-confidence.md`.

Use the canonical structured profile schema defined in `SKILL.md`.

Do not introduce undocumented schema fields.

Do not introduce undocumented schema fields or independent metric schemas.

Before completing the analysis, verify:

- Essential inputs are available.
- Denominators are valid and positive.
- Metric definitions and units are compatible.
- Observation dates and publication ages are suitable.
- Analytical groups are documented.
- Sample size and coverage are represented correctly.
- Missing values are excluded appropriately.
- Duplicate sample memberships do not inflate sample sizes.
- Baselines are constructed from eligible observations.
- Performance classifications reference suitable baselines.
- Results do not imply unsupported numerical precision.
- Analytical conclusions remain distinct from hypotheses and recommendations.

Do not interpret correlation as causation.

Do not guarantee future performance.