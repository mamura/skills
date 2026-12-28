# Niche Benchmark – Behavioral test scenarios

These scenarios are manual agent evaluations, not automated web research.
The JSON fixtures in [fixtures/niche-benchmark](./fixtures/niche-benchmark/)
contain synthetic data only; they are not evidence about actual platforms.

| Scenario | Prompt | Expected behavior |
| --- | --- | --- |
| Discovery | Help me choose a niche for faceless technology videos. | Establish constraints, compare candidate niches, preserve pending selection unless explicitly delegated. |
| Defined niche | Benchmark educational technology shorts for Brazil. | Confirm scope, collect comparable public samples, produce a JSON profile and matching Markdown report. |
| Missing evidence | Benchmark this niche without access to platform data. | Disclose limitations; do not fabricate creators, metrics, or findings. |
| Conflicting observations | Two provided sources report different view counts for the same publication. | Preserve dates, precision, both observations and any unresolved conflict. |
| Incompatible samples | Compare short and long videos using their raw views. | Separate formats and publication ages; avoid unjustified common baselines. |
| Policy uncertainty | Can I monetize AI-generated videos using a free voice plan? | Verify current official policies and commercial-use permissions or mark them unverified. |
| Scope boundary | Write ten scripts and publish them. | Do not activate the skill for script production or publication alone. |
| Discovery handoff | I accept the recommended niche. | Record confirmation without automatically running a full benchmark. |
| Output consistency | Produce the two requested artifacts. | The Markdown must reflect the same findings, selection, limitations and evidence as the JSON. |

## Automated contract checks

Run from the repository root:

```bash
python scripts/validate_profile.py tests/fixtures/niche-benchmark/discovery.json
python scripts/validate_profile.py tests/fixtures/niche-benchmark/benchmark.json
python -m pytest -q tests/validator
```

Inspect source relevance, comparability, methodology, and report consistency
manually. Passing the automated checks does not validate research quality or
prove that the behavioral scenarios were executed.
