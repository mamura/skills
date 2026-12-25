---
name: niche-benchmark
description: >
  Discover, evaluate, and benchmark content niches for YouTube, YouTube Shorts, and TikTok using publicly available evidence. Identify reference channels, high-performing content, audience demand signals, editorial patterns, production requirements, monetization eligibility, and policy risks. Use when planning a new content channel, choosing between potential niches, researching competitors or reference channels, evaluating content formats, or developing an initial evidence-based content strategy, even if the user does not say "benchmark". Do not use for private channel analytics, video scripts, publishing schedules, or specific video ideas and editorial backlogs.
---

# Niche Benchmark
Discover and evaluate content niches through structured research, competitive benchmarking, and evidence-based analysis.

Help users understand content opportunities, production requirements, and potential risks before investing time and resources in content production.

Findings are evidence-based hypotheses, not guarantees. Follow the Data Integrity Rules.

## Operating Modes
Select the operating mode based on the user's current level of strategic definition.

### Niche Discovery
Use this mode when the user has not selected a niche or has insufficient information to make a decision.

Identify potential niches based on:
- User interests and professional experience.
- Existing knowledge and skills.
- Target audience.
- Content objectives.
- Available production time.
- Available tools and resources.
- Preferred content formats.
- Monetization objectives.

Research and compare a shortlist of potential niches. Recommend opportunities based on the available evidence, clearly identifying assumptions and uncertainties.

Read `references/niche-discovery.md`.

When sufficient information is available, recommend a niche for further benchmarking. Do not treat the recommendation as a confirmed user decision unless the user accepts it or explicitly delegates the choice.

### Niche Benchmark
Use this mode when the user has already selected a niche or approved a candidate identified during Niche Discovery.

Research reference channels, published content, editorial patterns, performance indicators, production requirements, and monetization conditions.

If the niche has already been defined, skip Niche Discovery unless the user requests a strategic reassessment.

If the user asks for a benchmark without naming a niche, use Niche Discovery first.

## Inputs
Identify the following information. Required inputs depend on the mode. Use the defaults for the others and record them as assumptions in the report.

| Input | Discovery | Benchmark | Default when missing |
| --- | --- | --- | --- |
| Niche and subniche | Not applicable | Required | None. Ask, or switch to Niche Discovery. |
| User interests and expertise | Required | Optional | None. Ask. |
| Primary objectives | Optional | Optional | Build an audience and reach monetization. |
| Target audience | Optional | Optional | Infer from the niche and state it as an assumption. |
| Preferred platforms | Optional | Optional | YouTube (long-form and Shorts) and TikTok. |
| Content formats and intended duration | Optional | Optional | Short-form and long-form. |
| Production resources, budget, and available time | Optional | Optional | Not specified. Flag feasibility conclusions as provisional. |
| Willingness to appear on camera or use personal narration | Optional | Optional | Not specified. Do not assume. |
| Use of artificial intelligence | Optional | Optional | Not specified. Report the AI use observed in reference content without assuming the user's. |
| Preferred language | Optional | Optional | The language of the conversation. |
| Geographic market | Optional | Optional | Unspecified (see below). |
| Research period | Optional | Optional | Last 12 months for high-performing publications and last 90 days for recent publications. |

Do not infer the user's target country exclusively from their preferred language. When the market is not specified, either ask (counted within the clarification limit) or record the market as unspecified and report findings by language instead of by country. Do not present country-specific monetization or policy conclusions without a confirmed region.

Ask no more than three clarification questions at a time, and only about information that prevents meaningful research. When necessary, document assumptions and proceed with the research that can be performed reliably.

## Research Capabilities and Limitations
Use available research and page-reading tools to collect publicly accessible information.

Do not require API credentials, paid services, or platform-specific integrations.

When additional authorized integrations are available, use them only within their documented capabilities and respect their access permissions.

Do not bypass authentication, access restrictions, rate limits, or platform protections.

Do not retrieve or reproduce protected media without appropriate authorization.

If external research capabilities are unavailable:
- Explain the limitation.
- Request relevant links or data from the user.
- Perform only the analysis supported by the available information.

## Research Process

Use the research process below when operating in Niche Benchmark mode.

When operating in Niche Discovery mode, follow the workflow defined in `references/niche-discovery.md`.

Apply the Research Execution Guidelines, Data Integrity Rules, and Output requirements to both operating modes.

### 1. Define the research scope
Establish the selected operating mode, target platforms, audience, geographic market, content formats, and research objectives.

Define a research period and collection strategy.

Document assumptions, constraints, and unavailable information.

Read:
`references/data-confidence.md`

### 2. Identify reference channels
Identify relevant creators and channels across different audience sizes and levels of maturity.

Avoid selecting only the largest or most successful channels.

Prefer references that are comparable to the user's intended audience, format, and production capabilities.

For YouTube research, read:
`references/collection-youtube.md`

For TikTok research, read:
`references/collection-tiktok.md`

### 3. Collect content samples
For each reference channel or account, collect available information about:
- High-performing publications.
- Recent publications.
- Publications representing typical performance.
- Content formats.
- Publication dates.
- Video durations.
- Public engagement indicators.
- Publishing frequency.

Distinguish publications across platforms and formats.

Record the source, collection date, and confidence level of collected information.

### 4. Analyze performance indicators
Calculate relevant indicators using the available sample.

Compare publications within comparable groups, considering:
- Platform.
- Content format.
- Publication age.
- Channel size.
- Sample size.
- Data availability.

Prefer medians when analyzing typical performance.

Identify publications that outperform the observed baseline without treating these results as evidence of causation.

Read:
`references/metrics.md`


### 5. Identify editorial patterns
Analyze observable characteristics of the collected publications, including:
- Recurring topics.
- Title structures.
- Content formats.
- Opening hooks, when observable.
- Narrative structures, when observable.
- Video durations.
- Calls to action.
- Visual approaches, when observable.
- Publishing patterns.

Distinguish directly observed characteristics from interpretations and hypotheses.

Do not claim to have inspected narration, editing, transitions, or visual content when only titles, descriptions, or metadata were available.

Extract transferable principles without reproducing the creative work of existing creators.

Read:
`references/content-patterns.md`

### 6. Evaluate production feasibility
Assess whether the proposed niche and content formats are compatible with the user's available resources.

Consider:
- Required knowledge and expertise.
- Estimated research effort.
- Production time.
- Editing complexity.
- Required software and equipment.
- Costs and commercial-use licenses of the tools involved, including AI, voice, music, and stock assets.
- Availability of original visual assets.
- Opportunities for responsible automation.
- Ability to publish consistently.
- Differentiation opportunities.

Present production requirements as estimates and explain the assumptions used.

### 7. Evaluate monetization and policy requirements
Research current monetization eligibility requirements and relevant platform policies.

Consider:
- Geographic eligibility.
- Audience and engagement requirements.
- Content originality.
- Reused and repetitive content.
- Artificial intelligence-generated content.
- Disclosure requirements.
- Copyright restrictions.
- Commercial-use terms of the AI tools, voices, music, and assets used in production.

Use official platform documentation whenever possible.

Record the verification date and applicable region.

If a requirement cannot be confirmed, mark it as unverified and provide the appropriate official verification source when available.

Do not estimate revenue without sufficient and relevant evidence.

Read:
`references/monetization.md`

### 8. Assess opportunities and risks
Identify:
- Audience demand signals.
- Competitive conditions.
- Differentiation opportunities.
- Production feasibility.
- Content longevity.
- Monetization considerations.
- Relevant policy risks.
- Data limitations.
- Potential barriers to entry.

Do not treat a sample of successful creators as representative of all creators in the niche.

When comparing candidate niches, explain the criteria and evidence supporting each assessment.

Avoid unsupported claims about market saturation or future profitability.

### 9. Formulate testable hypotheses
Translate the research findings into actionable content hypotheses at the theme or subniche level.

Suggest initial approaches based on:
- Promising themes and subniches.
- Relevant content formats.
- Potential publishing frequency.
- Production feasibility.
- Measurable validation criteria.

Recommend an initial testing period appropriate to the user's goals and available resources.

Distinguish recommendations from verified findings.

Leave specific video topics and editorial backlogs to a separate content research step. Do not generate complete scripts, storyboards, or detailed publication schedules.

### 10. Generate the outputs
Consolidate the findings into the structured profile and the report described in Output.

Provide a summary of the main conclusions, recommendations, uncertainties, and next steps.

Read:
`references/report-template.md`

## Research Execution Guidelines
Adjust research depth according to the scope, available tools, and quality of collected evidence.

For a focused initial benchmark, use approximately 10 to 30 search or page-reading operations as a planning guideline, not a strict requirement. Niche Discovery usually needs more, because several niches are compared.

Continue researching when essential evidence is missing and additional research is feasible.

Stop when the objectives have been sufficiently addressed or further collection is unlikely to improve the report.

Document all important research limitations.

## Data Integrity Rules
- Never fabricate channels, publications, sources, metrics, or research results.
- Attach a source and collection date to relevant quantitative observations.
- Identify whether metrics are exact, rounded, estimated, or unavailable.
- Mark unavailable information as unavailable, never as zero.
- Assign confidence levels using the methodology defined in `references/data-confidence.md`.
- Report the sample size and calculation method for analytical indicators.
- Separate public metrics from private analytics.
- Do not infer audience retention, click-through rates, revenue, or subscriber conversion from public view counts alone.
- Separate observed facts, interpretations, assumptions, and recommendations.
- Identify selection bias and limitations caused by unavailable data.
- Do not guarantee virality, monetization approval, audience growth, or financial results.

## Output
Generate two complementary artifacts when file creation is available. Both must come from the same collected evidence: build the structured profile first, then derive the report from it, so the two never disagree.

### Structured Niche Profile
A machine-readable JSON document, following the schema in `references/report-template.md`. It contains:
- Schema version, operating mode, generation date, language, and market.
- Confirmed user decisions, kept separate from provisional recommendations.
- The confirmed or proposed niche (or the candidate niches, in Niche Discovery).
- Target audience and platforms.
- Theme-level editorial opportunities and recommended formats.
- Research evidence, each item with its source, collection date, precision tag, and confidence level.
- Limitations and assumptions.

This document is the handoff to later editorial planning and content research steps.

### Report
A human-readable Markdown report.

For Niche Benchmark, include:
- Executive summary.
- Research scope.
- Niche evaluation.
- Reference channels.
- Content samples.
- Performance analysis.
- Editorial patterns.
- Production feasibility.
- Monetization requirements.
- Risks and limitations.
- Content hypotheses.
- Recommended testing approach.
- Sources.

For Niche Discovery, include:
- Executive summary and recommendation.
- Research scope and assumptions.
- Evaluation criteria.
- Comparison of the candidate niches, with the evidence behind each rating.
- Risks and limitations.
- Suggested next step (usually a Niche Benchmark of the chosen niche).
- Sources.

In Niche Discovery, rate each criterion qualitatively (high, medium, low, or unknown) and provide the supporting evidence.

Explain whether higher or lower ratings are desirable for each criterion.

Do not use numeric scores unless the criteria and weights are stated.

### Naming
- `benchmark-<niche>-<YYYY-MM-DD>.md` and `.json`.
- `niche-discovery-<YYYY-MM-DD>.md` and `.json`.

If file creation is unavailable, present the report and the structured data directly in the conversation.

Return human-readable content in the language requested by the user.

## Scope
This skill is responsible for discovering, researching, evaluating, and benchmarking content niches.

It is not responsible for:
- Analyzing private channel analytics.
- Choosing specific video topics or building editorial backlogs (handled by a separate content research step).
- Managing publication schedules.
- Generating complete video scripts.
- Creating storyboards.
- Producing or editing videos.
- Publishing content.
- Managing advertising campaigns.

Provide research outputs that can be consumed by subsequent editorial planning and content production workflows.