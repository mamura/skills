# TikTok Data Collection

## Purpose

Identify relevant TikTok creators and collect traceable samples of publicly available content for Niche Discovery and Niche Benchmark.

Collect evidence without performing detailed performance analysis, editorial planning, or monetization analysis.

Apply `references/data-confidence.md` throughout the collection process.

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

Use the inputs, defaults, and research periods defined in `SKILL.md`.

Establish:

- Niche, subniche, and target audience.
- Operating mode.
- Language and geographic market.
- Research period and relevant content formats.
- Creator objectives and production constraints.
- Comparison profile, including preferred production style and sustainable production complexity.

Do not assume a production style when the user's preferences are unknown.

## 2. Collection Sources

Prefer current and suitable evidence from official TikTok pages and authorized integrations.

When primary information is unavailable, consider:

- TikTok Creative Center.
- Reputable third-party analytics services.
- Search results and indexed public sources.

Use Creative Center data according to its documented scope. Do not treat advertising or trend statistics as representative of organic content performance.

Record the region, period, and filters shown with each Creative Center observation, and treat the data as a trend signal.

When official pages provide incomplete data, try suitable alternative sources or mark the information as unavailable.

Record the actual source, collection date, and observation date when available.

### Access limits

TikTok pages may require login or verification, or may return limited data to page-reading tools. When this happens:

1. Do not bypass login, verification, or access restrictions.
2. Try another suitable source.
3. Mark the information as unavailable when it cannot be obtained.
4. When missing public information is essential, request links, screenshots, or datasets containing relevant public observations from the user.

Public pages and search results can vary by region, login state, and personalization. Record the access context when it is known.

### Research API

Do not assume access to TikTok's Research API or make it a requirement for collection.

Use it only when an authorized integration is available and the intended research complies with its current eligibility requirements and permitted use.

Consult official documentation to verify access requirements.

The Research API Codebook may be used as a reference for metric definitions without requiring API access.

Follow the research limitations defined in `SKILL.md` and the evidence-handling rules defined in `references/data-confidence.md`.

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

Use multiple query formulations to reduce search bias.

Record the queries and sources that led to relevant profiles.

Do not interpret personalized recommendations, search positions, or hashtag popularity as representative evidence of the entire market.

Distinguish international references from direct competitors.

### Selection

Evaluate:

- Niche and audience relevance.
- Profile size and maturity.
- Recent publication activity.
- Content formats.
- Production style and complexity.
- Comparability with the creator's objectives.

Include established, smaller, and emerging creators.

Rate comparability as high, partial, low, or unknown. Explain the assessment.

Keep low-comparability profiles only as labeled contextual references.

Flag profiles with:

- Unclear identity.
- Predominantly reposted or reused content.
- Inactivity.
- Shared ownership or duplicated content.
- Relevant data inconsistencies.

Exclude unsuitable references or document why they were retained.

Deduplicate profiles by stable identifiers when available.

### Profile size

Classify profile size relative to the observed set using follower counts when available.

Use relative groups such as smaller, mid-sized, and larger profiles.

- With six or more profiles with available follower counts, use relative groups based on terciles when meaningful.
- With fewer than six profiles with available follower counts, use the observed median as a reference.
- Handle ties consistently and document the grouping method.
- Classify profiles without sufficient follower data as unknown.

Do not use universal follower thresholds or equate profile size with maturity.

### Selection depth

For an initial benchmark, select approximately five to eight relevant profiles across different size groups when possible.

For Niche Discovery, follow the reduced collection strategy defined in `references/niche-discovery.md`.

## 4. Profile Data

Collect publicly available profile-level information:

| Field group | Information |
| --- | --- |
| Identity | Profile ID, username, display name, official URL. |
| Profile | Biography, declared language and country. |
| Public metrics | Followers, following, aggregate likes, public publication count. |
| Activity | Observed formats and recent publications. |
| Production | Observable production style, complexity, and AI disclosures. |
| Monetization signals | Commercial links, product promotions, and sponsorship disclosures. |
| Research assessment | Niche relevance, comparability, selection rationale, and flags. |

Distinguish declared profile country from audience geography.

Do not infer audience demographics from profile metadata alone.

Do not infer publication-level engagement from aggregate profile likes.

Do not infer AI use from visual style alone.

Treat monetization signals as observations, not evidence of revenue or confirmed monetization eligibility.

## 5. Content Format Classification

Classify each publication according to its observable format:

- Video.
- Photo or carousel post.
- Text post.
- Livestream.
- Unknown.

Do not combine different publication formats in format-specific performance analysis.

Include photo or carousel posts, text posts, and livestreams only when relevant to the research objectives.

Distinguish platform formats from editorial formats such as tutorials, storytelling, commentary, and demonstrations.

Record observable reuse mechanisms, including Duets and Stitches, when relevant.

Do not treat the presence of these mechanisms as evidence of a policy violation.

## 6. Sampling Strategy

Define the selection strategy before evaluating performance.

### Recent publications

Collect consecutive eligible publications within the defined recent research period, regardless of their performance.

Use actual publication dates rather than profile display order when establishing chronology.

Identify pinned publications and avoid treating them as recent solely because of their position on the profile.

When insufficient publications are available, collect an extended period and label it as an extension. Document the extension and the actual time span covered, and keep the extended items identifiable so that the baseline calculation in `references/metrics.md` can separate or flag them.

When a profile publishes very frequently, the suggested sample may cover only a few days. Collect consecutive publications up to the suggested size, and note that weekly or seasonal variation may not be captured.

### High-performing publications

Identify publications with strong observed performance within the defined research period.

Record:

- Selection method.
- Metric used.
- Research period.
- Coverage limitations.

Do not assume that available search results identify the profile's definitive best-performing publications.

Flag pinned publications within this group. Creators may pin their best or most promotional content, so a pinned position does not by itself indicate performance.

Do not use this group to establish typical performance.

### Typical publications

Identify representative examples from the chronological sample using the baseline defined in `references/metrics.md`.

Do not select typical publications based on subjective impressions or popularity.

### Sampling depth

For an initial benchmark:

| Sample group | Suggested depth per profile and format |
| --- | --- |
| Recent | 8 to 15 publications. |
| High-performing | 3 to 5 publications. |
| Typical | Examples derived from the recent sample. |

Treat these values as planning guidelines.

For Niche Discovery, use the reduced sampling strategy defined in `references/niche-discovery.md`.

Adapt sampling to publication frequency, research objectives, data availability, and available tools.

Store each publication once, preserving all applicable sample group memberships.

Distinguish original publications from reposts.

Detect cross-posted content when supported by evidence.

Preserve separate platform-level publication records and performance observations.

When analyzing editorial patterns across platforms, do not count identical creative content as independent evidence.

## 7. Publication Data

Collect publicly available publication-level information:

| Field group | Information |
| --- | --- |
| Identity | Publication ID, official URL, profile reference. |
| Metadata | Original caption, hashtags, language, publication date, and duration. |
| Classification | Platform format, pinned status, and observable reuse mechanisms. |
| Public metrics | Views, likes, comments, shares, and favorites when available. |
| Audio references | Observable sound or audio identifiers and sources. |
| Visual references | Cover image references and observable visual characteristics. |
| Disclosures | Synthetic content and commercial promotion labels. |
| Research metadata | Inspection methods and sample group memberships. |

Preserve individual observation dates when metrics come from different snapshots.

Verify metric definitions when they may differ across sources or periods.

Do not infer unavailable metrics from other engagement indicators.

Preserve the original caption for identification and traceability. Do not reproduce complete captions, transcripts, or other protected creative material unnecessarily.

Do not assume that a publicly identifiable sound is available for unrestricted commercial use.

Leave music licensing and policy verification to `references/monetization.md`.

Apply the normalization, precision, and confidence rules defined in `references/data-confidence.md`.

Leave derived indicators to `references/metrics.md`.

### Inspection evidence

Distinguish evidence obtained from:

- Metadata.
- Cover image inspection.
- Public captions or transcripts.
- Authorized audiovisual inspection.
- Secondary descriptions.

Record only characteristics supported by the actual inspection method.

When using public captions or transcripts, record only short excerpts needed for analysis, and do not store complete transcripts.

Do not claim to have inspected narration, editing, or visuals when only metadata was available.

Do not retrieve or reproduce protected media without appropriate authorization.

Leave editorial interpretation to `references/content-patterns.md`.

## 8. Collection Validation

Before completing collection, verify:

- Profile and publication identities.
- Niche relevance and selection rationale.
- Duplicate records and sample overlap.
- Publication formats and actual chronology.
- Pinned publications, observable reposts, and cross-posted content.
- Research periods, extensions, and sampling methods.
- Source attribution and observation dates.
- Access context and login or verification limitations.
- Data precision and confidence.
- Coverage and important limitations.
- Inclusion of publications not selected by popularity.

Continue collecting when important evidence gaps remain and additional research is feasible.

Otherwise, document the limitations and proceed.

## 9. Output

Provide structured collection evidence containing:

- Research scope and comparison profile.
- Search and selection methodology.
- Collection log: queries used, sources consulted, sources that failed, required login, or returned incomplete data, access context, and tool limitations.
- Selected profiles and publications.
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

- TikTok for Developers: Research Tools (eligibility and access):
  https://developers.tiktok.com/products/research-api/

- TikTok Research API Codebook (metric definitions):
  https://developers.tiktok.com/doc/research-api-codebook

- TikTok Help Center (starting point; locate the specific article for the definition being verified):
  https://support.tiktok.com/

- TikTok Creative Center:
  https://ads.tiktok.com/business/creativecenter/

Record the verification date when relying on changing platform definitions.
