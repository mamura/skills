
# Report and Structured Profile

## Purpose

Define the output contract for Niche Discovery and Niche Benchmark.

Generate a structured JSON profile for machine consumption and a Markdown report for human consumption.

Build the structured profile first. Derive the report from the same information.

Do not introduce unsupported facts, metrics, or conclusions while generating the report.

## Contents

1. Output Conventions
2. Structured Profile
3. Data Model
4. JSON Schema
5. Niche Discovery Report
6. Niche Benchmark Report
7. Workflow Handoff
8. Validation

## 1. Output Conventions

Use:

- UTF-8 encoding.
- Valid JSON without comments or trailing commas.
- Semantic schema versioning.
- English property names and enumeration values.
- Snake case property names.
- ISO 8601 dates and timestamps.
- Unique identifiers for referenced records.
- The requested language for human-readable descriptions.

Represent unavailable scalar values as null.

Use empty arrays when no records exist or a collection is not applicable.

Explain material differences between unavailable, not applicable, and not evaluated information in the corresponding records or limitations.

Do not replace missing numeric values with zero.

Follow the evidence-handling and normalization rules defined in `references/data-confidence.md`.

### Naming

For Niche Discovery:

- `niche-discovery-<YYYY-MM-DD>.json`
- `niche-discovery-<YYYY-MM-DD>.md`

For Niche Benchmark:

- `benchmark-<niche>-<YYYY-MM-DD>.json`
- `benchmark-<niche>-<YYYY-MM-DD>.md`

Use a lowercase, URL-safe niche slug in benchmark filenames.

## 2. Structured Profile

Use one shared output contract for both operating modes.

Record the operating mode in `metadata.operating_mode`.

Keep the following information separate:

- Confirmed user inputs and decisions.
- Observed evidence.
- Derived indicators.
- Analytical findings.
- Assumptions.
- Recommendations.
- Testable hypotheses.

Do not require every analytical section to contain records when the operating mode or available evidence does not justify them.

### Niche Discovery

The profile must contain:

- Creator profile and research scope.
- Evaluated candidate niches.
- Evaluation criteria, ratings, and confidence.
- Supporting evidence.
- Comparative findings.
- Recommended candidates.
- Selection status.
- Risks, limitations, and next steps.

A selected niche is not required when the user has not confirmed or delegated the decision.

### Niche Benchmark

The profile must contain:

- Confirmed or delegated niche selection.
- Research scope.
- Reference creators and publications, when available.
- Public observations.
- Supported performance metrics.
- Editorial findings.
- Production and monetization assessments.
- Risks and limitations.
- Content hypotheses and recommended testing approach.

Document limitations when required research information could not be obtained.

## 3. Data Model

### Record identifiers

Use unique, stable identifiers within the generated profile.

Recommended prefixes:

| Record | Prefix |
| --- | --- |
| Niche | niche_ |
| Source | src_ |
| Evidence | ev_ |
| Creator | creator_ |
| Publication | pub_ |
| Metric | met_ |
| Finding | find_ |
| Pattern | pat_ |
| Requirement | req_ |
| Monetization model | model_ |
| Cost | cost_ |
| Risk | risk_ |
| Recommendation | rec_ |
| Hypothesis | hyp_ |

Use platform-native identifiers separately from internal record identifiers.

Do not change identifiers between the JSON profile and its corresponding Markdown report.

### Sources and evidence

Store source metadata once in `sources`.

Reference sources from evidence records using `source_ids`.

Preserve individual observations when the same metric was collected from different sources or snapshots.

Store original and normalized values separately when normalization changes their representation.

Use evidence references to connect collected observations to metrics, findings, assessments, risks, and recommendations.

Do not duplicate numerical observations in descriptive findings when an evidence or metric reference provides sufficient traceability.

### Decisions

Use `selection.status` to distinguish:

- Pending: the user has not selected a niche.
- Confirmed: the user selected or accepted the niche.
- Delegated: the user explicitly authorized the agent to select the niche.

Keep recommended niche identifiers separate from selected niche identifiers.

Do not change a pending selection to confirmed without user authorization.

### Analytical records

Define:

- Metrics as calculated observations.
- Findings as supported conclusions or interpretations.
- Patterns as classified editorial observations.
- Recommendations as proposed actions.
- Hypotheses as approaches that require validation.

Link downstream records to their supporting evidence or analytical records.

## 4. JSON Schema

The canonical structured profile contract is defined in:

`schemas/niche-profile.schema.json`

The schema defines the shared structure for both Niche Discovery and Niche Benchmark.

Use the schema version declared in the contract.

Validate the structured profile against the canonical schema and apply the semantic validation rules defined in section 8.

Do not maintain a duplicate schema definition within this reference.

Do not introduce undocumented properties or enumeration values.


## 5. Niche Discovery Report

Generate a human-readable Markdown report from the structured profile.

Use the following structure.

### Executive Summary

- Main recommendation.
- Primary reasons.
- Important trade-offs.
- Selection status.
- Main uncertainties.

### Research Scope and Creator Profile

- Creator objectives and expertise.
- Target platforms and markets.
- Available resources and constraints.
- Research methodology.
- Assumptions.

### Evaluation Criteria

Describe the criteria used, their preferred directions, and their relative importance to the creator's objectives.

### Candidate Comparison

Present the evaluated candidates in a comparative matrix.

Include qualitative ratings, supporting evidence, and confidence.

Distinguish preliminary observations from stronger findings.

Explain excluded candidates and deal-breakers when relevant.

### Opportunities and Recommendations

Present recommended niches, audiences, formats, potential value propositions, and differentiation opportunities.

Explain why the recommendations are appropriate.

Do not present a recommendation as a confirmed user decision.

### Risks and Limitations

Present material risks, missing information, research limitations, and unresolved requirements.

### Next Steps

Recommend further discovery, niche selection, or a focused Niche Benchmark.

### Sources

List relevant sources with collection or verification dates.

Reference evidence identifiers when necessary to preserve traceability.

## 6. Niche Benchmark Report

Generate a human-readable Markdown report from the structured profile.

Use the following structure.

### Executive Summary

Summarize:

- Main findings.
- Observed opportunities.
- Production feasibility.
- Monetization considerations.
- Main recommendations.
- Important uncertainties.

### Research Scope

Describe:

- Selected niche and subniche.
- Intended audience and geographic market.
- Platforms and formats.
- Research periods.
- Collection and sampling methods.
- Creator constraints and assumptions.

### Niche Evaluation

Present relevant demand signals, competitive conditions, differentiation opportunities, content sustainability, and identified limitations.

### Reference Creators

Present selected channels and profiles.

Include public observations, comparability, selection rationale, and important coverage limitations.

### Content Samples

Present relevant recent, typical, and high-performing publications.

Preserve publication identifiers, sample memberships, source references, and observation dates.

### Performance Analysis

Present supported metrics, analytical groups, baselines, sample sizes, coverage, and interpretation limitations.

Use comparable groups and the calculation rules defined in `references/metrics.md`.

### Editorial Patterns

Present:

- Recurring themes.
- Editorial formats.
- Titles and captions.
- Opening hooks.
- Narrative structures.
- Observable visual and audio characteristics.
- Duration and pacing.
- Calls to action.
- Publishing patterns.
- Performance associations.

Include only characteristics supported by the available inspection evidence.

### Production Feasibility

Present estimated production requirements, tools, costs, human effort, resource compatibility, and responsible automation opportunities.

Distinguish observations from estimates and assumptions.

### Monetization and Policy Requirements

Present relevant monetization models, eligibility requirements, originality restrictions, AI disclosures, commercial-use terms, and policy verification status.

Include current requirements and relevant announced changes.

### Risks and Limitations

Present material risks, mitigation opportunities, unresolved requirements, sample limitations, and uncertainties.

### Content Hypotheses

Present testable theme-level or format-level hypotheses.

Include supporting findings, proposed approaches, validation metrics, and conditions that would challenge the hypotheses.

### Recommended Testing Approach

Describe an appropriate initial testing period, potential publishing frequency, evaluation criteria, and review conditions.

Do not create detailed publication schedules.

### Sources

List relevant sources, collection dates, and policy verification dates.

Preserve traceability to the structured profile.

## 7. Workflow Handoff

Treat the structured profile as the canonical handoff artifact.

For subsequent Niche Benchmark execution, use:

- Selected niche.
- Target audience and formats.
- Creator objectives and constraints.
- Relevant discovery evidence.
- Research priorities and limitations.

For subsequent editorial planning and content research, use:

- Confirmed or delegated niche selection.
- Relevant themes and subniches.
- Editorial patterns.
- Performance findings.
- Transferable principles.
- Content hypotheses.
- Production constraints.
- Monetization and policy considerations.
- Outstanding uncertainties.

Do not allow downstream consumers to interpret recommendations as confirmed decisions.

Do not assume that a previously generated profile contains current metrics or policies.

Preserve the original collection and verification dates when reusing research.

Remain independent of any specific content production system or application.

## 8. Validation

Before delivering the artifacts, verify structural and semantic consistency.

### Structural validation

Verify that:

- The JSON is syntactically valid.
- The schema version is supported.
- Required properties are present.
- Property types and enumeration values are valid.
- Record identifiers are unique.
- All internal references resolve to existing records.

Use a JSON Schema validator when available.

Do not claim formal schema validation unless a validator was actually executed.

### Semantic validation

Verify that:

- Operating mode matches the research performed.
- Confirmed decisions are separate from recommendations.
- A pending selection does not contain a confirmed niche identifier.
- A confirmed or delegated selection references a valid niche record.
- Niche Benchmark has a confirmed or delegated niche selection.
- Evidence references resolve to appropriate sources.
- Publication records reference the correct creators.
- Platform-native identifiers are not duplicated within a platform.
- Identical creative content is identifiable across platforms when supported by evidence.
- Metrics follow the calculation and comparison rules defined in `references/metrics.md`.
- Derived metrics have sufficient supporting inputs.
- Coverage reflects valid observations.
- Pattern classifications follow `references/content-patterns.md`.
- Verified requirements include official supporting evidence, verification dates, and applicable scope.
- Assumptions, limitations, and unresolved conflicts remain identifiable.
- Recommendations and hypotheses reference their supporting findings.
- Missing information is not represented as zero.
- No unsupported predictions or guaranteed outcomes are presented.

### Report consistency

Verify that the Markdown report:

- Reflects the same operating mode and research scope as the JSON.
- Uses the same observations and calculated metrics.
- Preserves confidence classifications.
- Preserves material limitations and uncertainties.
- Does not contradict the structured profile.
- Does not introduce new unsupported conclusions.
- Uses the language requested by the user.

Correct inconsistencies before delivering the final artifacts.

When file creation is unavailable, return the structured JSON and its corresponding Markdown report directly in the conversation.
