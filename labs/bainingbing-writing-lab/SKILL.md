---
name: bainingbing-writing-lab
description: Write, adapt, and review Chinese novels with 白凝冰 as female protagonist (女主), narrating as 我 in her limited first-person perspective, with separate plot and behavior reviews.
---

# 白凝冰第一人称写作实验室

Read `lab.json`, `writeTech.md`, and `rules.md` beside this file. Resolve all
relative paths against this skill directory. Use the configured `workspace`
for persistent runs and learning; create it on first use if writable.

## Narrator and viewpoint

白凝冰 is the female protagonist (女主) and narrator: narrative “我” always
refers to her. Center the story on her goals, consequential choices and character
arc; a male lead may be another character, but is not the narrative center. Read the lab's
`rules.md` and `writeTech.md` before using the imported prompts. These local
viewpoint rules take precedence over template assumptions about a male narrator
or 白凝冰 as someone observed from outside. Preserve her established identity,
relationships, choices and responsibility; changing viewpoint does not make her
innocent or make another character the villain. Do not mechanically swap names
or genders. In dialogue, “我” belongs to the identified speaker.

Record narrator name, first-person viewpoint, narration time and her knowledge
at each major scene in the brief and manifest. Both reviews must flag viewpoint
leaks and accidental narrator changes with scene evidence. Correct these before
selecting the final draft, within the existing review categories and scores.

## Portable configuration

The bundled references were imported from the supplied OpenClaw template.
This section supersedes their host, path, integration, and runtime assumptions:

- Use `workspace/drafts/runs/<unique-run-id>/` for every run, including places
  the references abbreviate as `runs/`. Use `workspace/learning/` for ledgers
  and `workspace/techniques/` for the candidate catalog. All workspace paths resolve against this lab directory; use
  `lab.json.workspace` consistently if a different workspace is configured.
- Retrieve only sources configured in `lab.json.sources`, plus sources explicitly
  supplied for the task. Empty sources means local guidance only. Do not probe
  legacy host paths, nodes, corpora, databases, or production repositories.
- `role_map` defaults to
  `~/src_code/dockerCopy/seedanceApi/novel/roleMap/roleMap.yaml`. Expand `~`
  under the execution host’s user account and read this canonical role mapping
  before drafting. An explicit `lab.json.role_map` override takes precedence;
  set it to `null` to preserve user/source names and use the brief’s cast table.
  A role map must not remap the narrator away from 白凝冰.
  A configured but unreadable mapping is an error to report, not permission to
  invent one. Portrait, voice and publication integrations are optional.
- Use available execution tools. Separate writer/reviewer contexts only when
  permitted; otherwise label reviews as same-context editorial passes. No
  OpenClaw runtime or named agent is required.
- Slack, publication, Git pushes, external writes and artifact relay require
  a user request covering that action. Configuration alone does not authorize
  sending messages. Do not launch integrations as part of local writing.
- Historical examples, source counts and calibration claims in `references/template-writeTech.md`
  describe the imported template, not verified local data or approved lessons.
  Use no default duration or character-count target.

## Workflow

Use [the template workflow](references/template-workflow.md) for detailed
editorial procedures, subject to the portable configuration above.

1. Record the brief, constraints, cast, source provenance and prompt hashes in
   a new run's `brief.md`, `sources.md`, and `manifest.json`.
2. Retrieve a few relevant sources, local techniques and approved rules. Read
   [writer](references/writer.txt) and [plot reviewer](references/reviewer.txt).
   Draft, review, and make at most two plot revisions; preserve each version.
3. Save the strongest plot as `plot_locked.md` with its hash. Apply the writer's
   behavior pass and [behavior reviewer](references/behavior-reviewer.txt),
   with at most two revisions. Preserve event order, relationships and payoff.
   Report the two 100-point scores separately; never average them.
4. Compare versions, verify saved artifacts and select the best supported draft.
   Record limitations and evidence in `comparison.md` and `report.md`.
5. Append evidence-backed candidate lessons, keeping approval and validation
   separate. Follow [candidate catalog](references/candidate-catalog.md) to
   prepare reviewable evidence. Promote lessons only on an explicit decision.

For later feedback use [multi-day review](references/multi-day-review.md).
Only for requested deliveries read [Slack review](references/slack-rule-review.md)
or [artifact relay](references/artifact-relay.md). Use
[the knowledge contract](references/knowledge.md) for local structured evidence.
