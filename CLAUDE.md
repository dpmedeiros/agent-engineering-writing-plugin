# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

The package contains a writing skill and one startup hook. The repository also contains behavioral evaluations and an offline comparison tool. Run the checks locally.

## Commands

```sh
# Validate the Claude Code manifest, hook and skill. Expect one warning, that a root
# CLAUDE.md is not loaded as plugin context; --strict turns that warning into a failure.
claude plugin validate .

# Confirm both manifests carry the same version (exit 0)
jq -e -s '.[0].version == .[1].version' plugin.json .claude-plugin/plugin.json

# Check whitespace in unstaged and staged edits
git diff --check && git diff --cached --check

# Run offline tests and count the pilot calls without contacting a model
python3 -B -m unittest discover -s tests
python3 -B evals/compare.py --budget

# Run one eval case; --case matches the case name
claude plugin eval . --case concept-explanation --ablation none --runs 3 \
  --threshold 0.6666666666666666 --no-publish --max-cost-usd "$budget" --output-dir "$report_dir"
```

Omit `--case` to run the whole suite. Evals make paid model calls, so agree on `$budget` with the user first. Set `$report_dir` to a path outside the repository. See `evals/README.md` for the pass criteria and baseline comparisons.

## How guidance reaches the model

Both hosts use the standalone reminder in `hooks/hooks.json`. Keep substantive writing guidance in `skills/engineering-writing/SKILL.md` and the additional documentation checks in `references/documentation.md` inside that skill. Keep links within the skill folder so it also works on its own. Check callers before moving a rule or changing an anchor.

## Two hosts, two manifests

Claude Code reads `.claude-plugin/plugin.json` and finds `hooks/hooks.json` by convention. Codex reads the root `plugin.json`, which declares the hook, interface text, review prompts and release notes under `extensions.com.openai`. `skills/engineering-writing/agents/openai.yaml` supplies the skill's display text and default prompt for OpenAI hosts.

- Any edit to the plugin, including its writing guidance, needs the same new version in both manifests. Fetch `origin/main` first and choose the version from its manifests, because a local checkout can be behind.
- After changing hook registration or packaging, follow `docs/codex-hook-verification.md` and test that a fresh installation discovers the skill.

Users install through the separate `dpmedeiros/agent-plugin-marketplace` catalog, which pins an exact commit. A merge here reaches them only after that pin is updated.

## Evals

Each `evals/<name>/case.yaml` contains a prompt and LLM graders that check whether a reader can act on the result. When a guidance change alters behavior, add or update the case that covers it.

The offline comparison reads the baseline from Git history and the candidate from the working tree. Use a checkout with the baseline commit available. For cases that share Independent Implementation instructions, set `II_REPO` to a local clone with the pinned revision if it is outside `~/Projects/agent-independent-implementation-plugin`. Run `python3 evals/compare.py --help` for the available filters.
