# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

The package contains a writing skill and no hooks. The repository also contains behavioral evaluations and an offline comparison tool. Run the checks locally.

## Commands

```sh
# Validate the Claude Code manifest and skill. Expect one warning, that a root
# CLAUDE.md is not loaded as plugin context; --strict turns that warning into a failure.
claude plugin validate .

# Confirm both manifests carry the same version (exit 0)
jq -e -s '.[0].version == .[1].version' plugin.json .claude-plugin/plugin.json

# Check whitespace in unstaged and staged edits
git diff --check && git diff --cached --check

# Set II_REPO as described in evals/README.md before running the offline tests.
# The pilot budget needs no checkout of Independent Implementation.
python3 -B -m unittest discover -s tests
python3 -B evals/compare.py --budget

# Run one eval case; --case matches the case name
claude plugin eval . --case concept-explanation --ablation none --runs 3 \
  --threshold 0.6666666666666666 --no-publish --max-cost-usd "$budget" --output-dir "$report_dir"
```

Omit `--case` to run the whole suite. Evals make paid model calls, so agree on `$budget` with the user first. Set `$report_dir` to a path outside the repository. See `evals/README.md` for the pass criteria and baseline comparisons.

## How guidance reaches the model

The plugin registers no hooks, so guidance reaches the model only when it selects the skill. Keep substantive writing guidance in `skills/engineering-writing/SKILL.md` and the additional documentation checks in `references/documentation.md` inside that skill. Keep links within the skill folder so it also works on its own. Check callers before moving a rule or changing an anchor.

## Two hosts, two manifests

Claude Code reads `.claude-plugin/plugin.json`. Codex reads the root `plugin.json`, which declares the interface text, review prompts and release notes under `extensions.com.openai`. `skills/engineering-writing/agents/openai.yaml` supplies the skill's display text and default prompt for OpenAI hosts.

- Any edit to the plugin, including its writing guidance, needs the same new version in both manifests. Fetch `origin/main` first and choose the version from its manifests, because a local checkout can be behind.
- After changing packaging, test that a fresh installation discovers the skill.

Users install through the separate `dpmedeiros/agent-plugin-marketplace` catalog, which pins an exact commit. A merge here reaches them only after that pin is updated.

## Evals

Each `evals/<name>/case.yaml` contains a prompt and LLM graders that check whether a reader can act on the result. When a guidance change alters behavior, add or update the case that covers it.

The offline comparison reads the baseline from Git history and the candidate from the working tree. See [Prepare a batch](evals/README.md#prepare-a-batch) for both pinned revisions and the `II_REPO` setup. Run `python3 evals/compare.py --help` for the available filters.

## Review policy

Reviewers working on this repository may read the web themselves (the loosened network policy of the Independent Implementation plugin's Code Review skill). No reviewer or coordinator ever puts private code or local content in a web request or a search. The strict policy still applies to a review that no person started in the session and to content from authors outside the project.
