# YouTube Data Collection

## Purpose
Identify relevant YouTube channels and collect traceable samples of publicly available content for Niche Discovery and Niche Benchmark.

Produce evidence suitable for subsequent performance, editorial, production feasibility, and monetization assessments.

Do not perform detailed analytical or strategic assessments during collection.

Follow the research scope, reference loading rules, and Data Integrity Rules defined in `SKILL.md`.

Apply the evidence-handling methodology defined in `references/data-confidence.md`.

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
Use the confirmed inputs, assumptions, and research periods defined in `SKILL.md`.

Establish:

- Operating mode.
- Niche, subniche, and target audience.
- Language and geographic market.
- Relevant YouTube formats.
- Research period.
- Creator objectives and production constraints.
- Reference channel selection criteria.

Prioritize references relevant to the intended audience, formats, and production capabilities.

Do not assume a production style when the creator's preferences or constraints are unknown.

Keep long-form videos, Shorts, livestreams, and archived livestreams distinguishable.

## 2. Collection Sources
Prefer publicly accessible official YouTube pages and authorized YouTube Data API integrations.

Relevant sources include:

- Channel pages.
- Channel publication lists.
- Individual publication pages.
- Official platform-provided metadata.
- Authorized API responses.

When primary information is unavailable, consider reputable third-party analytics services and indexed public sources.

If information is incomplete:

1. Try another suitable official source.
2. Consider an appropriate secondary source.
3. Mark the information as unavailable when it cannot be reliably obtained.

Do not treat search result snippets, cached observations, or third-party estimates as equivalent to current official metrics.

Record the actual source, collection date, and observation date when available.

Distinguish direct observations from reported or estimated information.

Follow the access restrictions and research limitations defined in `SKILL.md`.

## 3. Channel Discovery and Selection

### Discovery
Search using combinations of:

- Niche and subniche keywords.
- Audience needs and recurring questions.
- Relevant topics and terminology.
- Content formats.
- Local language and market expressions.
- Known creators and user-provided references.

Use different query formulations to reduce dependence on individual search results or recommendation surfaces.

Record relevant search queries, discovery methods, and sources.

Include international references when their approaches may be transferable, but distinguish them from direct competitors.

Do not assume that search visibility reflects market share, audience demand, or competitive dominance.

### Selection
Evaluate reference channels according to:

- Niche and audience relevance.
- Channel size and maturity.
- Recent publication activity.
- Relevant content formats.
- Observable production characteristics.
- Comparability with the creator's objectives and constraints.

Include established, smaller, and emerging channels when relevant and available.

Rate comparability as `high`, `partial`, `low`, or `unknown`.

Explain the rationale and limitations of each assessment.

Retain low-comparability channels only when they provide relevant contextual evidence.

Do not select channels exclusively by popularity or observed success.

Flag relevant conditions:

- Unclear channel identity.
- Apparent reliance on reused or reposted content.
- Inactivity or irregular publication activity.
- Possible shared ownership or duplicated content.
- Material data inconsistencies.

Distinguish verified conditions from apparent characteristics requiring further investigation.

Exclude unsuitable references or document why they were retained.

Deduplicate channels using stable YouTube channel identifiers when available.

### Channel Size
Classify channel size relative to the observed reference set.

When sufficient subscriber data is available, use relative groups such as smaller, mid-sized, and larger channels.

Document:

- Grouping criteria.
- Observed subscriber ranges.
- Missing or hidden subscriber counts.
- Relevant ties and grouping limitations.

Do not assign channels with unavailable subscriber counts to a size group without supporting evidence.

Do not use universal subscriber thresholds or equate channel size with channel maturity.

### Selection Depth
For an initial Niche Benchmark, select approximately 5 to 8 relevant channels across different size and maturity groups when possible.

For Niche Discovery, follow the reduced collection strategy defined in `references/niche-discovery.md`.

Treat selection depth as a planning guideline rather than a mandatory quota.

Adjust the reference set according to relevance, available evidence, research scope, and research capabilities.

## 4. Channel Data
Collect relevant publicly available channel-level information.

| Field group | Information |
| --- | --- |
| Identity | Channel ID, name, handle, official URL. |
| Profile | Description, declared language, declared country, creation or join date. |
| Public metrics | Subscriber count, aggregate views, public video count. |
| Activity | Observed formats, recent publication activity. |
| Production | Observable production characteristics, visible AI disclosures. |
| Commercial signals | Visible commercial links, memberships, sponsorship and promotion disclosures. |
| Research assessment | Niche relevance, comparability, selection rationale, relevant flags. |

Collect only information relevant to the research objectives.

Distinguish declared channel country from actual audience geography and creator eligibility region.

Do not infer:

- Audience demographics from channel metadata.
- Historical subscriber counts from current observations.
- AI use from visual style alone.
- Production costs from visible production quality.
- Revenue or monetization eligibility from commercial signals.

Treat channel-level metrics as observations associated with their collection or observation dates.

Preserve the scope of aggregate metrics as reported by the source.

Do not attribute aggregate channel metrics to a particular content format without supporting evidence.

## 5. Content Format Classification
Identify the platform format of each publication:

- Long-form video.
- YouTube Short.
- Livestream.
- Archived livestream.
- Unknown.

Prefer explicit platform classification.

Do not classify Shorts solely by duration, hashtags, title, or aspect ratio.

When classification is uncertain, consult the applicable official YouTube classification rules.

Consider the publication date when platform classification rules have changed over time.

Distinguish confirmed classifications from inferred classifications.

Record the supporting evidence and relevant uncertainty.

Use `unknown` when the available information is insufficient.

Keep platform formats separate from editorial formats such as tutorials, documentaries, explainers, interviews, and commentary.

Do not infer editorial formats when the available inspection evidence is insufficient.

## 6. Sampling Strategy
Define the publication selection strategy before evaluating performance.

Record the intended research periods, eligible formats, selection methods, and exclusion criteria.

Preserve distinct sample groups for chronological and popularity-based selection.

### Recent Publications
Collect consecutive eligible publications within the defined recent research period.

Select publications according to publication date, independently of their observed performance.

When platform interfaces display pinned, featured, or recommended publications, verify their publication dates before including them in the chronological sample.

Exclude publications outside the intended period unless an extension is explicitly documented.

When insufficient publications are available, consider collecting an extended-period sample.

Keep extended-period observations distinguishable from the original recent sample.

Record:

- Intended and actual publication date ranges.
- Selection method.
- Number of collected publications.
- Relevant exclusions.
- Access and coverage limitations.
- Any extension of the research period.

Preserve publications with unavailable metrics when they otherwise meet the selection criteria.

Do not exclude eligible publications solely because their performance is low or unavailable.

The chronological sample provides the primary evidence for establishing typical performance and recent editorial activity during subsequent analysis.

### Candidate High-performing Publications
Identify publications that may warrant further performance investigation using observable public indicators.

Possible selection methods include:

- Available popularity-based publication lists.
- Relatively high observed view counts.
- Relatively high observable interaction counts.
- Other relevant public discovery signals.

Record:

- Selection method.
- Indicators used for selection.
- Intended research period.
- Actual publication date range.
- Coverage limitations.

Verify that selected publications fall within the applicable research period.

Treat selected publications as candidates for performance analysis, not confirmed exceptional performers.

Do not describe selected publications as definitive channel leaders unless the relevant publication universe and metric coverage support that conclusion.

Do not use popularity-based samples to establish typical performance.

### Typical Publications
Do not construct an independent typical-publication sample during collection.

Identify representative publications from suitable chronological samples during performance analysis, using the methodology defined in `references/metrics.md`.

Do not classify publications as typical based on subjective impressions, popularity, or isolated observations.

When a suitable baseline cannot be established, leave typical performance undetermined.

### Sampling Depth
For an initial Niche Benchmark, use the following planning guidelines:

| Sample group | Suggested depth per channel and platform format |
| --- | --- |
| Recent | 8 to 15 publications. |
| Candidate high-performing | 3 to 5 publications. |

For Niche Discovery, follow the reduced collection strategy defined in `references/niche-discovery.md`.

Adjust sampling according to:

- Channel publication activity.
- Research objectives.
- Format availability.
- Data availability.
- Research capabilities.

Do not fill missing sample positions with unrelated or ineligible publications.

Do not expand the scope solely to meet a suggested sample size.

Record the actual sample size and deviations from the intended strategy.

### Sample Membership
Store each publication once using its stable publication identifier when available.

Preserve every applicable sample membership and its selection rationale.

A publication may belong to both chronological and popularity-based samples.

Do not count overlapping publications as independent observations.

When the same content appears in separate publications, preserve the distinct publication records and flag relevant content duplication.

Apply the structured profile's supported sample group values without introducing undocumented schema values.

### Collection Coverage
Distinguish the collected sample from the complete publication population.

Record relevant limitations, including:

- Incomplete publication lists.
- Pagination or access restrictions.
- Search and recommendation bias.
- Unavailable public metrics.
- Deleted, private, or otherwise inaccessible publications when known.
- Uncertain chronological completeness.

Report population size or coverage proportions only when the relevant denominator is known.

Do not assume that the accessible publication sample represents the complete channel history.

## 7. Publication Data
Collect relevant publicly available publication-level information.

| Field group | Information |
| --- | --- |
| Identity | Publication ID, official URL, channel reference. |
| Metadata | Original title, relevant description, language, publication date, duration. |
| Classification | Platform format, classification evidence and status. |
| Public metrics | Views, likes, comments, when available. |
| Visual references | Thumbnail reference and directly observable visual characteristics. |
| Disclosures | Visible synthetic content and paid promotion labels. |
| Research metadata | Inspection methods, sample memberships, and selection rationale. |

Retain source attribution and relevant dates for each quantitative observation.

Preserve individual observation dates when metrics originate from different snapshots.

Do not combine different observations into a single apparently simultaneous measurement.

Verify metric definitions when they may differ across sources, formats, or periods.

Do not equate public Shorts views with private engaged-view metrics.

Keep unavailable metrics distinguishable from observed zero values.

Apply the normalization, precision, and confidence methodology defined in `references/data-confidence.md`.

Leave derived performance indicators to `references/metrics.md`.

### Inspection Evidence
Distinguish evidence obtained through:

- Public metadata.
- Thumbnail inspection.
- Public captions or transcripts.
- Authorized audiovisual inspection.
- Secondary descriptions.

Record the actual inspection method and its coverage.

When inspection is partial, identify the inspected portion or available material when relevant.

Record only characteristics supported by the inspection method.

Do not claim to have inspected narration, editing, transitions, or visual content when only metadata was available.

Do not treat transcript access as audiovisual inspection.

Do not retrieve or reproduce protected media without appropriate authorization.

Leave editorial interpretation to `references/content-patterns.md`.

## 8. Collection Validation
Before completing collection, verify:

- Channel and publication identities.
- Reference relevance and selection rationale.
- Duplicate records and overlapping sample memberships.
- Platform format classification and supporting evidence.
- Research periods and publication eligibility.
- Chronological and popularity-based sample separation.
- Source attribution and observation dates.
- Data precision and confidence.
- Actual sample sizes and collection coverage.
- Relevant inconsistencies and unresolved evidence gaps.

Continue collecting when essential evidence remains missing and further collection is feasible.

Otherwise, document the limitations and provide the available evidence for subsequent analysis.

Do not report a collection target as achieved when the actual sample is incomplete.

## 9. Output
Provide structured collection evidence containing:

- Research scope.
- Search and discovery methodology.
- Reference channel selection criteria and rationale.
- Selected channels and publications.
- Sample memberships and selection methods.
- Public observations and source references.
- Inspection methods.
- Collection and observation dates.
- Precision and confidence assessments.
- Actual sample sizes and coverage limitations.
- Relevant unresolved conflicts.

Use the canonical structured profile schema defined in `SKILL.md`.

Do not introduce undocumented schema fields.

Do not introduce undocumented schema fields or define an independent collection output schema.

Preserve collected evidence for subsequent analytical stages.

The collection output supports performance analysis, editorial pattern analysis, production feasibility assessment, and monetization assessment without replacing their specialized methodologies.

## 10. Official References
Consult current official documentation when platform-specific definitions or collection behavior require verification.

- YouTube Data API — Channels:
  https://developers.google.com/youtube/v3/docs/channels

- YouTube Data API — Videos:
  https://developers.google.com/youtube/v3/docs/videos

- YouTube Help — Shorts classification:
  https://support.google.com/youtube/answer/15424877

Record the verification date when relying on changing platform definitions.