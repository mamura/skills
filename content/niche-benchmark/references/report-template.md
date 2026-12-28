# Report and Structured Profile

## Purpose

Define how research findings are consolidated, presented, validated, and transferred to subsequent workflows.

Generate two complementary artifacts:

- A structured JSON profile for machine consumption.
- A Markdown report for human consumption.

Build the structured profile first. Derive the Markdown report from it.

Do not introduce unsupported facts, metrics, or conclusions while generating the report.

## Contents

1. Output Conventions
2. Structured Profile
3. Record Relationships
4. JSON Schema
5. Niche Discovery Report
6. Niche Benchmark Report
7. Workflow Handoff
8. Validation

## 1. Output Conventions

Use:

- UTF-8 encoding.
- Valid JSON without comments or trailing commas.
- The schema version defined by the canonical contract.
- English property names and enumeration values.
- ISO 8601 dates and timestamps.
- Unique and stable record identifiers.
- The requested language for human-readable content.

Follow the property requirements and nullability rules defined in the canonical schema.

Use null for unavailable scalar values when permitted by the schema.

Use empty arrays when no records exist or a collection is not applicable, provided the schema permits them.

Distinguish unavailable, unknown, not applicable, and not evaluated information.

Explain material information gaps through the corresponding records and limitations.

Do not replace missing numeric values with zero.

Follow the evidence-handling rules defined in [Data Confidence](./data-confidence.md).

### Naming

For Niche Discovery:

- `niche-discovery-<YYYY-MM-DD>.json`
- `niche-discovery-<YYYY-MM-DD>.md`

For Niche Benchmark:

- `benchmark-<niche>-<YYYY-MM-DD>.json`
- `benchmark-<niche>-<YYYY-MM-DD>.md`

Use a lowercase, URL-safe niche slug in benchmark filenames.

Use the same generation date and filename stem for both artifacts.

## 2. Structured Profile

Use the shared structured profile contract for both operating modes.

Keep the following information distinguishable:

- Confirmed user inputs and decisions.
- Collected evidence.
- Derived indicators.
- Analytical findings.
- Assumptions.
- Recommendations.
- Testable hypotheses.
- Research limitations.

Populate all required properties.

Do not fabricate records merely to populate analytical sections.

### Niche Discovery

Prioritize:

- Creator profile and research constraints.
- Candidate niches and comparative assessments.
- Supporting evidence and confidence.
- Provisional recommendations.
- Selection status.
- Research priorities and limitations.

Do not require a selected niche when the user has not confirmed or delegated the selection.

Do not populate benchmark-level hypotheses or testing approaches during Niche Discovery.

### Niche Benchmark

Prioritize:

- Confirmed or delegated niche selection.
- Research scope and collection coverage.
- Reference creators and publications.
- Performance analysis.
- Editorial patterns.
- Production feasibility.
- Monetization and policy assessments.
- Opportunities and risks.
- Supported content hypotheses.
- Recommended testing approach.

When evidence is insufficient for a supported assessment or hypothesis, document the limitation instead of manufacturing a conclusion.

Do not force a testing approach when no suitable hypothesis can be formulated.

## 3. Record Relationships

### Identifiers

Use identifiers that remain unique and stable within the generated profile.

Recommended prefixes:

| Record | Prefix |
| --- | --- |
| Niche | niche_ |
| Source | src_ |
| Evidence | ev_ |
| Evidence conflict | conflict_ |
| Creator | creator_ |
| Publication | pub_ |
| Collection sample | sample_ |
| Analytical group | group_ |
| Metric | met_ |
| Performance classification | perf_ |
| Finding | find_ |
| Pattern | pat_ |
| Production feasibility | feas_ |
| Monetization model | model_ |
| Eligibility route | route_ |
| Requirement | req_ |
| Cost | cost_ |
| Cost estimate | estimate_ |
| Risk | risk_ |
| Recommendation | rec_ |
| Hypothesis | hyp_ |

Use platform-native identifiers separately from internal record identifiers.

Preserve existing identifiers when revising the same profile.

When reusing records from another profile, preserve their provenance and remap identifiers when necessary to avoid collisions.

### Evidence Traceability

Store source metadata once in `sources`.

Reference sources and evidence through the identifiers supported by the schema.

Preserve distinct observations from different sources or collection dates.

Preserve original values when normalization modifies their representation.

Preserve evidence lineage for derived and inferred observations.

Record conflicting observations without silently replacing or discarding them.

Link analytical records to the relevant evidence, metrics, and other supporting records.

Do not duplicate observations unnecessarily within the structured profile.

### Sampling and Analysis

Keep collection samples separate from analytical groups.

Collection samples describe how publications were selected.

Analytical groups describe how observations were organized for analysis and comparison.

Performance classifications describe analytical conclusions about individual publications.

Do not interpret membership in a candidate high-performing sample as evidence of exceptional performance.

### Decisions and Recommendations

Keep evaluated candidates, recommended niches, and selected niches distinct.

Preserve the user decision and any explicitly delegated authority.

A recommendation does not establish a confirmed decision.

A confirmed or delegated selection does not independently authorize a subsequent benchmark.

## 4. JSON Schema

The canonical structured profile contract is defined in:

[Niche Profile Schema](../schemas/niche-profile.schema.json)

The schema is the authoritative source for:

- Property names and definitions.
- Data types.
- Required and optional properties.
- Enumeration values.
- Nullability.
- Structural constraints.
- Conditional requirements.
- Schema version.

Consult the schema when generating the structured profile.

Do not maintain a duplicate schema definition in this reference.

Do not introduce undocumented properties or enumeration values.

Validate the generated profile against the canonical schema and apply the semantic validation rules defined in Section 8.

## 5. Niche Discovery Report

Generate the Markdown report using the following structure.

### Executive Summary

Present the main recommendation, supporting reasons, important trade-offs, selection status, and material uncertainties.

### Research Scope and Creator Profile

Describe the creator's objectives, expertise, resources, constraints, target markets, platforms, research methodology, and assumptions.

Distinguish requested research coverage from actual research coverage.

### Evaluation Criteria

Describe the criteria, preferred directions, and relative importance to the creator's objectives.

Explain any changes to the default evaluation criteria.

### Candidate Comparison

Present evaluated candidates in a comparative matrix.

Include:

- Qualitative ratings.
- Preferred criterion directions.
- Supporting evidence.
- Confidence levels.
- Main trade-offs.

Distinguish unknown ratings from unfavorable ratings.

Explain excluded candidates and confirmed deal-breakers when relevant.

Do not use numerical rankings without a documented scoring methodology.

### Opportunities and Recommendations

Present recommended niches, intended audiences, potential value propositions, suitable formats, and differentiation opportunities.

Explain the supporting evidence, production considerations, conditions, and remaining uncertainties.

Do not present recommendations as confirmed decisions.

### Risks and Limitations

Present material risks, missing information, unresolved requirements, evidence conflicts, and research limitations.

### Next Steps

Recommend further discovery, niche selection, or a focused Niche Benchmark when appropriate.

Identify research priorities that require further validation.

### Sources

List relevant sources with collection or verification dates.

Preserve traceability to the supporting evidence records.

## 6. Niche Benchmark Report

Generate the Markdown report using the following structure.

### Executive Summary

Summarize the main findings, opportunities, production feasibility, monetization considerations, recommendations, and uncertainties.

### Research Scope

Describe:

- Selected niche and subniche.
- Target audience and geographic market.
- Platforms and content formats.
- Research and collection periods.
- Collection and sampling methods.
- Creator objectives and constraints.
- Research coverage and unresolved questions.

Distinguish requested scope from actual coverage.

### Niche Evaluation

Present demand signals, competitive conditions, differentiation opportunities, content sustainability, and barriers to entry.

Qualify conclusions according to the available evidence.

### Reference Creators

Present relevant channels and profiles, selection rationale, public observations, comparability, and coverage limitations.

### Content Samples

Present relevant recent, typical-performance, and outperforming publications when supported.

Distinguish collection categories from analytical performance classifications.

Preserve publication identifiers, source references, sample membership, and observation dates.

### Performance Analysis

Present supported metrics, comparable analytical groups, reference baselines, sample sizes, metric coverage, and confidence.

Explain the baseline method and the actual multiplier when reporting relative performance.

Follow the calculation and comparison rules defined in [Performance Metrics](./metrics.md).

### Editorial Patterns

Present supported editorial observations, including relevant themes, formats, titles, hooks, narrative structures, visual and audio characteristics, durations, calls to action, and publishing patterns.

Include prevalence, inspection coverage, and performance associations when supported.

Distinguish observed characteristics from interpretations, hypotheses, and recommendations.

Follow the methodology defined in [Content Patterns](./content-patterns.md).

### Production Feasibility

Present production requirements and their compatibility with the creator's resources.

Include:

- Required skills, tools, and equipment.
- Estimated human production effort.
- Direct financial costs.
- Commercial-use requirements.
- Responsible automation opportunities.
- Material constraints and assumptions.

Distinguish known costs, estimated costs, and incomplete cost estimates.

Keep human effort separate from financial expenses unless labor valuation is explicitly supported.

### Monetization and Policy Requirements

Present relevant monetization models, eligibility routes, requirements, content policies, disclosure obligations, and commercial-use restrictions.

Identify:

- Applicable geographic scope.
- Relevant programs and features.
- Measurement windows.
- Verification status and dates.
- Effective dates and announced changes.
- Outstanding eligibility and licensing conditions.

Distinguish current requirements from future or unverified requirements.

Distinguish eligibility from approval and actual revenue generation.

Follow the methodology defined in [Monetization](./monetization.md).

### Risks and Limitations

Present material risks, mitigation opportunities, deal-breakers, unresolved evidence conflicts, sample limitations, and uncertainties.

### Content Hypotheses

Present supported theme-level or format-level hypotheses.

Include:

- Proposed approaches.
- Supporting findings and patterns.
- Expected outcomes.
- Validation metrics and criteria.
- Baseline or baseline establishment strategy.
- Comparison conditions.
- Production and policy constraints.
- Invalidation conditions.
- Readiness status.

Distinguish hypotheses from validated findings and forecasts.

### Recommended Testing Approach

Present the proposed testing period, potential publishing frequency, evaluation criteria, and review conditions.

Identify assumptions, dependencies, and limitations.

Do not create detailed publication schedules, specific video topics, or editorial backlogs.

When no supported testing approach is available, explain why.

### Sources

List relevant sources with collection and policy verification dates.

Preserve traceability to the structured profile.

## 7. Workflow Handoff

Treat the structured profile as the canonical handoff artifact.

### Discovery to Benchmark

Preserve:

- Confirmed or delegated niche selection.
- Target audience, market, platforms, and formats.
- Creator objectives and constraints.
- Relevant discovery evidence.
- Research priorities and limitations.

Do not reinterpret preliminary discovery findings as validated benchmark conclusions.

### Benchmark to Downstream Workflows

Preserve:

- Niche selection and research scope.
- Relevant themes and subniches.
- Performance findings and editorial patterns.
- Production feasibility and constraints.
- Monetization and policy considerations.
- Supported hypotheses and testing conditions.
- Outstanding uncertainties.

Do not allow downstream consumers to interpret recommendations as confirmed decisions.

Do not assume that previously collected metrics or verified policies remain current.

Preserve original evidence provenance, collection dates, and verification dates when reusing research.

Remain independent of any specific application or content production system.

## 8. Validation

Validate the structured profile before generating the Markdown report.

Correct structural and semantic inconsistencies before delivery.

### Structural Validation

Verify that the JSON:

- Is syntactically valid.
- Uses the supported schema version.
- Conforms to the canonical JSON Schema.

Use a compatible JSON Schema validator when available.

Enable date and date-time format validation when supported.

When formal validation is unavailable, perform a best-effort inspection and disclose the limitation.

Do not claim formal schema validation unless a validator was actually executed.

### Referential Integrity

Verify that:

- Record identifiers are unique.
- Internal references resolve to existing records of the expected type.
- Creator and publication relationships are consistent.
- Available platform-native identifiers are not duplicated within the same platform and entity type.
- Collection sample memberships are consistent.
- Analytical groups reference compatible creators, publications, and samples.
- Supporting evidence and analytical records are relevant to the records referencing them.
- Evidence lineage does not contain circular dependencies.

### Research Scope and Decisions

Verify that:

- The operating mode matches the research performed.
- Requested research periods and actual collection periods remain distinguishable.
- Research status reflects the actual completeness of the investigation.
- Confirmed decisions remain separate from recommendations.
- Selected niche references are valid.
- Delegated decisions preserve their authorization and rationale.
- Excluded candidates are not presented as suitable recommendations without documented reassessment.
- Discovery outputs do not contain benchmark-level hypotheses or testing approaches.

### Evidence Integrity

Verify that:

- Collected observations preserve their sources and collection dates.
- Reused evidence preserves original provenance.
- Original and normalized values are consistent.
- Derived and inferred observations have sufficient inputs and documented methods.
- Missing values are not represented as zero.
- Evidence conflicts reference the relevant observations.
- Resolved conflicts identify the selected evidence and supporting rationale.
- Unresolved conflicts do not support conclusions that depend on their resolution.
- Precision, confidence, assumptions, and limitations are represented consistently.

### Sampling and Performance

Verify that:

- Collection categories remain separate from performance classifications.
- Metric calculations follow the applicable methodology.
- Analytical groups contain comparable observations.
- Metric denominators reflect eligible sample items.
- Valid observation counts do not exceed eligible sample sizes.
- Coverage calculations are consistent with their denominators.
- Chronological completeness is not inferred from metric coverage.
- Baselines use compatible metrics and eligible observations.
- Leave-one-out baselines exclude the evaluated publication.
- Performance multipliers reference positive and compatible baselines.
- Typical-performance and outperformance classifications are independently supported.
- Cross-platform comparisons do not combine incompatible platform metrics.

### Editorial and Production Analysis

Verify that:

- Editorial observations are supported by available inspection methods.
- Pattern prevalence and inspection coverage use appropriate denominators.
- Performance associations are not presented as causal relationships.
- Production estimates preserve supporting assumptions and evidence.
- Feasibility conclusions reflect known creator resources and constraints.
- Human production effort remains distinct from direct financial costs.

### Monetization and Cost Analysis

Verify that:

- Verified requirements have appropriate official supporting evidence.
- Geographic scope and verification dates are preserved.
- Current and future requirements remain distinguishable.
- Eligibility routes reference their applicable requirements.
- Alternative eligibility routes are not incorrectly combined.
- Numeric requirements preserve metric definitions and measurement windows.
- Commercial-use permissions match the relevant provider, plan, asset, and intended use.
- Unverified permissions are not presented as granted rights.
- Cost estimates use compatible currencies and documented allocation methods.
- Currency conversions have supporting evidence.
- Partial cost subtotals are not presented as complete production costs.
- Labor valuation is included only when supported.

### Recommendations and Hypotheses

Verify that:

- Recommendations reference relevant supporting evidence and findings.
- Recommendations do not contradict confirmed hard constraints or verified requirements.
- Hypotheses preserve relevant feasibility, policy, and risk conditions.
- Validation criteria are measurable.
- Baseline strategies are appropriate to the proposed tests.
- Competitor performance is not automatically treated as an achievable target.
- Testing approaches reference existing and suitable hypotheses.
- Testing requirements are compatible with known creator resources.
- Expected outcomes are not presented as forecasts or guarantees.

### Report Consistency

Verify that the Markdown report:

- Reflects the operating mode and research scope of the structured profile.
- Uses the same observations and calculated metrics.
- Preserves material confidence classifications.
- Preserves selection status, conditions, and unresolved requirements.
- Communicates material assumptions and limitations.
- Does not introduce unsupported conclusions.
- Does not contradict the structured profile.
- Uses the language requested by the user.

When corrections require new findings or changes to research conclusions, update the structured profile first and regenerate the affected report sections.

When file creation is unavailable, return both artifacts directly in the conversation.