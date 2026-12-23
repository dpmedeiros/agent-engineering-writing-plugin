# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

This repository is a guidance-only plugin: Markdown writing rules, two manifests, one hook and behavioral evals. There is no application code, build step or CI, so run the checks below locally.

## Commands

```sh
# Validate the Claude Code manifest, hook and skill. Expect one warning, that a root
# CLAUDE.md is not loaded as plugin context; --strict turns that warning into a failure.
claude plugin validate .

# Confirm both manifests carry the same version (exit 0)
jq -e -s '.[0].version == .[1].version' plugin.json .claude-plugin/plugin.json

# Check whitespace in unstaged and staged edits
git diff --check && git diff --cached --check

# Run one eval case; --case matches the case name
claude plugin eval . --case concept-explanation --ablation none --runs 3 \
  --threshold 0.6666666666666666 --no-publish --max-cost-usd "$budget" --output-dir "$report_dir"
```

Omit `--case` to run the whole suite. Evals make paid model calls, so agree on `$budget` with the user first. Set `$report_dir` to a path outside the repository. See `evals/README.md` for the pass criteria and baseline comparisons.

## How guidance reaches the model

The guidance loads in layers, from every session down to a single kind of deliverable:

1. `hooks/hooks.json` prints a `SessionStart` reminder that points to `SKILL.md`.
2. `skills/engineering-writing/SKILL.md` holds the defaults for short replies and a table that routes each deliverable to a reference.
3. `skills/engineering-writing/WRITING.md` holds the rules shared by all substantive writing.
4. `skills/engineering-writing/references/*.md` hold the rules for one kind of deliverable.

Keep each rule in one file and link to it from the others. Put a rule at the deepest layer that still reaches every task that needs it. Files link to each other by heading anchor, so search for `#old-anchor` across the repository before renaming or moving a heading. The skill folder can also be installed alone, so its links must resolve within `skills/engineering-writing/`.

## Two hosts, two manifests

Claude Code reads `.claude-plugin/plugin.json` and finds `hooks/hooks.json` by convention. Codex reads the root `plugin.json`, which declares the hook, interface text, review prompts and release notes under `extensions.com.openai`. `skills/engineering-writing/agents/openai.yaml` supplies the skill's display text and default prompt for OpenAI hosts.

- Any edit to the plugin, including its writing guidance, needs the same new version in both manifests. Fetch `origin/main` first and choose the version from its manifests, because a local checkout can be behind.
- After changing hook registration or packaging, follow `docs/codex-hook-verification.md` and test that a fresh installation discovers the skill.

Users install through the separate `dpmedeiros/agent-plugin-marketplace` catalog, which pins an exact commit. A merge here reaches them only after that pin is updated.

## Evals

Each `evals/<name>/case.yaml` contains a prompt and LLM graders that check whether a reader can act on the result. When a guidance change alters behavior, add or update the case that covers it.
