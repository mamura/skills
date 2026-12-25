# Data Confidence

## Purpose

Define common evidence-handling, precision, normalization, and confidence rules for Niche Discovery and Niche Benchmark.

Apply these rules throughout research, collection, analysis, and report generation, regardless of platform or data source.

## Contents

1. Evidence Types
2. Source Evaluation
3. Evidence Traceability
4. Data Precision
5. Confidence Levels
6. Data Normalization
7. Missing Data
8. Conflicting Observations
9. Sample Coverage and Bias
10. Confidence in Analytical Conclusions
11. Validation

## 1. Evidence Types

Distinguish the nature of each observation or conclusion.

| Type | Description |
| --- | --- |
| Observed | Information directly obtained from an accessible source. |
| Reported | Information stated by a creator or source but not independently verified. |
| Derived | Information calculated from documented observations. |
| Inferred | Interpretation supported by indirect evidence. |
| Assumption | A premise adopted because relevant information is unavailable or undecided. |
| User-provided | Information supplied directly by the user. |
| Recommendation | A proposed course of action based on the available evidence. |

Do not present interpretations, assumptions, or recommendations as directly observed facts.

Treat user-provided decisions as confirmed decisions when explicitly stated, but do not automatically treat user-provided factual claims as independently verified information.

When the user supplies links, screenshots, or exported data in place of a source that could not be accessed, record them as user-provided evidence. Preserve their origin and date when known, and assign confidence according to their content, completeness, and verifiability.

## 2. Source Evaluation

Evaluate sources according to their suitability for the specific observation.

Consider:

- Authority and proximity to the original information.
- Verification and transparency.
- Data freshness.
- Completeness.
- Metric definitions.
- Independence from other sources.
- Potential bias or commercial interests.

Prefer primary sources for direct observations and official requirements.

Use reputable secondary sources when primary information is unavailable or insufficient.

Treat search snippets, indexed pages, creator claims, and third-party estimates according to their actual evidentiary value.

Do not assume that multiple sources are independent when they reproduce information from the same origin.

An authoritative source does not guarantee that every observation is complete, current, or applicable to the research scope.

## 3. Evidence Traceability

For each relevant observation, preserve:

- Source reference or URL.
- Collection date.
- Observation or snapshot date, when available.
- Original observed value.
- Metric definition or relevant context.
- Evidence type.
- Precision classification, when applicable.
- Confidence level.
- Inspection method, when relevant.
- Access context, when known (for example, login state, region, and tool used).
- Important limitations.

Distinguish:

- Collection date: when the information was retrieved.
- Observation date: when the reported value was measured or recorded.
- Publication date: when the content was published.

Do not substitute the collection date for an unknown historical snapshot date.

When a value is observed directly on a current platform page, use the collection date as the observation date unless the source indicates otherwise.

Preserve individual observation dates when collecting metrics from different sources or snapshots.

### Policy and requirement evidence

Record the verification date and the applicable region for policy-related evidence.

Assign each requirement or policy one of these verification statuses:

| Status | Description |
| --- | --- |
| Verified | Confirmed in an official source, with the verification date and applicable region recorded. |
| Unverified | Could not be confirmed. Provide the official source where it can be verified, when available. |

Do not present a requirement from memory, a third-party summary, or an outdated page as verified.

## 4. Data Precision

Classify quantitative observations using the following precision tags.

| Precision | Description |
| --- | --- |
| Exact | A numerical value presented without visible rounding or estimation. |
| Rounded | A value displayed or documented with reduced numerical precision. |
| Estimated | A value produced through approximation, inference, or an estimation method. |
| Unavailable | A value that could not be obtained or verified. |

Exact describes the precision of the reported value, not its guaranteed factual accuracy.

For example:

| Original value | Normalized value | Precision |
| --- | --- | --- |
| 12,438 | 12438 | Exact |
| 12.4K | 12400 | Rounded |
| 1.2M | 1200000 | Rounded |
| Approximately 20,000 | 20000 | Estimated |
| Hidden or unavailable | null | Unavailable |

Do not invent additional precision when normalizing rounded values.

Record an implied numerical range only when the applicable rounding method is known. Platforms may round to the nearest value or truncate (round down), and the resulting range differs. Verify the documented method before calculating a range.

Do not assign numerical precision tags to qualitative observations when they are not applicable.

Classify the precision of derived values according to the precision of their inputs, the calculation method, and any rounding applied to the result.

Do not assign greater precision than the underlying evidence supports.

A value calculated from a sample, such as a typical-performance baseline, is reported as derived together with its sample size.

## 5. Confidence Levels

Assign confidence at the observation or conclusion level.

| Level | Description |
| --- | --- |
| High | Supported by directly verifiable, relevant, sufficiently current, and reliable evidence. |
| Medium | Supported by useful evidence with material limitations, incomplete verification, or indirect observations. |
| Low | Supported by weak, outdated, ambiguous, or substantially incomplete evidence. |
| Unknown | Insufficient evidence to establish a meaningful confidence assessment. |

Use confidence levels independently from numerical precision.

A rounded value may have high confidence.

An exact reported value may have low confidence.

Consider the following factors when assigning confidence:

- Source reliability.
- Directness of the evidence.
- Applicability to the research scope.
- Data freshness.
- Agreement between independent observations.
- Completeness and coverage.
- Relevant contradictions or limitations.

Do not assign high confidence solely because a source is official.

Explain material limitations that influence the assigned confidence.

Do not assign arbitrary numerical confidence percentages.

### Typical starting points

Use the table as a starting point for the evidence type and source, then adjust the level using the factors above and document the reason for any adjustment.

| Evidence | Typical starting level | Main adjustments |
| --- | --- | --- |
| Value read directly from an official platform page on the collection date | High | Lower when the page showed incomplete or ambiguous data, or when the metric definition is unclear. |
| Value from an authorized API or integration | High | Lower when the access scope or the metric definition is unclear. |
| Value from a third-party analytics service with a known snapshot date | Medium | Lower when the snapshot is old, the method is opaque, or the value conflicts with direct observations. |
| Value from a search snippet or an indexed page with no snapshot date | Low | Raise only after confirming it against a primary source. |
| Claim made by a creator or source, not independently verified | Low | Raise when independently confirmed. |
| User-provided data | Depends on content | Assess completeness and verifiability, and do not treat claims as verified by default. |
| Estimate or inference | Low to medium | Depends on the method, the evidence behind it, and the sample size. |
| Official policy or eligibility requirement with a recorded verification date and region | High | Lower when the page is old, region-specific information is missing, or the wording is ambiguous. |

### Freshness

Judge freshness relative to how quickly each kind of data changes.

| Data type | Volatility | Implication |
| --- | --- | --- |
| Public counts (views, likes, comments, subscribers, followers) | High | Record collection and observation dates. Prefer comparable snapshots and publication ages. Apply age-based normalization following `references/metrics.md`, without treating normalization as a substitute for comparability. |
| Publication metadata (title, date, duration, format) | Low | Content may still be edited, removed, or reclassified. Verify when it is critical. |
| Platform policies and eligibility requirements | Medium | Verify against current official sources and record the date. Re-verify when they matter to a conclusion. |
| Third-party analytics snapshots | Varies | Check the snapshot date and do not treat the value as current without it. |

### Confidence of derived values

Evaluate derived values according to:

- Confidence of essential input observations.
- Validity of the calculation method.
- Comparability of the underlying data.
- Sample size and coverage.
- Relevant assumptions and limitations.

Do not assign high confidence to a calculation that materially depends on unreliable inputs.

Independent and consistent observations may strengthen an analytical conclusion.

Report the sample size when applicable.

## 6. Data Normalization

Normalize observations without changing their meaning.

- Preserve original source values.
- Use consistent numerical units.
- Convert durations to seconds when supported.
- Use ISO 8601 for dates and timestamps when sufficient information is available.
- Preserve timezone information when provided.
- Preserve date-only values without inventing timestamps.
- Identify rounded and estimated values.
- Distinguish unavailable values from actual zero values.
- Preserve differences between source-specific metric definitions.

When only relative publication dates are available, preserve the original expression.

Derive an approximate date or date range only when the observation date and relative-date precision support it.

Mark derived dates as estimated.

Do not invent exact dates from approximate expressions.

Leave analytical calculations and indicator definitions to `references/metrics.md`.

## 7. Missing Data

Never fabricate information to complete a record.

Represent missing quantitative values as null in structured data.

Distinguish missing-data reasons when known:

- Not publicly available.
- Hidden by the platform or creator.
- Not provided by the source.
- Access restricted (including login or verification requirements).
- Not successfully retrieved.
- Not applicable.
- Unknown.

Do not interpret unavailable values as zero.

Do not infer missing metrics from unrelated indicators.

Do not infer private analytics from publicly available engagement measurements.

Exclude unavailable values from calculations that require them, following `references/metrics.md`.

Report the resulting metric coverage and limitations.

## 8. Conflicting Observations

When sources provide different values:

1. Verify that the observations refer to the same entity and metric.
2. Compare their observation dates.
3. Verify metric definitions and numerical precision.
4. Evaluate source reliability and relevance.
5. Determine whether the difference represents normal change over time or an unresolved conflict.

Observations from different dates are not necessarily contradictory.

Prefer the observation most suitable for the intended analysis.

Preserve competing observations when materially relevant.

Document the reason for selecting one observation over another.

Do not average conflicting values merely to produce a single result.

When a conflict cannot be resolved:

- Preserve the conflicting observations.
- Mark the conflict as unresolved.
- Reduce confidence when appropriate.
- Avoid conclusions that depend on resolving the conflict.

## 9. Sample Coverage and Bias

Evaluate the limitations of the collected sample.

Consider:

- Number of observed creators and publications.
- Representation of different channel or profile sizes.
- Coverage of relevant formats.
- Research period and publication age.
- Metric availability.
- Selection methods.
- Geographic and language coverage.
- Search and recommendation bias.
- Survivorship bias.
- Availability and access limitations.
- Duplicate or cross-posted creative content.

Report coverage separately for relevant metrics and analytical groups.

Do not treat missing observations as evidence of absence.

Do not generalize findings from a selected sample to the entire niche without sufficient supporting evidence.

Distinguish exploratory observations from findings supported by broader and more consistent evidence.

## 10. Confidence in Analytical Conclusions

Evaluate the confidence of analytical conclusions separately from the confidence of individual observations.

Consider:

- Quality of the underlying evidence.
- Number of relevant observations.
- Sample diversity and coverage.
- Comparability of observations.
- Consistency across independent sources.
- Validity of the analytical method.
- Dependence on assumptions or indirect evidence.

Reliable individual observations do not automatically support reliable generalizations.

Do not allow strong evidence in unrelated dimensions to compensate for missing evidence required by a conclusion.

When evaluating niche criteria, keep the criterion rating separate from its confidence level.

For example:

| Criterion | Rating | Confidence |
| --- | --- | --- |
| Audience Demand | High | Medium |
| Production Feasibility | Medium | High |
| Monetization Potential | Unknown | Unknown |

Distinguish quantitative findings, qualitative interpretations, and recommendations.

Describe hypotheses as hypotheses, even when they are supported by strong evidence.

Do not interpret correlation as causation.

Evaluate recommendation confidence according to the reliability of the findings and assumptions that materially influence the recommendation.

Identify critical uncertainties and explain how they may affect the recommendation.

State the conditions or evidence that would change it.

When evidence is insufficient, narrow the conclusion, reduce its confidence, or mark it as unknown.

## 11. Validation

Before using collected evidence in the final outputs, verify:

- Sources are identifiable.
- Relevant collection and observation dates are recorded.
- Numerical precision is preserved, and derived values do not imply more precision than their inputs.
- Missing values are not represented as zero.
- Evidence types are correctly distinguished.
- Confidence levels reflect the available evidence and the freshness of each data type.
- Policy and requirement evidence has a verification status, date, and region.
- User-provided evidence is identified as such.
- Conflicts and limitations are documented.
- Analytical conclusions are supported by their underlying observations.
- Recommendations remain distinct from confirmed facts and user decisions.

Follow the structured output schema defined in `references/report-template.md`.

Do not create independent evidence or report schemas within this reference.