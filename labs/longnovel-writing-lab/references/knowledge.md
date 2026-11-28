# Knowledge and provenance contract

`lab.json` schema version 1 identifies one lab. `workspace` and `role_map` paths
are resolved relative to the lab, after expanding `~`; absolute paths are allowed
for intentionally external storage. The default workspace stays lab-local.
`role_map` defaults to `~/src_code/dockerCopy/seedanceApi/novel/roleMap/roleMap.yaml`
in this lab. Expand `~` on the execution host before reading it. An explicit
configuration override takes precedence; `role_map: null` means use the brief's cast. `sources` is an explicit registry:

```json
{"id":"examples","kind":"sqlite","location":"/absolute/path/examples.db","purpose":"Find comparable causal reversals"}
```

Kinds are `markdown`, `sqlite`, `directory`, and `url`. Relative file locations
resolve against the lab. A configured source is not a claim it was read or is
available. Inspect SQLite schemas through read-only connections before querying.
Never package source contents automatically.

## Local structured evidence

`knowledge.sql` initializes the optional lab-owned
`workspace/knowledge/knowledge.sqlite3`. It supports arbitrary typed data points
and directed, evidence-backed relations. Use stable namespaced IDs, e.g.
`lesson:L-001`, `run:20261127-001`, `scene:20261127-001-v1-03`, `metric:video42-ctr`.
Kinds can include lesson, run, scene, source, character, audience observation,
technical claim, product, office policy or another domain-specific entity.
Relations can include `supported_by`, `derived_from`, `contradicts`,
`applied_in`, `measured_by`, or domain-specific verbs. Cross-lab references are
explicit source points with URIs; they do not import another lab's approval.

`source_uri` and `source_locator` identify exact artifacts and records; hashes
pin immutable inputs. Store extensible attributes as valid JSON objects in
`metadata_json`. Enable `PRAGMA foreign_keys = ON` on every write connection.
Relation endpoints must exist, and `evidence_uri` must identify supporting
evidence. Updating this local store does not authorize writing source databases.

The JSONL learning ledger is the authority for approval history; the database
is an evidence index, not a second approval authority. No automatic sync is
provided: index entries must cite their ledger record/version and be checked
against it before reuse. Future migrations must version the schema and preserve
existing evidence; the initializer only creates v1 tables if absent.

## Learning records

Append JSON objects to `learning/candidate_lessons.jsonl` with `lesson_id`,
`run_id`, `created_at`, `rule_type`, `pattern`, `evidence`, `general_rule`,
`exceptions`, `source_refs`, `predicted_effect`, `validation_status`,
`human_status`, `confidence`, and `related_lesson_ids`. For this fiction lab,
rule types are plot and behavior; other labs define types in their own rules.
Human status is pending, approved or rejected; validation is hypothesis,
cross_review_supported or audience_supported. Append decisions with timestamp,
decision evidence and the same lesson ID; latest explicit decision determines
current status. Preserve all earlier records. `approved_rules.md` contains only
explicitly approved rules with provenance. Rejections also enter
`rejected_lessons.jsonl`; effectiveness observations enter the CSV with sources.

Each run's `manifest.json` records lab ID, timestamps, status, settings, source
paths/hashes, prompt hashes, cast map if relevant, executor/context limitations,
artifact paths/hashes, selected version and review rubric versions. A completed
run must have verified saved drafts and reviews, comparison, report and sources.
