# TikTok Data Collection

## Purpose
Identify relevant TikTok profiles and collect traceable samples of publicly available content for Niche Discovery and Niche Benchmark.

Produce evidence suitable for subsequent performance, editorial, production feasibility, and monetization assessments.

Do not perform detailed analytical or strategic assessments during collection.

Follow the research scope, reference loading rules, and Data Integrity Rules defined in `SKILL.md`.

Apply the evidence-handling methodology defined in `references/data-confidence.md`.

## Contents
1. Research Scope
2. Collection Sources
3. Profile Discovery and Selection
4. Profile Data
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
- Relevant TikTok formats.
- Research period.
- Creator objectives and production constraints.
- Reference profile selection criteria.

Prioritize references relevant to the intended audience, formats, and production capabilities.

Do not assume a production style when the creator's preferences or constraints are unknown.

Keep different platform publication formats distinguishable.

## 2. Collection Sources
Prefer publicly accessible official TikTok pages and authorized integrations.

Relevant sources include:

- Public profile pages.
- Profile publication lists.
- Individual publication pages.
- Official platform-provided metadata.
- Authorized API responses.
- TikTok Creative Center, when relevant to trend research.

When primary information is unavailable, consider reputable third-party analytics services and indexed public sources.

If information is incomplete:

1. Try another suitable official source.
2. Consider an appropriate secondary source.
3. Mark the information as unavailable when it cannot be reliably obtained.

Do not treat search result snippets, cached observations, or third-party estimates as equivalent to current official metrics.

Record the actual source, collection date, and observation date when available.

Distinguish direct observations from reported or estimated information.

### Creative Center
Use TikTok Creative Center according to the documented scope of each available report or data source.

Record:

- Dataset or report type.
- Applicable region.
- Research period.
- Relevant filters.
- Collection date.
- Available metric definitions.

Distinguish organic content trends, advertising performance, commercial signals, and other dataset-specific observations.

Do not treat advertising or trend statistics as representative of organic publication performance.

Do not use aggregate trend statistics as substitutes for individual profile or publication metrics.

### Access Limitations
TikTok pages may require login or verification, or provide incomplete information to available research tools.

When access limitations occur:

- Do not bypass authentication, verification, or platform restrictions.
- Try another suitable source.
- Record unavailable information and relevant limitations.
- Request user-provided links, screenshots, or public datasets when missing evidence is essential.

Record the access context when known, including relevant regional, authentication, and personalization conditions.

Do not assume that visible search results or recommendation surfaces are exhaustive or representative.

### Research API
Do not assume access to TikTok's Research API or require it for collection.

Use it only when an authorized integration is available and the intended research complies with its applicable eligibility requirements and permitted use.

Consult current official documentation when access requirements need verification.

The Research API Codebook may be consulted for relevant metric definitions without requiring API access.

Do not assume that metric definitions from the Research API apply identically to every other TikTok data source.

Follow the access restrictions and research limitations defined in `SKILL.md`.

## 3. Profile Discovery and Selection

### Discovery
Search using combinations of:

- Niche and subniche keywords.
- Audience needs and recurring questions.
- Relevant topics and terminology.
- Hashtags.
- Content formats.
- Local language and market expressions.
- Known creators and user-provided references.

Use different query formulations to reduce dependence on individual search results or recommendation surfaces.

Record relevant search queries, discovery methods, and sources.

Include international references when their approaches may be transferable, but distinguish them from direct competitors.

Do not interpret personalized recommendations, search positions, hashtag popularity, or trend visibility as representative evidence of the entire market.

### Selection
Evaluate reference profiles according to:

- Niche and audience relevance.
- Profile size and maturity.
- Recent publication activity.
- Relevant content formats.
- Observable production characteristics.
- Comparability with the creator's objectives and constraints.

Include established, smaller, and emerging creators when relevant and available.

Rate comparability as `high`, `partial`, `low`, or `unknown`.

Explain the rationale and limitations of each assessment.

Retain low-comparability profiles only when they provide relevant contextual evidence.

Do not select profiles exclusively by popularity or observed success.

Flag relevant conditions:

- Unclear profile identity.
- Apparent reliance on reposted or reused content.
- Inactivity or irregular publication activity.
- Possible shared ownership or duplicated content.
- Material data inconsistencies.

Distinguish verified conditions from apparent characteristics requiring further investigation.

Exclude unsuitable references or document why they were retained.

Deduplicate profiles using stable platform identifiers when available.

### Profile Size
Classify profile size relative to the observed reference set.

When sufficient follower data is available, use relative groups such as smaller, mid-sized, and larger profiles.

Document:

- Grouping criteria.
- Observed follower ranges.
- Missing follower counts.
- Relevant ties and grouping limitations.

Do not assign profiles with unavailable follower counts to a size group without supporting evidence.

Do not use universal follower thresholds or equate profile size with creator maturity.

### Selection Depth
For an initial Niche Benchmark, select approximately 5 to 8 relevant profiles across different size and maturity groups when possible.

For Niche Discovery, follow the reduced collection strategy defined in `references/niche-discovery.md`.

Treat selection depth as a planning guideline rather than a mandatory quota.

Adjust the reference set according to relevance, available evidence, research scope, and research capabilities.

## 4. Profile Data
Collect relevant publicly available profile-level information.

| Field group | Information |
| --- | --- |
| Identity | Profile ID, username, display name, official URL. |
| Profile | Biography, declared language, declared country. |
| Public metrics | Followers, following, aggregate likes, public publication count. |
| Activity | Observed formats, recent publication activity. |
| Production | Observable production characteristics, visible AI disclosures. |
| Commercial signals | Commercial links, product promotions, sponsorship disclosures. |
| Research assessment | Niche relevance, comparability, selection rationale, relevant flags. |

Collect only information relevant to the research objectives.

Distinguish declared profile country from actual audience geography and creator eligibility region.

Do not infer:

- Audience demographics from profile metadata.
- Historical follower counts from current observations.
- Publication-level engagement from aggregate profile likes.
- AI use from visual style alone.
- Production costs from visible production quality.
- Revenue or monetization eligibility from commercial signals.

Treat profile-level metrics as observations associated with their collection or observation dates.

Preserve the scope of aggregate metrics as reported by the source.

## 5. Content Format Classification
Identify the observable platform format of each publication:

- Video.
- Photo or carousel post.
- Text post.
- Livestream.
- Unknown.

Include non-video formats only when relevant to the research objectives.

Prefer explicit platform classification when available.

Distinguish confirmed classifications from inferred classifications.

Record the supporting evidence and relevant uncertainty.

Use `unknown` when the available information is insufficient.

Keep platform formats separate from editorial formats such as tutorials, storytelling, demonstrations, and commentary.

Do not infer editorial formats when the available inspection evidence is insufficient.

Record observable reuse mechanisms, including Duets and Stitches, when relevant.

Distinguish reuse mechanisms from platform publication formats.

Do not interpret the presence of reuse mechanisms as evidence of a copyright or platform policy violation.

## 6. Sampling Strategy
Define the publication selection strategy before evaluating performance.

Record the intended research periods, eligible formats, selection methods, and exclusion criteria.

Preserve distinct sample groups for chronological and popularity-based selection.

### Recent Publications
Collect consecutive eligible publications within the defined recent research period.

Select publications according to actual publication dates, independently of their observed performance.

Do not rely solely on profile display order to establish chronology.

Identify pinned publications and verify their publication dates before including them in the chronological sample.

Exclude publications outside the intended period unless an extension is explicitly documented.

When insufficient publications are available, consider collecting an extended-period sample.

Keep extended-period observations distinguishable from the original recent sample.

When publication frequency is high, a consecutive sample may cover only a short period. Document the actual temporal coverage and its limitations.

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
- Pinned status, when observable.

Verify that selected publications fall within the applicable research period.

Do not treat pinned status, hashtag popularity, search visibility, or trend participation as sufficient evidence of strong publication performance.

Treat selected publications as candidates for performance analysis, not confirmed exceptional performers.

Do not describe selected publications as definitive profile leaders unless the relevant publication universe and metric coverage support that conclusion.

Do not use popularity-based samples to establish typical performance.

### Typical Publications
Do not construct an independent typical-publication sample during collection.

Identify representative publications from suitable chronological samples during performance analysis, using the methodology defined in `references/metrics.md`.

Do not classify publications as typical based on subjective impressions, popularity, or isolated observations.

When a suitable baseline cannot be established, leave typical performance undetermined.

### Sampling Depth
For an initial Niche Benchmark, use the following planning guidelines:

| Sample group | Suggested depth per profile and platform format |
| --- | --- |
| Recent | 8 to 15 publications. |
| Candidate high-performing | 3 to 5 publications. |

For Niche Discovery, follow the reduced collection strategy defined in `references/niche-discovery.md`.

Adjust sampling according to:

- Profile publication activity.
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

Apply the structured profile's supported sample group values without introducing undocumented schema values.

### Reposted and Cross-posted Content
Distinguish:

- Original publications.
- Observable reposts or reused content.
- Publications containing native reuse mechanisms.
- Separate publications containing substantially identical creative content.

Do not create a separate publication record for a redistribution mechanism unless it represents a distinct publication with an identifiable platform record.

Detect duplicated or cross-posted content only when supported by available evidence.

Preserve distinct publication records and their individual performance observations, including publications distributed across different platforms.

Flag creative duplication for subsequent editorial analysis.

Do not infer shared ownership, authorship, or authorization solely from content similarity.

### Collection Coverage
Distinguish the collected sample from the complete publication population.

Record relevant limitations, including:

- Incomplete profile publication lists.
- Pagination or access restrictions.
- Regional and personalization effects.
- Search and recommendation bias.
- Unavailable public metrics.
- Deleted, private, or otherwise inaccessible publications when known.
- Uncertain chronological completeness.
- Limited temporal coverage in high-frequency profiles.

Report population size or coverage proportions only when the relevant denominator is known.

Do not assume that the accessible publication sample represents the complete profile history.

## 7. Publication Data
Collect relevant publicly available publication-level information.

| Field group | Information |
| --- | --- |
| Identity | Publication ID, official URL, profile reference. |
| Metadata | Relevant caption, hashtags, language, publication date, duration. |
| Classification | Platform format, classification evidence and status. |
| Distribution | Pinned status, observable reuse mechanisms. |
| Public metrics | Views, likes, comments, shares, and favorites when available. |
| Audio references | Observable sound identifiers, labels, and source references. |
| Visual references | Cover image reference and directly observable visual characteristics. |
| Disclosures | Visible synthetic content and commercial promotion labels. |
| Research metadata | Inspection methods, sample memberships, selection rationale. |

Retain source attribution and relevant dates for each quantitative observation.

Preserve individual observation dates when metrics originate from different snapshots.

Do not combine different observations into a single apparently simultaneous measurement.

Verify metric definitions when they may differ across sources, formats, or periods.

Do not infer unavailable metrics from other engagement indicators.

Keep unavailable metrics distinguishable from observed zero values.

Preserve only the caption information necessary for identification, traceability, or analysis.

Do not reproduce complete captions, transcripts, or other protected creative material unnecessarily.

Record publicly identifiable audio information without retrieving or reproducing the audio itself.

Do not assume that a publicly identifiable sound is available for unrestricted commercial use.

Leave licensing and policy assessment to `references/monetization.md`.

Apply the normalization, precision, and confidence methodology defined in `references/data-confidence.md`.

Leave derived performance indicators to `references/metrics.md`.

### Inspection Evidence
Distinguish evidence obtained through:

- Public metadata.
- Cover image inspection.
- Public captions or transcripts.
- Authorized audiovisual inspection.
- Secondary descriptions.

Record the actual inspection method and its coverage.

When inspection is partial, identify the inspected portion or available material when relevant.

Record only characteristics supported by the inspection method.

Do not store complete transcripts or unnecessary excerpts of protected creative material.

Do not claim to have inspected narration, editing, transitions, or visual content when only metadata was available.

Do not treat transcript access as audiovisual inspection.

Do not retrieve or reproduce protected media without appropriate authorization.

Leave editorial interpretation to `references/content-patterns.md`.

## 8. Collection Validation
Before completing collection, verify:

- Profile and publication identities.
- Reference relevance and selection rationale.
- Duplicate records and overlapping sample memberships.
- Platform format classification and supporting evidence.
- Research periods and actual publication chronology.
- Chronological and popularity-based sample separation.
- Pinned publications and observable content duplication.
- Source attribution and observation dates.
- Creative Center dataset scope, filters, and limitations.
- Access context and research tool limitations.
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
- Reference profile selection criteria and rationale.
- Selected profiles and publications.
- Sample memberships and selection methods.
- Public observations and source references.
- Relevant trend observations and their applicable scope.
- Inspection methods.
- Collection and observation dates.
- Precision and confidence assessments.
- Actual sample sizes and coverage limitations.
- Material access or tool limitations.
- Relevant unresolved conflicts.

Use the canonical structured profile schema defined in `SKILL.md`.

Do not introduce undocumented schema fields.

Do not introduce undocumented schema fields or define an independent collection output schema.

Preserve collected evidence for subsequent analytical stages.

The collection output supports performance analysis, editorial pattern analysis, production feasibility assessment, and monetization assessment without replacing their specialized methodologies.

## 10. Official References
Consult current official documentation when platform-specific definitions or collection behavior require verification.

- TikTok for Developers — Research Tools:
  https://developers.tiktok.com/products/research-api/

- TikTok Research API Codebook:
  https://developers.tiktok.com/doc/research-api-codebook

- TikTok Help Center:
  https://support.tiktok.com/

- TikTok Creative Center:
  https://ads.tiktok.com/business/creativecenter/

Record the verification date when relying on changing platform definitions.