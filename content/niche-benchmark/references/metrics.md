# Performance Metrics

## Purpose

Define the calculations and comparison rules used to analyze publicly observable content performance.

Apply these metrics to Niche Discovery and Niche Benchmark according to the available evidence and required research depth.

Use `references/data-confidence.md` for evidence handling, precision, missing values, and confidence assessment.

## Contents

1. Analytical Groups
2. Metric Selection
3. Descriptive Statistics
4. Publication Age
5. Performance Metrics
6. Reference Baseline
7. High-performing Publications
8. Publishing Frequency
9. Metric Coverage
10. Comparative Analysis
11. Interpretation and Validation

## 1. Analytical Groups

Establish comparable groups before calculating performance metrics.

Consider:

- Platform.
- Platform content format.
- Channel or profile.
- Relative audience size.
- Publication age.
- Research period.
- Sample group.
- Metric definition.
- Observation dates.

Keep YouTube long-form videos, YouTube Shorts, TikTok videos, and other platform formats separate.

Do not aggregate incompatible metric definitions.

Document grouping criteria and relevant comparison limitations.

## 2. Metric Selection

Calculate only indicators that:

- Address the research objectives.
- Have sufficient supporting data.
- Can be interpreted meaningfully.
- Use documented and comparable metric definitions.

Do not calculate private analytics from public observations.

Do not infer:

- Audience retention.
- Watch time.
- Click-through rate.
- Unique viewers.
- Subscriber conversion.
- Revenue.
- Impressions.

Treat all derived indicators as analytical observations rather than official platform analytics.

### Metric set by operating mode

In Niche Benchmark mode, calculate the metrics that the collected evidence supports.

In Niche Discovery mode, use a reduced set, because the collection is limited. Calculate only:

- Sample size and median views (or average views per day when ages differ materially).
- The reference baseline, when enough comparable observations exist.
- The view-to-audience ratio, when audience counts are available.
- Metric coverage.

Add other indicators only when they are necessary to support the discovery decision.

## 3. Descriptive Statistics

Prefer medians when describing typical performance.

Calculate the median by sorting valid observations:

- For an odd sample size, select the middle value.
- For an even sample size, calculate the average of the two middle values.

Calculate the arithmetic mean when it provides additional analytical value.

Mean = sum of valid values / number of valid values

Report relevant descriptive statistics:

- Sample size.
- Median.
- Mean, when useful.
- Minimum and maximum.
- Interquartile range, when the sample supports meaningful interpretation (generally eight or more observations).

### Quartiles and percentiles

When reporting quartiles or percentiles, document the calculation method.

Unless otherwise specified, use inclusive linear interpolation:

Rank position = 1 + (n - 1) × p

Where:

- n is the number of sorted observations.
- p is the desired percentile expressed between 0 and 1.

Interpolate between adjacent observations when the rank position is not an integer.

Calculate the interquartile range as:

IQR = Q3 - Q1

### Relative interquartile dispersion

Calculate relative interquartile dispersion when appropriate.

Relative IQR = (Q3 - Q1) / Median

Requirements:

- Sufficient comparable observations.
- Available first and third quartiles.
- Positive median.

Mark the indicator as unavailable when these requirements are not met.

Interpret higher values as greater relative dispersion within the observed sample.

### Sample requirements

Do not remove unusually high or low observations without a documented reason.

Do not calculate aggregate performance statistics from fewer than three comparable observations.

Treat samples of three or four observations as exploratory and identify their limitations.

Prefer five or more comparable observations when establishing a reference baseline.

These sample sizes are operational guidelines, not guarantees of statistical representativeness.

## 4. Publication Age

Calculate publication age using the publication date and the observation date associated with the metric.

Publication Age = Observation Date - Publication Date

Express age in days.

Use the observation date as defined in `references/data-confidence.md`. For a value read directly from a current platform page, the observation date is the collection date. For a value from a secondary source, use the snapshot date of that source.

For timestamps, calculate elapsed time using consistent timezones.

For date-only observations, use the calendar-day difference and identify the reduced temporal precision.

When the required dates are unavailable, ambiguous, or incompatible, mark publication age as unavailable.

Do not substitute an unknown snapshot date of a secondary source with the collection date.

Do not calculate age-based metrics for publications with a non-positive age.

Account for publication age when comparing cumulative performance.

Age normalization does not eliminate differences in distribution patterns, audience behavior, or platform conditions.

### Minimum age

Views accumulate unevenly, and very recent publications can produce unstable age-based values.

Define a minimum age for inclusion in age-based comparisons and baselines, and document it. Unless the evidence supports a different value, use 7 days as a conventional minimum.

Calculate indicators for publications below the minimum age only when needed, and flag them as immature. Do not include them in baselines or in comparisons with mature publications.

### Age bands

When publication ages in a group differ materially, compare publications within bands of similar age instead of relying only on age-based averages.

Document the bands used.

## 5. Performance Metrics

### 5.1 Average Views Per Day

Estimate the average accumulated views per elapsed day.

Average Views Per Day = Views / Publication Age in Days

Requirements:

- Available view count.
- Valid publication date.
- Valid observation date.
- Positive publication age.

Interpret this metric as an average since publication.

Do not describe it as current viewing velocity or a forecast of future views.

Flag very recent publications and avoid comparing them directly with mature publications without appropriate context.

### 5.2 Engagement-to-View Ratios

Calculate relevant public interaction ratios.

Like-to-View Ratio = (Likes / Views) × 100

Comment-to-View Ratio = (Comments / Views) × 100

Share-to-View Ratio = (Shares / Views) × 100

Favorite-to-View Ratio = (Favorites / Views) × 100

Requirements:

- Available numerator and denominator.
- Positive view count.
- Compatible metric definitions.
- Comparable observation dates.

Calculate each ratio independently.

Do not assume that a missing interaction count is zero.

Report results as percentages.

A ratio represents recorded interactions relative to recorded views. It does not represent the percentage of unique viewers who interacted.

### 5.3 Combined Interaction Ratio

Calculate a combined interaction ratio only when all required components are available and comparable.

Combined Interaction Ratio = (Sum of Selected Interactions / Views) × 100

Document which interaction types are included.

For example:

- Likes and comments.
- Likes, comments, and shares.

Do not compare combined ratios that use different interaction components.

Do not describe the result as a standardized platform engagement rate.

### 5.4 View-to-Audience Ratio

Contextualize publication reach relative to the observed audience size.

View-to-Audience Ratio = Views / Subscribers or Followers

Requirements:

- Available view count.
- Available and positive subscriber or follower count.
- Known observation dates.

Record the observation date of the audience count.

When historical audience size is unavailable, identify the denominator as the currently observed audience size.

At the channel or profile level, calculate the ratio as the reference baseline views divided by the audience count, or as the median of the publication-level ratios. Document which method was used and keep it consistent across creators.

Subscribers and followers are different audience measures. Do not compare this ratio directly between platforms.

Do not interpret this ratio as the percentage of subscribers or followers who viewed the publication.

Do not infer audience growth, subscriber conversion, or unique reach from this indicator.

### 5.5 Median Duration

Calculate the median duration of comparable publications with available duration values.

Report the result in seconds or an appropriate human-readable duration format.

Keep platform formats separate.

Do not interpret an observed association between duration and performance as evidence of an optimal duration.

### 5.6 Observed View Growth

When multiple comparable snapshots of the same publication are available, calculate the difference in cumulative views.

Observed View Growth = Later View Count - Earlier View Count

Average Views Added Per Day = Observed View Growth / Elapsed Days Between Snapshots

Verify:

- Publication identity.
- Compatible metric definitions.
- Valid observation dates.
- Positive elapsed time.

Investigate negative differences before interpreting them as performance changes.

Do not confuse observed growth between snapshots with average views per day since publication.

## 6. Reference Baseline

Establish typical performance using the chronological sample defined by the platform collection reference.

Prefer the median view count or another relevant comparable performance metric.

Baseline = Median of Valid Observations in the Reference Group

Requirements:

- Comparable platform and format.
- Comparable publication ages or a suitable age-based metric.
- Documented research period.
- Documented sample selection method.
- Sufficient valid observations (preferably five or more, as defined in section 3).

When publication ages differ materially:

- Prefer groups of publications with comparable age ranges.
- Use average views per day when appropriate, documenting its limitations.
- Exclude immature publications according to the minimum age defined for the analysis.

Meeting the minimum age does not establish comparability by itself.

Document the selected baseline methodology.

Do not include popularity-selected observations solely because they are high-performing.

A publication may be included when it independently belongs to the chronological sample.

Exclude pinned publications that fall outside the chronological sample, and flag pinned publications that fall inside it.

Keep extended-period observations identifiable and calculate a separate baseline when the extension materially affects comparability.

If a meaningful baseline cannot be established, mark it as unavailable.

Identify the metric, sample size, research period, and confidence of every baseline.

## 7. High-performing Publications

Compare publications against a suitable reference baseline.

### Performance Multiplier

Performance Multiplier = Publication Metric / Reference Baseline Metric

Requirements:

- Available publication metric.
- Available and positive baseline.
- Compatible metrics and comparison groups.

Interpret the result as relative performance against the observed reference group.

For example:

| Publication Views | Baseline Views | Multiplier |
| --- | --- | --- |
| 10000 | 10000 | 1.0x |
| 15000 | 10000 | 1.5x |
| 30000 | 10000 | 3.0x |

Values above 1.0 indicate performance above the observed baseline.

Do not interpret a multiplier above 1.0 as proof of statistically significant outperformance.

By default, calculate the multiplier against the baseline of the publication's own channel or profile. Use a baseline from a size group or from the whole niche only to compare across creators, and identify which baseline was used.

Define any additional outperformance threshold explicitly and explain its analytical purpose. Unless the research objectives justify another threshold, use 3.0x as a conventional marker of notable outperformance, state that it is a convention, and always report the multiplier itself.

When evaluating a publication that belongs to the reference sample, consider a leave-one-out baseline to reduce self-comparison bias, especially in small samples.

Apply this method only when the remaining observations satisfy the minimum sample requirements defined in section 3.

Document whether a shared or leave-one-out baseline was used.

Do not combine multipliers calculated using different baseline methods in the same ranking without documenting the limitation.

Do not compare raw view multipliers from publications with materially different ages unless comparability has been established.

### Interpretation

Investigate whether high-performing publications share observable characteristics.

Consider:

- Topic.
- Platform format.
- Editorial format.
- Publication age.
- Duration.
- Relevant distribution context.
- Available interaction indicators.

Leave editorial pattern analysis to `references/content-patterns.md`.

Do not attribute performance differences to a specific characteristic without sufficient evidence.

## 8. Publishing Frequency

Calculate publication frequency when the observed publication history provides sufficient temporal coverage.

Publishing Frequency = Number of Eligible Publications / Observation Period

Express the result using an appropriate time unit:

- Publications per week.
- Publications per month.

Use the actual period and eligibility criteria represented by the collected sample.

Calculate frequency from a defined research window only when publication coverage within that window is sufficiently complete.

When using a limited chronological sample, report the observed publication interval instead.

Median Publication Interval = Median of Time Differences Between Consecutive Eligible Publications

Keep formats separate when relevant.

Identify gaps, incomplete coverage, and extended research periods.

Do not treat historical publishing frequency as an automatically recommended publishing schedule.

## 9. Metric Coverage

Report metric availability for each analytical group.

Metric Coverage = (Number of Valid Observations / Number of Eligible Sample Items) × 100

Calculate metric coverage only when the number of eligible sample items is greater than zero.

When no eligible items exist, mark coverage as not applicable rather than reporting zero percent.

For derived indicators, count an observation as valid only when all required inputs are available and compatible.

For example:

| Metric | Valid Observations | Eligible Sample | Coverage |
| --- | --- | --- | --- |
| Views | 10 | 10 | 100% |
| Likes | 8 | 10 | 80% |
| Shares | 4 | 10 | 40% |
| Average Views Per Day | 7 | 10 | 70% |

Report both the coverage percentage and the underlying counts.

Distinguish metric coverage from market representativeness.

High metric coverage does not imply that the selected sample represents the entire niche.

Do not compare aggregated metrics without considering differences in their coverage.

## 10. Comparative Analysis

Compare indicators within suitable analytical groups.

When comparing creators:

- Consider channel or profile size.
- Use comparable formats and publication ages.
- Compare similar research periods.
- Account for metric availability and precision.
- Prefer creator-level summaries before combining results.

When combining creator-level observations, document whether each creator or each publication receives equal weight.

By default, give each creator equal weight. Summarize niche-level typical performance as the median of the creator-level baselines, and report the number of creators, the minimum and maximum, and the interquartile range when eight or more creators are available. Apply the minimum sample guidance in section 3 to the number of creators.

Avoid allowing highly active creators to dominate aggregate results unintentionally.

When comparing platforms:

- Preserve separate platform-level metrics.
- Verify metric definitions.
- Avoid direct comparisons of incompatible measurements.
- Distinguish cross-posted publications from independent creative content.
- Document important differences in distribution and audience context.

Keep observations from different snapshots identifiable.

Do not calculate historical growth from unrelated publications or incompatible snapshots.

## 11. Interpretation and Validation

For every derived indicator, preserve:

- Metric name and definition.
- Calculation method.
- Input evidence references.
- Result and unit.
- Analytical group.
- Sample size, when applicable.
- Metric coverage, when applicable.
- Precision classification.
- Confidence level.
- Important assumptions and limitations.

Assign the precision classification and confidence level of a derived indicator according to the derived-value rules in `references/data-confidence.md`.

Before completing the analysis, verify that:

- Required inputs are available.
- Denominators are valid and positive.
- Metric definitions are compatible.
- Duplicate publications are not counted multiple times.
- Sample selection bias is identified.
- Missing values are excluded appropriately.
- Results do not imply unsupported numerical precision.
- Comparisons account for relevant differences.
- Analytical conclusions remain distinct from hypotheses and recommendations.

Do not treat correlation as causation.

Do not guarantee future publication performance.

Follow the structured output schema defined in `references/report-template.md`.