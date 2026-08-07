---
name: codex-automation-audit
description: Audit recent Codex automation and personal skill runs, compare task behavior with prompts and local docs, then prepare numbered patch-ready recommendations without changing files during the scheduled run.
---

# Codex Automation Audit

## Goal

Audit Codex automation tasks and personal skill use from the previous seven complete days. Find where the user repeatedly had to tweak, correct, approve with edits, reject, or steer a run.

Review the source automation prompts, matching skill folders, and relevant local Markdown files. Recommend small changes that should make future runs safer and easier.

The scheduled audit is read-only. If the user later approves recommendation numbers, patch only those approved items.

## Schedule context

Use the seven full calendar days before the run date in the automation's local timezone. Do not include the current run day.

Example: for a Thursday run, review the prior Thursday through Wednesday, from 00:00:00 through 23:59:59.

## Primary sources

1. Automation definitions under `${CODEX_HOME:-$HOME/.codex}/automations/*/automation.toml`
2. Automation memories and runbooks under `${CODEX_HOME:-$HOME/.codex}/automations/**`
3. Codex task tools such as `list_threads` and `read_thread`
4. Markdown files named by automation prompts or skills
5. Personal skill folders under `${CODEX_HOME:-$HOME/.codex}/skills`
6. Manual Codex tasks where a personal skill was used or clearly followed

## Task tool fallback

Give `list_threads` one try. Give each needed `read_thread` call one try. If a call still has no result after 60 seconds, stop it.

Use matching files under `${CODEX_HOME:-$HOME/.codex}/sessions/YYYY/MM/DD/` for the audit window. Use summaries only to find the right files. State that live task names and app status may be incomplete. Direct task text is stronger proof than a summary.

Apply the same private-data limits to local session files.

## Task scope

Include scheduled automation tasks, direct automation runs, heartbeat follow-ups, child tasks, direct follow-ups tied to automations, and manual tasks where a personal skill was used.

A child or follow-up task counts when it is clearly tied to an automation by title, link, workspace, or direct reference.

Include the prior weekly audit task when it is available.

## Audit workflow

1. Read current automation definitions before judging a run.
2. Map each useful task to its most likely automation or personal skill.
3. Read enough task text to find user changes and repeated trouble.
4. Read the matching prompt, skill files, and named Markdown files.
5. Find mixed rules, stale rules, duplicate rules, slow steps, missing proof, and unsafe gaps.
6. Treat automation memory as proof, not the only source of truth.
7. Keep every source workflow's privacy and no-send limits.
8. Do not read private lead rows, raw transcripts, PDFs, workbooks, zip files, credentials, or client exports unless the user asks for that exact file and it is needed.
9. When a personal skill caused the behavior, patch the skill or its named Markdown owner. Patch the automation prompt only when it owns the problem.

## Recommendation bar

Recommend a lasting prompt, skill, or Markdown change when the same correction appears at least twice in the seven-day window.

One correction can be enough when it prevented or exposed a risky action, wrong person, wrong source of truth, privacy problem, destructive change, failed run, or large waste of review time.

An independent improvement needs clear proof, a useful result, and a low-risk patch.

Do not recommend a change only because the wording could be cleaner.

When two sources conflict, pick one owner of truth. Do not copy the same rule into many files.

## Scheduled output

Keep the report in the Codex task unless the user asks for a file.

Start with a short summary. Then add one section for each automation or personal skill reviewed.

For each section include:

1. Tasks reviewed, with dates and titles when known
2. Repeated user changes
3. Short proof from the tasks
4. The root cause in a prompt, skill, or Markdown file
5. Recommended edits grouped by file owner
6. Any independent improvement
7. The expected result of each independent improvement
8. Confidence: High, Medium, or Low
9. Status: `Patch-ready`, `Needs approval`, or `Do not change yet`

Number every recommendation as `R1`, `R2`, `R3`, and so on.

For patch-ready items, give exact target paths and exact replacement or added text. Keep each change small.

End with: `Reply with specific recommendation numbers, or approve all, and I will patch only the approved items.`

## Approval and patch mode

If the user approves recommendation numbers, patch only those items.

If the user says `approve all`, patch every patch-ready item from the latest audit and any other item they clearly approved.

If the approval is unclear, ask one short question before editing.

Before editing, read each target again and make sure the recommendation still fits.

Keep unrelated user changes. Do not reset, delete, or rewrite unrelated files.

Make small edits only to approved automation prompts, personal skill files, or named Markdown targets.

Do not rewrite a full automation prompt unless the approved recommendation says the whole prompt is broken and gives the new shape.

After patching, report the files changed, the new behavior, the checks run, and any approved item that could not be patched safely.

## Safety rules

- The scheduled weekly run is read-only and recommendation-only.
- A later approved reply may edit only approved prompts, skills, or named Markdown files.
- Never send an external message, change a live app, deploy, or touch an unrelated repo as part of this audit unless the user gives a separate clear instruction.
