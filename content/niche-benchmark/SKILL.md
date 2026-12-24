---
name: niche-benchmark
description: Discover, evaluate, and benchmark content niches for YouTube, YouTube Shorts, and TikTok using publicly available evidence. Identify reference channels, high-performing content, audience demand signals, editorial patterns, production requirements, monetization eligibility, and policy risks. Use when planning a new content channel, comparing potential niches, researching competitors, evaluating content formats, or developing an initial evidence-based content strategy.
---

# Niche Benchmark
Discover and evaluate content niches through structured research, competitive benchmarking, and evidence-based analysis.

Help users understand content opportunities, production requirements, and potential risks before investing time and resources in content production.

Do not guarantee audience growth, virality, or revenue. 

## Operating Modes
Select the appropriate operating mode based on the user's current level of strategic definition.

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

## Inputs
Identify the following information:
- Niche and subniche, when defined.
- User's interests and expertise.
- Target audience.
- Preferred platforms.
- Content formats.
- Intended content duration.
- Content production resources.
- Available production time.
- Use of artificial intelligence.
- Preferred language.
- Geographic market.
- Primary objectives.

Use reasonable defaults for non-essential inputs.

Do not infer the user's target country exclusively from their preferred language.

Ask no more than three clarification questions at a time. When necessary, document assumptions and proceed with the research that can be performed reliably.

## Research Capabilities and Limitations
Use available research and page-reading tools to collect publicly accessible information.

Do not require API credentials, paid services, or platform-specific integrations.

When additional authorized integrations are available, use them only within their documented capabilities and respect their access permissions.

Do not bypass authentication, access restrictions, rate limits, or platform protections.

Do not retrieve or reproduce protected media without appropriate authorization.

If external research capabilities are unavailable:
- Explain the limitation.
- Request relevant links or data from the user.
- Perform only the analysis supported by the available
  information.
- Do not fabricate missing research results.

## Research Process

### 1. Define the research scope
Establish the selected operating mode, target platforms, audience, geographic market, content formats, and research objectives.

Define a research period and collection strategy.

Document assumptions, constraints, and unavailable information.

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

Do not invent missing publication metrics.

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
`references/data-confidence.md`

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
Translate the research findings into actionable content hypotheses.

Suggest initial approaches based on:
- Promising editorial topics.
- Relevant content formats.
- Potential publishing frequency.
- Production feasibility.
- Measurable validation criteria.

Recommend an initial testing period appropriate to the user's goals and available resources.

Distinguish recommendations from verified findings.

Do not generate complete scripts, storyboards, or detailed publication schedules.

### 10. Generate the benchmark report

Consolidate the findings into a structured research report.

Provide a summary of the main conclusions, recommendations, uncertainties, and next steps.

Read:
`references/report-template.md`

## Research Execution Guidelines
Adjust research depth according to the scope, available tools, and quality of collected evidence.

For a focused initial benchmark, use approximately 10 to 30 search or page-reading operations as a planning guideline, not a strict requirement.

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
Generate two complementary artifacts when file creation is available:

### Benchmark Report
A human-readable Markdown report containing:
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

### Structured Niche Profile
A machine-readable JSON document containing the confirmed or proposed niche, target audience, platforms, editorial opportunities, recommended formats, research evidence, and limitations.

Clearly distinguish confirmed user decisions from provisional recommendations.

Follow the output definitions in:
`references/report-template.md`

Use the following naming convention:
- `benchmark-<niche>-<YYYY-MM-DD>.md`
- `benchmark-<niche>-<YYYY-MM-DD>.json`

Use an appropriate generic filename when the research compares multiple niches.

If file creation is unavailable, present the report and structured data directly in the conversation.

Return human-readable content in the language requested by the user.

## Scope
This skill is responsible for discovering, researching, evaluating, and benchmarking content niches.

It is not responsible for:
- Analyzing private channel analytics.
- Managing publication schedules.
- Generating complete video scripts.
- Creating storyboards.
- Producing or editing videos.
- Publishing content.
- Managing advertising campaigns.

Provide research outputs that can be consumed by subsequent editorial planning and content production workflows.
