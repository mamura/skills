# Data Confidence

## Purpose
Define common evidence-handling, traceability, precision, normalization, and confidence rules for Niche Discovery and Niche Benchmark.

Apply these rules throughout research, collection, analysis, evidence reuse, and report generation, regardless of platform or data source.

Keep evidence evaluation independent of platform-specific collection procedures and analytical calculation methods.

## Contents
1. Evidence Classification
2. Source Evaluation
3. Evidence Traceability
4. Data Precision
5. Confidence Levels
6. Data Normalization
7. Missing Data
8. Conflicting Observations
9. Sample Coverage and Bias
10. Confidence in Analytical Conclusions
11. Evidence Reuse
12. Validation

## 1. Evidence Classification
Distinguish source type, evidence type, numerical precision, and confidence.

A source identifies the origin of information. An evidence type describes the nature of an observation, claim, or conclusion.

Do not determine evidence type, precision, or confidence solely from source type.

### Evidence Types
Use the following evidence types:

| Type | Description |
| --- | --- |
| `observed` | Information directly observed in an accessible source. |
| `reported` | A factual claim stated by a source but not independently established. |
| `derived` | Information calculated or transformed from documented inputs. |
| `inferred` | An interpretation supported by indirect evidence. |
| `assumption` | A premise adopted because relevant information is unavailable or undecided. |
| `user_provided` | Information supplied directly by the user. |
| `recommendation` | A proposed course of action based on available evidence and assumptions. |

Classify the actual claim being recorded, not merely the mechanism through which it was obtained.

Directly observing a creator's statement establishes that the statement was made, not that its underlying claim is true.

Do not present interpretations, assumptions, or recommendations as directly observed facts.

Do not change an evidence type merely because its confidence increases.

Record independently verified information as a separate supporting observation when appropriate.

### User-provided Evidence
Distinguish:

- Explicit user decisions.
- User preferences and constraints.
- Factual claims supplied by the user.
- User-provided reference material.

Treat explicitly stated decisions as confirmed user decisions.

Do not automatically treat user-provided factual claims as independently verified information.

When the user supplies screenshots, exported data, or other material, preserve its origin, context, and relevant dates when known.

A user-provided link is a discovery or access mechanism. Evidence independently retrieved from that link must be classified according to its actual source and nature.

Assign confidence according to the content, completeness, provenance, and verifiability of the supplied information.

## 2. Source Evaluation
Evaluate sources according to their suitability for the specific observation or claim.

Consider:

- Authority and proximity to the original information.
- Transparency and verifiability.
- Data freshness.
- Completeness and access scope.
- Metric definitions.
- Independence from other sources.
- Potential bias or commercial interests.
- Relevance to the research scope.

Prefer primary sources for direct platform observations and authoritative sources for official requirements.

Consider suitable secondary sources when primary information is unavailable or insufficient.

Evaluate search snippets, indexed pages, creator claims, and third-party estimates according to their actual evidentiary value.

Distinguish the original source from intermediaries that reproduce, summarize, or transform its information.

Do not treat multiple sources as independent when they rely on the same underlying observation.

Do not assume that a primary or authoritative source guarantees completeness, freshness, accuracy, or applicability to the research scope.

## 3. Evidence Traceability
For each relevant observation, preserve:

- Subject or entity being described.
- Observed field or claim.
- Source reference.
- Collection date.
- Observation or snapshot date, when available.
- Original observed value.
- Normalized value, when applicable.
- Unit and metric definition, when relevant.
- Evidence type.
- Precision classification, when applicable.
- Confidence level.
- Inspection method and coverage, when relevant.
- Known access context.
- Material limitations.

Preserve stable references between evidence records, sources, subjects, and dependent findings.

For derived values and analytical conclusions, identify the supporting evidence, relevant assumptions, and calculation or evaluation method.

Do not overwrite original evidence when creating normalized or derived information.

### Temporal Context
Distinguish:

| Date | Meaning |
| --- | --- |
| Publication date | When the content was published. |
| Observation date | When the reported value was measured or recorded. |
| Collection date | When the information was retrieved. |
| Verification date | When a requirement or factual claim was checked against a suitable source. |

When a value is directly observed on a current platform page, use the collection date as the observation date unless the source indicates a different snapshot date.

Do not substitute the collection date for an unknown historical observation date.

Preserve individual observation dates when metrics originate from different snapshots.

A new collection date does not make an older observation current.

### Policy and Requirement Evidence
Use the following verification statuses:

| Status | Description |
| --- | --- |
| `verified` | The stated requirement has been confirmed against an applicable official source. |
| `unverified` | The requirement could not be confirmed against an applicable official source. |

For verified requirements, record the official source, verification date, and documented geographic applicability.

When relevant, preserve the effective date separately from the verification date.

Distinguish globally applicable requirements from region-specific requirements.

Do not assume global applicability when geographic scope is unclear.

Keep verification of a requirement separate from its applicability to a particular creator.

A verified requirement does not establish that the creator meets it or is eligible for monetization.

When the creator's applicable region is unknown, leave creator-specific eligibility unresolved.

Do not present requirements from memory, unofficial summaries, or superseded documentation as verified current requirements.

When verification is unsuccessful, identify the official verification source when available and explain the remaining uncertainty.

## 4. Data Precision
Classify quantitative values using the following precision tags:

| Precision | Description |
| --- | --- |
| `exact` | A numerical value presented or calculated without known rounding or approximation. |
| `rounded` | A value displayed or calculated with reduced numerical precision. |
| `estimated` | A value produced through approximation, estimation, or assumptions. |
| `unavailable` | A relevant quantitative value that could not be reliably obtained. |

Use `null` for precision when a numerical precision classification is not applicable.

Exact describes numerical precision, not guaranteed factual accuracy.

Examples:

| Original value | Normalized value | Precision |
| --- | --- | --- |
| 12,438 | 12438 | `exact` |
| 12.4K | 12400 | `rounded` |
| 1.2M | 1200000 | `rounded` |
| Approximately 20,000 | 20000 | `estimated` |
| Hidden view count | null | `unavailable` |

Do not invent additional precision when normalizing rounded or estimated values.

Treat normalized rounded values as numerical representations of the displayed values, not reconstructed exact counts.

Record an implied numerical range only when the relevant rounding or truncation behavior is known.

Do not assume that a platform rounds to the nearest displayed value.

### Derived Precision
Evaluate the precision of a derived value according to:

- Precision of its essential inputs.
- Calculation or transformation method.
- Relevant assumptions.
- Rounding applied to the result.

Do not assign greater precision than the underlying evidence and calculation method support.

Distinguish numerical rounding applied for presentation from uncertainty in the underlying inputs.

A statistic calculated from exact observations may be numerically exact for the collected sample without being representative of the entire population.

Do not classify a sample statistic as estimated solely because its sample is limited.

When a value is used to estimate an unknown population parameter or an unobserved quantity, classify it according to the estimation method.

Report sample size and coverage separately from numerical precision.

## 5. Confidence Levels
Assign confidence at the individual observation, claim, or conclusion level.

| Level | Description |
| --- | --- |
| `high` | Supported by directly verifiable, relevant, sufficiently current, and reliable evidence. |
| `medium` | Supported by useful evidence with material limitations, incomplete verification, or indirect observations. |
| `low` | Supported by weak, outdated, ambiguous, or substantially incomplete evidence. |
| `unknown` | Insufficient evidence to establish a meaningful confidence assessment. |

Evaluate confidence independently of numerical precision.

A rounded value may have high confidence. An exact reported value may have low confidence.

Consider:

- Reliability of the source.
- Directness of the supporting evidence.
- Applicability to the research scope.
- Freshness of the observation.
- Consistency between independent observations.
- Completeness and coverage.
- Relevant contradictions and limitations.

Do not assign high confidence solely because a source is official.

Explain limitations that materially influence confidence.

Do not assign arbitrary numerical confidence percentages.

### Starting Points
Use the following as initial confidence guidance, not mandatory assignments.

| Evidence | Typical starting level |
| --- | --- |
| Current observation from an official platform page | High |
| Observation from an authorized integration with documented scope and metric definition | High |
| Third-party observation with a known snapshot date and transparent methodology | Medium |
| Search snippet or indexed observation without a known snapshot date | Low |
| Unverified factual claim from a creator or other source | Low |
| User-provided information | Depends on provenance and verifiability |
| Estimate or inference | Depends on method and supporting evidence |
| Official requirement with confirmed scope and verification date | High |

Adjust the initial level according to the evidence evaluation factors.

Do not use the starting level as a substitute for evaluating the observation itself.

### Freshness
Evaluate freshness according to the nature and intended use of the information.

| Data type | Freshness considerations |
| --- | --- |
| Public engagement and audience counts | Frequently changing. Preserve observation dates and assess snapshot comparability. |
| Publication metadata | Generally more stable, but may be edited, removed, or reclassified. |
| Platform policies and eligibility requirements | Verify against applicable official documentation when material to a conclusion. |
| Third-party analytics | Evaluate the original snapshot date and update methodology. |
| Trend observations | Evaluate the applicable research period, region, and duration of the observed trend. |
| Creator-provided constraints and preferences | Confirm that previously supplied information remains applicable when materially relevant. |

Do not apply a universal expiration period to all evidence.

Re-verify information when its age, volatility, or importance could materially affect the research conclusions.

## 6. Data Normalization
Normalize observations without changing their meaning.

- Preserve original source values and units.
- Use consistent numerical representations.
- Convert durations to seconds when supported by the available information.
- Use ISO 8601 for dates and timestamps when sufficient information exists.
- Preserve timezone information when provided.
- Preserve date-only values without inventing timestamps.
- Respect relevant locale-specific number and date formats.
- Identify rounded and estimated values.
- Distinguish unavailable values from actual zero values.
- Preserve differences between source-specific metric definitions.

Do not normalize values when their units, meaning, or notation cannot be determined reliably.

When only a relative publication date is available, preserve the original expression.

Derive an approximate date or date range only when the observation date and original expression support the conversion.

Mark approximate derived dates as estimated.

Do not invent exact publication dates from approximate expressions.

Do not use normalization to hide differences between non-equivalent metric definitions.

Leave analytical calculations, age-based adjustments, and indicator definitions to `references/metrics.md`.

## 7. Missing Data
Never fabricate information to complete an evidence record.

Represent missing quantitative values as `null` in structured data.

Use the applicable `unavailable` precision classification for missing values of relevant quantitative fields.

Distinguish the reason when known:

- Not publicly available.
- Hidden by the platform or creator.
- Not provided by the source.
- Access restricted.
- Retrieval unsuccessful.
- Not collected.
- Not applicable.
- Unknown.

Distinguish information that was not collected from information that could not be obtained after an attempted collection.

Do not treat a non-applicable field as missing expected evidence.

Do not interpret unavailable values as zero.

Do not infer missing metrics from unrelated indicators.

Do not infer private analytics from publicly available engagement measurements.

When the underlying quantitative value is unavailable, do not assign confidence to an invented or assumed value.

A confirmed observation that a metric is hidden or unavailable is distinct from knowing the value of that metric.

Exclude unavailable values from calculations that require them, following the applicable analytical methodology.

Report the resulting metric coverage and limitations.

## 8. Conflicting Observations
When observations appear to conflict:

1. Verify that they refer to the same subject and metric.
2. Compare observation dates and applicable periods.
3. Compare metric definitions, units, and precision.
4. Evaluate source reliability and relevance.
5. Determine whether the difference represents normal temporal change, methodological differences, or an unresolved conflict.

Do not treat observations from different dates as automatically contradictory.

Do not assume that observations from different sources are equivalent merely because they use similar labels.

Prefer the observation most suitable for the intended analysis.

Preserve materially relevant competing observations and their original provenance.

Record the reason for preferring one observation over another.

Do not average conflicting values merely to produce a single result.

Do not silently overwrite earlier observations.

When a conflict remains unresolved:

- Preserve the conflicting observations.
- Identify the affected subject and metric.
- Explain the nature of the conflict.
- Record the unresolved limitation.
- Reduce confidence when appropriate.
- Avoid conclusions that require the conflict to be resolved.

Use the supported structured profile fields to represent conflicts and limitations.

Do not introduce undocumented schema fields.

## 9. Sample Coverage and Bias
Evaluate the limitations of the available evidence according to its intended analytical use.

Consider:

- Number of observed creators and publications.
- Representation of different audience sizes and maturity levels.
- Geographic and language coverage.
- Format coverage.
- Research periods and publication ages.
- Metric availability.
- Selection methods and sample overlap.
- Search and recommendation bias.
- Survivorship bias.
- Access limitations.
- Duplicate or cross-posted creative content.
- Dependence between observations.

Report coverage separately for relevant metrics and analytical groups.

Distinguish sample size from sample representativeness.

A large sample does not automatically eliminate systematic selection bias.

Reliable observations from popular creators do not necessarily represent less successful or unobserved creators.

Do not calculate population coverage when the relevant population size is unknown.

Do not interpret missing observations as evidence of absence.

Do not generalize findings beyond the scope supported by the collected evidence.

Distinguish exploratory signals from findings supported by broader and more consistent evidence.

Leave platform-specific sampling procedures to the corresponding collection references.

## 10. Confidence in Analytical Conclusions
Evaluate confidence in analytical conclusions separately from the confidence of their individual observations.

Consider:

- Quality of essential supporting evidence.
- Validity of the analytical method.
- Sample size, diversity, and coverage.
- Comparability of observations.
- Consistency across independent evidence.
- Dependence on assumptions or indirect evidence.
- Relevant unresolved conflicts.

Do not assign high confidence to a conclusion that materially depends on unreliable or unavailable evidence.

Do not use strong evidence in unrelated dimensions to compensate for missing evidence essential to the conclusion.

Reliable individual observations do not automatically support reliable generalizations.

For derived indicators, preserve the calculation method, supporting evidence, sample size, and material limitations.

For qualitative assessments, explain how the evidence supports the assigned rating.

Keep qualitative ratings separate from confidence levels.

Examples:

| Criterion | Rating | Confidence |
| --- | --- | --- |
| Audience Demand | High | Medium |
| Production Feasibility | Medium | High |
| Monetization Potential | Unknown | Unknown |

Distinguish quantitative findings, qualitative interpretations, hypotheses, and recommendations.

Do not interpret correlation as causation.

Evaluate recommendation confidence according to the reliability of the findings and assumptions that materially influence the recommendation.

Identify uncertainties that could change the conclusion or recommendation.

Describe the additional evidence or conditions that would justify reassessment.

When evidence is insufficient, narrow the conclusion, reduce its confidence, or mark it as unknown.

## 11. Evidence Reuse
Reuse previously collected evidence when it remains suitable for the current research objectives.

Before reuse, evaluate:

- Original source and provenance.
- Observation and collection dates.
- Metric definitions and units.
- Applicable market, region, platform, and format.
- Research period and sampling context.
- Evidence precision and confidence.
- Material assumptions and limitations.
- Relevant changes since the original observation.

Preserve the original evidence identity and provenance when possible.

Do not replace historical observation or collection dates with the current date.

Do not treat reuse as independent corroboration.

When evidence is refreshed, preserve the new observation separately from the original observation.

Reassess confidence when the current analytical use or evidence applicability differs from the original context.

When moving from Niche Discovery to Niche Benchmark, reassess preliminary evidence against the benchmark sampling and analytical requirements.

Do not reinterpret preliminary discovery findings as validated benchmark conclusions.

Refresh or expand the available evidence when necessary.

Document important limitations when previously collected evidence cannot be refreshed.

## 12. Validation
Before using evidence in analytical conclusions or final outputs, verify:

- Sources and subjects are identifiable.
- Supporting evidence references are valid.
- Collection and observation dates are preserved.
- Evidence types are correctly distinguished.
- Original values and relevant units are retained.
- Numerical precision is not overstated.
- Missing values are distinguishable from observed zero values.
- Confidence reflects evidence quality and intended use.
- Policy verification and creator-specific applicability remain distinct.
- User-provided evidence is appropriately identified.
- Conflicts and material limitations are documented.
- Derived values and conclusions identify their supporting evidence and methods.
- Reused observations preserve their original provenance.
- Recommendations remain distinct from facts and confirmed user decisions.

Use the canonical structured profile schema defined in `SKILL.md`.

Do not introduce undocumented schema fields.

Do not create independent evidence schemas or introduce undocumented fields within this reference.