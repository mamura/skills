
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

Use the following JSON Schema as the canonical output contract.

Schema version: `1.0.0`.

The schema defines the shared structure for both operating modes. Apply the semantic validation rules in section 8 in addition to schema validation.

```json
{
  "$schema": "https://json-schema.org/draft/2020-12/schema",
  "title": "Niche Benchmark Structured Profile",
  "type": "object",
  "additionalProperties": false,
  "required": [
    "metadata",
    "scope",
    "niches",
    "selection",
    "sources",
    "evidence",
    "creators",
    "publications",
    "metrics",
    "findings",
    "patterns",
    "monetization",
    "risks",
    "recommendations",
    "hypotheses",
    "testing_approach",
    "limitations"
  ],
  "properties": {
    "metadata": {
      "$ref": "#/$defs/metadata"
    },
    "scope": {
      "$ref": "#/$defs/scope"
    },
    "niches": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/niche"
      }
    },
    "selection": {
      "$ref": "#/$defs/selection"
    },
    "sources": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/source"
      }
    },
    "evidence": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/evidence"
      }
    },
    "creators": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/creator"
      }
    },
    "publications": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/publication"
      }
    },
    "metrics": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/metric"
      }
    },
    "findings": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/finding"
      }
    },
    "patterns": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/pattern"
      }
    },
    "monetization": {
      "$ref": "#/$defs/monetization"
    },
    "risks": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/risk"
      }
    },
    "recommendations": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/recommendation"
      }
    },
    "hypotheses": {
      "type": "array",
      "items": {
        "$ref": "#/$defs/hypothesis"
      }
    },
    "testing_approach": {
      "anyOf": [
        {
          "$ref": "#/$defs/testing_approach"
        },
        {
          "type": "null"
        }
      ]
    },
    "limitations": {
      "$ref": "#/$defs/string_array"
    }
  },
  "$defs": {
    "id": {
      "type": "string",
      "minLength": 1
    },
    "nullable_string": {
      "type": ["string", "null"]
    },
    "string_array": {
      "type": "array",
      "items": {
        "type": "string"
      }
    },
    "id_array": {
      "type": "array",
      "uniqueItems": true,
      "items": {
        "$ref": "#/$defs/id"
      }
    },
    "confidence": {
      "enum": ["high", "medium", "low", "unknown"]
    },
    "rating": {
      "enum": ["high", "medium", "low", "unknown"]
    },
    "precision": {
      "enum": ["exact", "rounded", "estimated", "unavailable", null]
    },
    "verification_status": {
      "enum": ["verified", "unverified"]
    },
    "platform": {
      "enum": ["youtube", "tiktok"]
    },
    "metadata": {
      "type": "object",
      "required": [
        "schema_version",
        "operating_mode",
        "generated_at",
        "language",
        "market"
      ],
      "properties": {
        "schema_version": {
          "const": "1.0.0"
        },
        "operating_mode": {
          "enum": ["niche_discovery", "niche_benchmark"]
        },
        "generated_at": {
          "type": "string",
          "format": "date-time"
        },
        "language": {
          "type": "string"
        },
        "market": {
          "$ref": "#/$defs/nullable_string"
        }
      }
    },
    "scope": {
      "type": "object",
      "required": [
        "objectives",
        "creator_profile",
        "platforms",
        "content_formats",
        "constraints",
        "confirmed_inputs",
        "assumptions",
        "research_period",
        "collection_log"
      ],
      "properties": {
        "objectives": {
          "$ref": "#/$defs/string_array"
        },
        "creator_profile": {
          "type": "object",
          "properties": {
            "interests": {"$ref": "#/$defs/string_array"},
            "expertise": {"$ref": "#/$defs/string_array"},
            "resources": {"$ref": "#/$defs/string_array"},
            "available_time": {"$ref": "#/$defs/nullable_string"},
            "budget": {
              "type": ["object", "null"],
              "properties": {
                "amount": {"type": ["number", "null"]},
                "currency": {"$ref": "#/$defs/nullable_string"},
                "period": {"$ref": "#/$defs/nullable_string"}
              }
            },
            "applicable_region": {"$ref": "#/$defs/nullable_string"},
            "production_preferences": {"$ref": "#/$defs/string_array"},
            "intended_ai_use": {"$ref": "#/$defs/string_array"}
          }
        },
        "platforms": {
          "type": "array",
          "items": {"$ref": "#/$defs/platform"}
        },
        "content_formats": {
          "$ref": "#/$defs/string_array"
        },
        "comparison_profile": {
          "$ref": "#/$defs/nullable_string"
        },
        "constraints": {
          "type": "array",
          "items": {
            "type": "object",
            "required": ["description", "type"],
            "properties": {
              "description": {"type": "string"},
              "type": {"enum": ["hard", "preference"]}
            }
          }
        },
        "confirmed_inputs": {
          "$ref": "#/$defs/string_array"
        },
        "assumptions": {
          "$ref": "#/$defs/string_array"
        },
        "research_period": {
          "type": "object",
          "required": ["recent", "high_performing"],
          "properties": {
            "recent": {"type": "string"},
            "high_performing": {"type": "string"}
          }
        },
        "collection_log": {
          "type": "object",
          "properties": {
            "queries": {"$ref": "#/$defs/string_array"},
            "selection_method": {"type": "string"},
            "access_failures": {"$ref": "#/$defs/string_array"},
            "access_context": {"$ref": "#/$defs/string_array"},
            "tool_limitations": {"$ref": "#/$defs/string_array"}
          }
        }
      }
    },
    "niche": {
      "type": "object",
      "required": [
        "id",
        "name",
        "subniche",
        "target_audience",
        "value_proposition",
        "platforms",
        "content_formats",
        "assessments"
      ],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "name": {"type": "string"},
        "category": {"$ref": "#/$defs/nullable_string"},
        "subniche": {"$ref": "#/$defs/nullable_string"},
        "target_audience": {"$ref": "#/$defs/nullable_string"},
        "value_proposition": {"$ref": "#/$defs/nullable_string"},
        "platforms": {
          "type": "array",
          "items": {"$ref": "#/$defs/platform"}
        },
        "content_formats": {"$ref": "#/$defs/string_array"},
        "themes": {"$ref": "#/$defs/string_array"},
        "assessments": {
          "type": "array",
          "items": {"$ref": "#/$defs/assessment"}
        },
        "exclusion_reason": {"$ref": "#/$defs/nullable_string"}
      }
    },
    "assessment": {
      "type": "object",
      "required": [
        "criterion",
        "preferred_direction",
        "rating",
        "confidence",
        "rationale",
        "evidence_ids"
      ],
      "properties": {
        "criterion": {"type": "string"},
        "preferred_direction": {
          "enum": ["higher", "lower", "context_dependent"]
        },
        "rating": {"$ref": "#/$defs/rating"},
        "confidence": {"$ref": "#/$defs/confidence"},
        "rationale": {"type": "string"},
        "evidence_ids": {"$ref": "#/$defs/id_array"},
        "limitations": {"$ref": "#/$defs/string_array"}
      }
    },
    "selection": {
      "type": "object",
      "required": [
        "status",
        "selected_niche_id",
        "recommended_niche_ids",
        "rationale"
      ],
      "properties": {
        "status": {
          "enum": ["pending", "confirmed", "delegated"]
        },
        "selected_niche_id": {
          "$ref": "#/$defs/nullable_string"
        },
        "recommended_niche_ids": {
          "$ref": "#/$defs/id_array"
        },
        "rationale": {
          "$ref": "#/$defs/nullable_string"
        }
      }
    },
    "source": {
      "type": "object",
      "required": ["id", "name", "type", "url"],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "name": {"type": "string"},
        "type": {
          "enum": [
            "official_platform",
            "official_documentation",
            "authorized_integration",
            "third_party",
            "search_result",
            "creator_statement",
            "user_provided",
            "other"
          ]
        },
        "url": {"$ref": "#/$defs/nullable_string"},
        "locale": {"$ref": "#/$defs/nullable_string"},
        "region": {"$ref": "#/$defs/nullable_string"},
        "last_updated": {"$ref": "#/$defs/nullable_string"},
        "limitations": {"$ref": "#/$defs/string_array"}
      }
    },
    "evidence": {
      "type": "object",
      "required": [
        "id",
        "subject_id",
        "field",
        "source_ids",
        "evidence_type",
        "original_value",
        "normalized_value",
        "collection_date",
        "observation_date",
        "precision",
        "confidence"
      ],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "subject_id": {"$ref": "#/$defs/nullable_string"},
        "field": {"type": "string"},
        "source_ids": {"$ref": "#/$defs/id_array"},
        "evidence_type": {
          "enum": [
            "observed",
            "reported",
            "derived",
            "inferred",
            "assumption",
            "user_provided",
            "recommendation"
          ]
        },
        "original_value": {},
        "normalized_value": {},
        "unit": {"$ref": "#/$defs/nullable_string"},
        "metric_definition": {"$ref": "#/$defs/nullable_string"},
        "collection_date": {
          "type": "string"
        },
        "observation_date": {
          "$ref": "#/$defs/nullable_string"
        },
        "precision": {"$ref": "#/$defs/precision"},
        "confidence": {"$ref": "#/$defs/confidence"},
        "confidence_rationale": {"type": "string"},
        "inspection_methods": {"$ref": "#/$defs/string_array"},
        "missing_reason": {"$ref": "#/$defs/nullable_string"},
        "access_context": {"$ref": "#/$defs/nullable_string"},
        "limitations": {"$ref": "#/$defs/string_array"}
      }
    },
    "creator": {
      "type": "object",
      "required": [
        "id",
        "platform",
        "name",
        "url",
        "native_id",
        "niche_ids",
        "evidence_ids"
      ],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "platform": {"$ref": "#/$defs/platform"},
        "native_id": {"$ref": "#/$defs/nullable_string"},
        "name": {"type": "string"},
        "handle": {"$ref": "#/$defs/nullable_string"},
        "url": {"type": "string"},
        "niche_ids": {"$ref": "#/$defs/id_array"},
        "relative_size": {"$ref": "#/$defs/nullable_string"},
        "comparability": {
          "enum": ["high", "partial", "low", "unknown"]
        },
        "selection_rationale": {"type": "string"},
        "flags": {"$ref": "#/$defs/string_array"},
        "evidence_ids": {"$ref": "#/$defs/id_array"}
      }
    },
    "publication": {
      "type": "object",
      "required": [
        "id",
        "creator_id",
        "native_id",
        "url",
        "platform_format",
        "sample_groups",
        "evidence_ids"
      ],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "creator_id": {"$ref": "#/$defs/id"},
        "native_id": {"$ref": "#/$defs/nullable_string"},
        "url": {"type": "string"},
        "title_or_caption": {"$ref": "#/$defs/nullable_string"},
        "publication_date": {"$ref": "#/$defs/nullable_string"},
        "platform_format": {"type": "string"},
        "format_status": {
          "enum": ["confirmed", "inferred", "unknown"]
        },
        "editorial_formats": {"$ref": "#/$defs/string_array"},
        "themes": {"$ref": "#/$defs/string_array"},
        "time_sensitivity": {
          "enum": ["evergreen", "time_sensitive", "unknown", null]
        },
        "sample_groups": {
          "type": "array",
          "uniqueItems": true,
          "items": {
            "enum": [
              "recent",
              "high_performing",
              "typical",
              "extended"
            ]
          }
        },
        "creative_group_id": {"$ref": "#/$defs/nullable_string"},
        "pinned": {"type": ["boolean", "null"]},
        "inspection_methods": {"$ref": "#/$defs/string_array"},
        "evidence_ids": {"$ref": "#/$defs/id_array"}
      }
    },
    "metric": {
      "type": "object",
      "required": [
        "id",
        "name",
        "method",
        "value",
        "unit",
        "analytical_group",
        "evidence_ids",
        "precision",
        "confidence"
      ],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "name": {"type": "string"},
        "method": {"type": "string"},
        "value": {"type": ["number", "null"]},
        "unit": {"$ref": "#/$defs/nullable_string"},
        "analytical_group": {"type": "string"},
        "creator_ids": {"$ref": "#/$defs/id_array"},
        "publication_ids": {"$ref": "#/$defs/id_array"},
        "evidence_ids": {"$ref": "#/$defs/id_array"},
        "input_metric_ids": {"$ref": "#/$defs/id_array"},
        "sample_size": {
          "type": ["integer", "null"],
          "minimum": 0
        },
        "eligible_sample_size": {
          "type": ["integer", "null"],
          "minimum": 0
        },
        "coverage": {
          "type": ["number", "null"],
          "minimum": 0,
          "maximum": 100
        },
        "baseline_metric_id": {"$ref": "#/$defs/nullable_string"},
        "precision": {"$ref": "#/$defs/precision"},
        "confidence": {"$ref": "#/$defs/confidence"},
        "limitations": {"$ref": "#/$defs/string_array"}
      }
    },
    "finding": {
      "type": "object",
      "required": [
        "id",
        "category",
        "statement",
        "evidence_ids",
        "confidence"
      ],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "category": {
          "enum": [
            "audience",
            "competition",
            "performance",
            "editorial",
            "production",
            "monetization",
            "policy",
            "risk",
            "other"
          ]
        },
        "statement": {"type": "string"},
        "niche_ids": {"$ref": "#/$defs/id_array"},
        "evidence_ids": {"$ref": "#/$defs/id_array"},
        "metric_ids": {"$ref": "#/$defs/id_array"},
        "confidence": {"$ref": "#/$defs/confidence"},
        "limitations": {"$ref": "#/$defs/string_array"}
      }
    },
    "pattern": {
      "type": "object",
      "required": [
        "id",
        "name",
        "category",
        "classification",
        "definition",
        "analytical_group",
        "publication_ids",
        "creator_ids",
        "evidence_ids",
        "confidence"
      ],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "name": {"type": "string"},
        "category": {"type": "string"},
        "classification": {
          "enum": [
            "isolated_observation",
            "preliminary_observation",
            "creator_level_pattern",
            "cross_creator_pattern"
          ]
        },
        "definition": {"type": "string"},
        "analytical_group": {"type": "string"},
        "publication_ids": {"$ref": "#/$defs/id_array"},
        "creator_ids": {"$ref": "#/$defs/id_array"},
        "evidence_ids": {"$ref": "#/$defs/id_array"},
        "prevalence_metric_id": {"$ref": "#/$defs/nullable_string"},
        "inspection_coverage_metric_id": {"$ref": "#/$defs/nullable_string"},
        "independence_assessment": {"$ref": "#/$defs/nullable_string"},
        "confidence": {"$ref": "#/$defs/confidence"},
        "limitations": {"$ref": "#/$defs/string_array"}
      }
    },
    "monetization": {
      "type": "object",
      "required": [
        "models",
        "requirements",
        "costs",
        "revenue_signals"
      ],
      "properties": {
        "models": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/monetization_model"
          }
        },
        "requirements": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/requirement"
          }
        },
        "costs": {
          "type": "array",
          "items": {
            "$ref": "#/$defs/cost"
          }
        },
        "revenue_signals": {
          "$ref": "#/$defs/id_array"
        }
      }
    },
    "monetization_model": {
      "type": "object",
      "required": [
        "id",
        "name",
        "type",
        "rationale",
        "evidence_ids",
        "confidence"
      ],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "name": {"type": "string"},
        "type": {"enum": ["platform_based", "external"]},
        "platform": {
          "enum": ["youtube", "tiktok", null]
        },
        "niche_ids": {"$ref": "#/$defs/id_array"},
        "rationale": {"type": "string"},
        "eligibility_routes": {
          "type": "array",
          "items": {
            "type": "object",
            "required": ["name", "requirement_ids"],
            "properties": {
              "name": {"type": "string"},
              "requirement_ids": {"$ref": "#/$defs/id_array"}
            }
          }
        },
        "evidence_ids": {"$ref": "#/$defs/id_array"},
        "confidence": {"$ref": "#/$defs/confidence"}
      }
    },
    "requirement": {
      "type": "object",
      "required": [
        "id",
        "category",
        "description",
        "region",
        "verification_status",
        "verification_date",
        "evidence_ids"
      ],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "category": {
          "enum": [
            "eligibility",
            "content_policy",
            "ai_disclosure",
            "commercial_disclosure",
            "copyright",
            "commercial_license",
            "other"
          ]
        },
        "platform": {
          "enum": ["youtube", "tiktok", null]
        },
        "description": {"type": "string"},
        "region": {"$ref": "#/$defs/nullable_string"},
        "locale": {"$ref": "#/$defs/nullable_string"},
        "verification_status": {
          "$ref": "#/$defs/verification_status"
        },
        "verification_date": {
          "$ref": "#/$defs/nullable_string"
        },
        "effective_date": {
          "$ref": "#/$defs/nullable_string"
        },
        "temporal_status": {
          "enum": ["current", "future", "unknown"]
        },
        "evidence_ids": {"$ref": "#/$defs/id_array"},
        "limitations": {"$ref": "#/$defs/string_array"}
      }
    },
    "cost": {
      "type": "object",
      "required": [
        "id",
        "description",
        "type",
        "amount",
        "currency",
        "evidence_ids",
        "confidence"
      ],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "description": {"type": "string"},
        "type": {
          "enum": [
            "one_time",
            "recurring",
            "usage_based",
            "optional"
          ]
        },
        "amount": {
          "type": ["number", "null"],
          "minimum": 0
        },
        "currency": {"$ref": "#/$defs/nullable_string"},
        "billing_period": {"$ref": "#/$defs/nullable_string"},
        "provider": {"$ref": "#/$defs/nullable_string"},
        "plan": {"$ref": "#/$defs/nullable_string"},
        "pricing_date": {"$ref": "#/$defs/nullable_string"},
        "assumptions": {"$ref": "#/$defs/string_array"},
        "evidence_ids": {"$ref": "#/$defs/id_array"},
        "confidence": {"$ref": "#/$defs/confidence"}
      }
    },
    "risk": {
      "type": "object",
      "required": [
        "id",
        "category",
        "description",
        "consequence",
        "mitigation",
        "evidence_ids",
        "confidence"
      ],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "category": {"type": "string"},
        "niche_ids": {"$ref": "#/$defs/id_array"},
        "description": {"type": "string"},
        "consequence": {"type": "string"},
        "mitigation": {"$ref": "#/$defs/nullable_string"},
        "deal_breaker": {"type": ["boolean", "null"]},
        "verification_status": {
          "$ref": "#/$defs/verification_status"
        },
        "evidence_ids": {"$ref": "#/$defs/id_array"},
        "confidence": {"$ref": "#/$defs/confidence"},
        "limitations": {"$ref": "#/$defs/string_array"}
      }
    },
    "recommendation": {
      "type": "object",
      "required": [
        "id",
        "type",
        "description",
        "rationale",
        "finding_ids",
        "confidence"
      ],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "type": {
          "enum": [
            "niche",
            "theme",
            "format",
            "editorial_principle",
            "production",
            "monetization",
            "next_step"
          ]
        },
        "niche_id": {"$ref": "#/$defs/nullable_string"},
        "description": {"type": "string"},
        "rationale": {"type": "string"},
        "finding_ids": {"$ref": "#/$defs/id_array"},
        "pattern_ids": {"$ref": "#/$defs/id_array"},
        "confidence": {"$ref": "#/$defs/confidence"},
        "assumptions": {"$ref": "#/$defs/string_array"},
        "limitations": {"$ref": "#/$defs/string_array"}
      }
    },
    "hypothesis": {
      "type": "object",
      "required": [
        "id",
        "proposed_approach",
        "expected_outcome",
        "validation_metric",
        "finding_ids",
        "invalidation_conditions",
        "confidence"
      ],
      "properties": {
        "id": {"$ref": "#/$defs/id"},
        "niche_id": {"$ref": "#/$defs/nullable_string"},
        "theme": {"$ref": "#/$defs/nullable_string"},
        "proposed_approach": {"type": "string"},
        "expected_outcome": {"type": "string"},
        "validation_metric": {"type": "string"},
        "baseline_metric_id": {"$ref": "#/$defs/nullable_string"},
        "finding_ids": {"$ref": "#/$defs/id_array"},
        "pattern_ids": {"$ref": "#/$defs/id_array"},
        "production_requirements": {"$ref": "#/$defs/string_array"},
        "assumptions": {"$ref": "#/$defs/string_array"},
        "invalidation_conditions": {"$ref": "#/$defs/string_array"},
        "confidence": {"$ref": "#/$defs/confidence"}
      }
    },
    "testing_approach": {
      "type": "object",
      "required": [
        "hypothesis_ids",
        "suggested_period",
        "validation_criteria"
      ],
      "properties": {
        "hypothesis_ids": {"$ref": "#/$defs/id_array"},
        "suggested_period": {"type": "string"},
        "suggested_frequency": {"$ref": "#/$defs/nullable_string"},
        "validation_criteria": {"$ref": "#/$defs/string_array"},
        "review_conditions": {"$ref": "#/$defs/string_array"}
      }
    }
  }
}
```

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
