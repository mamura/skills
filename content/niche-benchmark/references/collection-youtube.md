# YouTube Data Collection

## Purpose

Identify relevant YouTube channels and collect traceable samples of publicly available content for Niche Discovery and Niche Benchmark.

Collect evidence without performing detailed performance analysis, editorial planning, or monetization analysis.

Apply `references/data-confidence.md` throughout the collection process.

## Contents

1. Research Scope
2. Collection Sources
3. Channel Discovery and Selection
4. Channel Data
5. Content Format Classification
6. Sampling Strategy
7. Publication Data
8. Collection Validation
9. Output
10. Official References

## 1. Research Scope

Use the inputs, defaults, and research periods defined in `SKILL.md`.

Establish:

- Niche, subniche, and target audience.
- Operating mode and relevant platforms.
- Language and geographic market.
- Research period and content formats.
- Creator objectives and production constraints.
- Comparison profile, including preferred production style and sustainable production complexity.

Do not assume a production style when the user's preferences are unknown.

Keep long-form videos, Shorts, and livestreams separate.

## 2. Collection Sources

Prefer suitable and current evidence from official YouTube pages and authorized YouTube Data API integrations.

When primary information is unavailable, consider:

- Reputable third-party analytics services.
- Search results and indexed public sources.

If a page returns incomplete information:

1. Try another official source.
2. Use a suitable secondary source.
3. Mark the information as unavailable if it cannot be obtained.

Record the actual source, collection date, and observation date when available.

Do not treat secondary estimates as official YouTube metrics.

Follow the research limitations defined in `SKILL.md` and the evidence-handling rules defined in `references/data-confidence.md`.

## 3. Channel Discovery and Selection

### Discovery

Search using combinations of:

- Niche and subniche keywords.
- Audience needs and questions.
- Relevant topics and terminology.
- Content formats.
- Local language and market expressions.
- Known creators and user-provided references.

Use multiple query formulations to reduce search bias.

Record the queries and sources that led to relevant channels.

Include international references when their approaches may be transferable, but distinguish them from direct competitors.

### Selection

Evaluate:

- Niche and audience relevance.
- Channel size and maturity.
- Recent publication activity.
- Content formats.
- Production style and complexity.
- Comparability with the creator's objectives.

Include established, smaller, and emerging channels.

Rate comparability as high, partial, low, or unknown. Explain the assessment.

Keep low-comparability channels only as labeled contextual references.

Do not select channels exclusively by popularity.

Flag channels with:

- Unclear identity.
- Predominantly reused or reposted content.
- Inactivity.
- Shared ownership or duplicated content.
- Relevant data inconsistencies.

Exclude unsuitable references or document why they were retained.

Deduplicate channels by their stable identifier when available.

### Channel size

Classify channel size relative to the observed set.

When enough subscriber data is available, use relative groups such as smaller, mid-sized, and larger channels.

Document grouping criteria, missing subscriber counts, and relevant ties.

Do not use universal subscriber thresholds or equate channel size with maturity.

### Selection depth

For an initial benchmark, select approximately five to eight relevant channels across different size groups when possible.

For Niche Discovery, follow the reduced collection strategy defined in `references/niche-discovery.md`.

Adjust the sample according to relevance, available evidence, and research scope.

## 4. Channel Data

Collect publicly available channel-level information:

| Field group | Information |
| --- | --- |
| Identity | Channel ID, name, handle, official URL. |
| Profile | Description, declared language, country, creation or join date. |
| Public metrics | Subscribers, aggregate views, public video count. |
| Activity | Observed formats and recent publications. |
| Production | Observable production style, complexity, and AI disclosures. |
| Monetization signals | Visible commercial links, memberships, and promotion disclosures. |
| Research assessment | Niche relevance, comparability, selection rationale, and flags. |

Distinguish declared channel country from audience geography.

Do not infer audience demographics or historical subscriber counts from current channel metadata.

Do not infer AI use from visual style alone.

Treat monetization signals as observations, not evidence of revenue or confirmed monetization eligibility.

## 5. Content Format Classification

Classify each publication as:

- Long-form video.
- YouTube Short.
- Livestream.
- Archived livestream.
- Unknown.

Prefer explicit YouTube classification.

Do not identify Shorts solely by duration, hashtags, title, or aspect ratio.

When explicit classification is unavailable, consult the current official YouTube classification rules.

Distinguish confirmed formats from inferred formats and record the supporting evidence.

Use unknown when classification is insufficiently supported.

Keep platform formats separate from editorial formats such as tutorials, documentaries, explainers, and commentary.

## 6. Sampling Strategy

Define the selection strategy before evaluating performance.

### Recent publications

Collect consecutive eligible publications within the defined recent research period.

Include publications regardless of their performance.

Use this group as the primary source for typical performance and current editorial activity.

When insufficient publications are available, an extended period may be collected separately.

Document any extension, exclusion criteria, and the actual time span covered.

### High-performing publications

Identify publications with strong observed performance within the defined research period.

Record:

- Selection method.
- Metric used.
- Research period.
- Coverage limitations.

Verify that popularity-based results fall within the intended period.

When coverage is incomplete, describe selected items as high-performing observed publications rather than definitive channel leaders.

Do not use this group to establish typical performance.

### Typical publications

Identify representative examples from the chronological sample using the baseline defined in `references/metrics.md`.

Do not create a separate sample based on subjective impressions or popularity.

### Sampling depth

For an initial benchmark:

| Sample group | Suggested depth per channel and format |
| --- | --- |
| Recent | 8 to 15 publications. |
| High-performing | 3 to 5 publications. |
| Typical | Examples derived from the recent sample. |

Treat these values as planning guidelines.

For Niche Discovery, use the reduced sampling strategy defined in `references/niche-discovery.md`.

Adapt sampling to channel activity, research objectives, data availability, and available tools.

Store each publication once, preserving all applicable sample group memberships.

## 7. Publication Data

Collect publicly available publication-level information:

| Field group | Information |
| --- | --- |
| Identity | Publication ID, official URL, channel reference. |
| Metadata | Original title, relevant description, language, publication date, duration. |
| Classification | Platform format and classification status. |
| Public metrics | Views, likes, and comments. |
| Visual references | Thumbnail reference and observable visual characteristics. |
| Disclosures | Synthetic content and paid promotion labels. |
| Research metadata | Inspection methods and sample group memberships. |

Preserve individual observation dates when metrics come from different snapshots.

Verify metric definitions when they may differ across sources or periods.

Do not equate public Shorts views with private engaged-view metrics.

Apply the normalization, precision, and confidence rules defined in `references/data-confidence.md`.

Leave derived indicators to `references/metrics.md`.

### Inspection evidence

Distinguish evidence obtained from:

- Metadata.
- Thumbnail inspection.
- Public captions or transcripts.
- Authorized audiovisual inspection.
- Secondary descriptions.

Record only characteristics supported by the actual inspection method.

Do not claim to have inspected narration, editing, or visuals when only metadata was available.

Do not retrieve or reproduce protected media without appropriate authorization.

Leave editorial interpretation to `references/content-patterns.md`.

## 8. Collection Validation

Before completing collection, verify:

- Channel and publication identities.
- Niche relevance and selection rationale.
- Duplicate records and sample overlap.
- Format classification and supporting evidence.
- Research periods and sampling methods.
- Source attribution and observation dates.
- Data precision and confidence.
- Coverage and important limitations.
- Inclusion of publications not selected by popularity.

Continue collecting when important evidence gaps remain and additional research is feasible.

Otherwise, document the limitations and proceed.

## 9. Output

Provide structured collection evidence containing:

- Research scope and comparison profile.
- Search and selection methodology.
- Selected channels and publications.
- Sample group memberships.
- Public observations and their sources.
- Inspection methods.
- Collection dates, precision, and confidence.
- Coverage limitations and unresolved conflicts.

Follow the schema defined in `references/report-template.md`.

Use the collected evidence in:

- `references/metrics.md`
- `references/content-patterns.md`
- `references/monetization.md`

Do not define independent output schemas or final report formats.

## 10. Official References

Consult current official documentation when platform-specific definitions require verification:

- YouTube Data API — Channels:
  https://developers.google.com/youtube/v3/docs/channels

- YouTube Data API — Videos:
  https://developers.google.com/youtube/v3/docs/videos

- YouTube Help — Shorts classification:
  https://support.google.com/youtube/answer/15424877

Record the verification date when relying on changing platform definitions.
