# Weekly automation prompt

Replace `<WORKSPACE_PATH>` before saving this prompt in Codex Automations.

```text
Use the personal skill `codex-automation-audit` from `$CODEX_HOME/skills/codex-automation-audit` in workspace `<WORKSPACE_PATH>`.

Run the weekly Codex automation and personal skill audit for the previous seven complete days. The scheduled run is read-only and recommendation-only. Inspect automation definitions, personal skill folders, named local docs, automation memories, and recent Codex tasks. Then give numbered, patch-ready recommendations.

Include changes the user made after a scheduled automation ran. Also include changes made after a personal skill was used by hand or from an automation.

If the user later replies in this same audit task with approved recommendation numbers or `approve all`, follow the skill's approval and patch mode. Patch only approved automation prompts, personal skill files, or named Markdown targets. Do not send external messages, change live apps, deploy, or touch unrelated repos as part of this audit.
```
