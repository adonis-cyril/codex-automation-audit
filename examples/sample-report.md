# Weekly audit

Window: the seven complete local calendar days before this run.

## Summary

I reviewed the current automation prompts, matching skills, named docs, automation memories, and recent tasks. The scheduled run changed no files.

## Example automation

Tasks reviewed: three runs in the audit window.

Repeated change: the user had to stop an optional title step twice before the main work began.

Root cause: the automation prompt makes task naming part of startup.

### R1. Remove the optional title step

Target: `$CODEX_HOME/automations/example/automation.toml`

Existing rule checked: the startup title paragraph already owns this behavior.

Change type: Delete

Remove this paragraph:

```text
Rename the task before starting the main work.
```

Expected result: the main work starts at once.

Safety test: Run one normal task and confirm its main workflow starts, its safety limits remain, and no title tool is called. Roll back if the main workflow no longer starts.

Confidence: High

Status: Patch-ready

Reply with specific recommendation numbers, or approve all, and I will patch only the approved items.
