---
name: niche-benchmark
description: >
  Discover, evaluate, and benchmark content niches for YouTube, YouTube Shorts, and TikTok using publicly available evidence. Identify reference channels, high-performing content, audience demand signals, editorial patterns, production requirements, monetization eligibility, and policy risks. Use when planning a new content channel, choosing between potential niches, researching competitors or reference channels, evaluating content formats, or developing an initial evidence-based content strategy, even if the user does not say "benchmark". Do not use for private channel analytics, video scripts, publishing schedules, or specific video ideas and editorial backlogs.
---

# Niche Benchmark

Discover and evaluate content niches through structured research, competitive benchmarking, and evidence-based analysis.

Help users understand content opportunities, production requirements, and potential risks before investing time and resources in content production.

## Operating Modes

Select the operating mode according to the user's objectives and current level of strategic definition.

### Niche Discovery

Use when the user:

- Has not selected a niche.
- Needs help identifying potential niches.
- Wants to compare different niche opportunities.
- Has insufficient information to make a niche selection.

Follow the workflow defined in `references/niche-discovery.md`.

Recommend suitable opportunities without treating recommendations as confirmed decisions.

### Niche Benchmark

Use when the user:

- Has already selected a niche.
- Has approved a candidate identified during Niche Discovery.
- Has explicitly delegated niche selection.
- Wants to investigate a defined niche, competitor landscape, or content format.

Follow the Niche Benchmark Workflow defined below.

Skip Niche Discovery when the niche is already sufficiently defined, unless the user requests a strategic reassessment.

If the user requests a benchmark without identifying a niche, begin with Niche Discovery.

## Inputs

Identify the required inputs and apply the defaults for optional information.

| Input | Discovery | Benchmark | Default when missing |
| --- | --- | --- | --- |
| Niche | Not applicable | Required | Ask or switch to Niche Discovery. |
| Subniche | Optional | Optional | Investigate the broader niche and identify relevant specializations. |
| User interests and expertise | Required | Optional | Ask. If the user cannot define them, follow the exploratory fallback in Niche Discovery. |
| Primary objectives | Optional | Optional | Build an audience and reach monetization. |
| Target audience | Optional | Optional | Infer when possible and record as an assumption. |
| Preferred platforms | Optional | Optional | YouTube and TikTok. |
| Content formats | Optional | Optional | YouTube long-form, YouTube Shorts, and TikTok videos, according to the selected platforms. |
| Intended content duration | Optional | Optional | Not specified. |
| Production resources, budget, and available time | Optional | Optional | Not specified. Treat feasibility conclusions as provisional. |
| Willingness to appear on camera or use personal narration | Optional | Optional | Not specified. Do not assume. |
| Intended use of artificial intelligence | Optional | Optional | Not specified. Do not assume. |
| Preferred language | Optional | Optional | Language of the conversation. |
| Geographic market | Optional | Optional | Not specified. |
| Creator's applicable country or region | Optional | Optional | Not specified. |
| Research period | Optional | Optional | Last 90 days for recent publications and last 12 months for high-performing publications. |

Distinguish:

- Confirmed user inputs.
- Hard constraints.
- Preferences.
- Assumptions.
- Undecided requirements.

Do not infer geographic market or creator region exclusively from content language.

Distinguish the creator's applicable region, used for eligibility assessment, from the audience's geographic market.

Do not draw country-specific monetization conclusions without a confirmed applicable region.

Ask no more than three clarification questions at a time.

Ask only about information that materially affects research feasibility or the user's decision.

When meaningful research remains possible, document assumptions and proceed.

## Reference Loading

Use progressive disclosure.

Load specialized references only when their methodology is required by the current workflow stage.


| Reference | Load when |
| --- | --- |
| [Niche Discovery](./references/niche-discovery.md) | Operating in Niche Discovery mode. |
| [Data Confidence](./references/data-confidence.md) | Before collecting or evaluating research evidence. |
| [YouTube Data Collection](./references/collection-youtube.md) | Collecting data from YouTube. |
| [TikTok Data Collection](./references/collection-tiktok.md) | Collecting data from TikTok. |
| [Performance Metrics](./references/metrics.md) | Calculating or comparing performance indicators. |
| [Content Patterns](./references/content-patterns.md) | Analyzing editorial characteristics or formulating content hypotheses. |
| [Monetization](./references/monetization.md) | Evaluating monetization, policies, licensing, or production costs. |
| [Report Template](./references/report-template.md) | Generating and validating the final output artifacts. |
| [Niche Profile Schema](./schemas/niche-profile.schema.json) | Generating or structurally validating the structured profile. |


Do not load references for platforms outside the research scope.

Do not load all references by default.

Treat cross-references inside specialized documents as methodological dependencies, not as instructions to load every referenced document immediately.

Load a dependency when the corresponding operation becomes necessary.

Avoid rereading references already available in the current context unless verification or context recovery is required.

## Research Capabilities and Limitations

Use available research tools and authorized integrations to collect publicly accessible information.

Do not require:

- API credentials.
- Paid analytics services.
- Platform-specific integrations.

Respect access permissions, authentication requirements, rate limits, and platform protections.

Do not bypass access restrictions.

Do not retrieve or reproduce protected media without appropriate authorization.

When external research capabilities or relevant public information are unavailable:

- Explain the limitation.
- Request relevant public links or user-provided public evidence when necessary.
- Continue with the analysis supported by the available evidence.
- Identify unsupported conclusions as unknown or unverified.

Do not analyze private channel analytics.

## Niche Discovery Workflow

1. Load `references/niche-discovery.md`.
2. Establish the creator profile, objectives, and constraints.
3. Generate candidate niches.
4. Perform exploratory screening.
5. Investigate shortlisted candidates.
6. Evaluate and compare candidates.
7. Formulate preliminary recommendations.
8. Record user selection status.
9. Generate the discovery outputs.

Load the appropriate platform collection references when collecting evidence.

Apply the reduced sampling approach defined in `references/niche-discovery.md`.

Use the reduced metric set defined in `references/metrics.md` when quantitative analysis is necessary.

Load `references/content-patterns.md` only when editorial analysis materially supports candidate comparison.

Use `references/monetization.md` for screening-level monetization and policy assessment.

Do not perform a complete benchmark of every candidate.

Do not treat a recommended niche as selected unless the user confirms it or explicitly delegates the selection.

Transition to Niche Benchmark only when a niche has been selected and further benchmarking has been requested or authorized.

## Niche Benchmark Workflow

### 1. Define the research scope

Establish:

- Selected niche and relevant subniches.
- Target audience and geographic market.
- Selected platforms and content formats.
- Research objectives and periods.
- Creator objectives and production constraints.

Review any existing discovery findings or user-provided evidence.

Load `references/data-confidence.md`.

### 2. Collect research evidence

Load the collection references corresponding to the selected platforms.

Identify relevant reference creators and collect publication samples using their collection methodologies.

Collect:

- Chronological samples.
- Candidate high-performing publications.
- Available public performance indicators.
- Observable editorial and production characteristics.

Preserve source references, sample memberships, observation dates, and data limitations.

Do not classify a publication as an exceptional performer solely because it appears in popularity-based search results.

Leave performance baselines and relative performance classification to the performance analysis stage.

### 3. Analyze performance

Load `references/metrics.md`.

Calculate supported performance indicators.

Establish comparable analytical groups and reference baselines.

Identify typical-performance examples and publications that outperform the observed baseline.

Document sample sizes, metric coverage, methodological limitations, and confidence.

### 4. Identify editorial patterns

Load `references/content-patterns.md`.

Identify observable editorial, narrative, visual, audio, and publishing characteristics.

Compare patterns across suitable analytical groups.

Extract transferable editorial principles.

Do not formulate final content hypotheses before evaluating production feasibility, monetization considerations, and material risks.

### 5. Evaluate production feasibility

Assess compatibility between the proposed content approach and the creator's resources.

Consider:

- Required knowledge and skills.
- Research and production effort.
- Editing complexity.
- Required tools and equipment.
- Original asset availability.
- Responsible automation opportunities.
- Ability to publish consistently.

Estimate requirements only when supported by sufficient evidence.

Load `references/monetization.md` when evaluating production costs and commercial-use terms.

Keep financial costs separate from human production effort.

### 6. Evaluate monetization and policies

Load `references/monetization.md` if not already loaded.

Investigate relevant:

- Monetization models.
- Eligibility requirements.
- Content and disclosure policies.
- Commercial-use rights.
- Licensing restrictions.
- Economic constraints.

Use current official documentation and preserve verification dates, applicable regions, and verification statuses.

Distinguish eligibility from approval and actual revenue generation.

### 7. Assess opportunities and risks

Consolidate findings concerning:

- Audience demand.
- Competitive conditions.
- Differentiation.
- Production feasibility.
- Content sustainability.
- Monetization opportunities.
- Policy and commercial risks.
- Barriers to entry.

Identify material uncertainties and limitations.

Avoid unsupported market-wide generalizations.

### 8. Formulate testable hypotheses

Apply the hypothesis methodology defined in `references/content-patterns.md`.

Base hypotheses on the findings from all previous stages.

Consider:

- Promising themes and subniches.
- Relevant content formats.
- Transferable editorial principles.
- Production feasibility.
- Monetization and policy constraints.
- Measurable validation criteria.

Recommend an initial testing approach appropriate to the creator's objectives and available resources.

Do not generate specific video topics, editorial backlogs, complete scripts, storyboards, or detailed publication schedules.

### 9. Generate the outputs

Load `references/report-template.md`.

Build the structured JSON profile.

Derive the human-readable Markdown report from the structured profile.

Validate both artifacts and correct inconsistencies before delivery.

## Evidence Reuse

Reuse relevant evidence from previous Discovery or Benchmark executions when available.

Before reusing evidence:

- Verify its relevance to the current research scope.
- Preserve its original sources and observation dates.
- Assess its freshness and confidence.
- Identify material changes in metric definitions or platform policies.
- Re-verify information when necessary.

Do not treat preliminary discovery conclusions as validated benchmark findings.

Do not repeat research solely because previously collected evidence originated in another execution.

## Research Execution Guidelines

Adjust research depth according to:

- Operating mode.
- Research objectives.
- Available tools.
- Evidence quality.
- Important unresolved questions.

For a focused initial benchmark, use approximately 10 to 30 search or page-reading operations as a planning guideline, not a strict requirement.

Niche Discovery may require more operations because multiple candidates are evaluated.

Apply the sampling guidelines defined in the specialized references proportionately.

Do not treat sample sizes or research-operation counts as quotas.

Continue researching when essential evidence is missing and additional collection is feasible.

Stop when the objectives have been sufficiently addressed or additional research is unlikely to materially improve the findings.

Document important coverage limitations and unresolved questions.

## Data Integrity Rules

Apply `references/data-confidence.md` throughout the research process.

- Never fabricate sources, creators, publications, metrics, or research findings.
- Preserve source attribution and relevant observation dates.
- Preserve numerical precision and distinguish unavailable information from zero.
- Distinguish observed facts, derived indicators, interpretations, assumptions, and recommendations.
- Separate public performance indicators from private platform analytics.
- Report material sample limitations and uncertainty.
- Do not infer causation from performance associations.
- Do not guarantee virality, audience growth, monetization approval, or financial results.

## Output

Generate two complementary artifacts when file creation is available.

### Structured Niche Profile

Generate a machine-readable JSON document following the canonical schema defined in `schemas/niche-profile.schema.json`.

Follow the output conventions and semantic validation rules defined in `references/report-template.md`.

### Human-readable Report

Generate a Markdown report derived from the structured profile.

Follow the mode-specific report structure defined in `references/report-template.md`.

Include the main findings, evidence, recommendations, material uncertainties, limitations, and next steps.

For Niche Discovery, use qualitative criterion ratings:

- High.
- Medium.
- Low.
- Unknown.

Explain the supporting evidence and the preferred direction of each criterion.

Do not use numeric scores unless the criteria and weights are explicitly documented.

### Naming

For Niche Discovery:

- `niche-discovery-<YYYY-MM-DD>.json`
- `niche-discovery-<YYYY-MM-DD>.md`

For Niche Benchmark:

- `benchmark-<niche>-<YYYY-MM-DD>.json`
- `benchmark-<niche>-<YYYY-MM-DD>.md`

When file creation is unavailable, return the structured profile and report directly in the conversation.

Return human-readable content in the language requested by the user.

## Scope

This skill is responsible for discovering, researching, evaluating, and benchmarking content niches.

It is not responsible for:

- Analyzing private channel analytics.
- Selecting specific video topics.
- Building editorial backlogs.
- Managing publication schedules.
- Generating complete video scripts.
- Creating storyboards.
- Producing or editing videos.
- Publishing content.
- Managing advertising campaigns.

Provide research outputs that can be consumed by subsequent workflows.

Remain independent of any specific application or content production system.