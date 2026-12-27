# Engineering writing

Draft and revise documentation, change summaries, review comments and work messages for the intended reader. [Writing guide](skills/engineering-writing/SKILL.md)

These guidelines reflect Daniel Medeiros’s personal writing preferences. Adapt them to your audience and project.

Use the shared guide to help the next reviewer distinguish completed checks from unresolved risks. [Engineering workflows guide](https://github.com/dpmedeiros/agent-plugin-marketplace/blob/main/docs/engineering-workflows.md)

Architectural reduction review is now part of [Design Walkthrough](https://github.com/dpmedeiros/agent-design-walkthrough-plugin).

## Install the skills

For any application that supports Agent Skills, copy the full `skills/engineering-writing/` folder into that application's skills directory. Ask for the skill by name using the application's usual method.

For Codex and Claude Code, install the plugin from the shared marketplace. If you installed it from this repository's old marketplace, remove that copy before installing from the shared catalog. [Agent Plugin Marketplace](https://github.com/dpmedeiros/agent-plugin-marketplace)

### Install as a Claude Code plugin

```sh
claude plugin marketplace add dpmedeiros/agent-plugin-marketplace
claude plugin install engineering-writing@agent-plugin-marketplace
```

Start a new session and run `/engineering-writing:engineering-writing`.

Both plugins give a brief reminder to distinguish verified results from plans. Routine replies need no file lookup. The skill covers substantive explanations, corrections, handoffs and reviews. For guides and interface contracts it also points to [documentation checks](skills/engineering-writing/references/documentation.md).

### Install as a Codex plugin

```sh
codex plugin marketplace add dpmedeiros/agent-plugin-marketplace --ref main
codex plugin add engineering-writing@agent-plugin-marketplace
```

On a desktop client that supports repository marketplaces, add `dpmedeiros/agent-plugin-marketplace` in the Plugins directory and install **Engineering writing**. [OpenAI plugin packaging guide](https://developers.openai.com/plugins/build/plugins)

Start a new chat and select the Engineering writing skill. In Codex, you can also use `$engineering-writing:engineering-writing`.

## Example prompts

### Rewrite a setup guide

> Use Engineering Writing to revise `docs/setup.md` for someone joining the project. Put the first successful setup ahead of optional settings. Preserve the commands and links.

### Draft a pull request description

> Draft a pull request description from the current diff and test results. Explain what changed for users, what we verified and what still needs checking.

### Write a review comment

Give Engineering Writing the finding and the evidence behind it. Ask for a comment that tells the author which input triggers the problem and what happens when it does.

> Use Engineering Writing to revise this review comment. Explain how an empty batch reaches `events[0]` and what error the caller sees. Include a concrete way to reproduce it.

## Further reading

Matt Pocock's public skills cover [working with pull requests](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md), [writing instructions for agents](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md) and [working through design decisions](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md). They are optional resources under the [upstream MIT license](https://github.com/mattpocock/skills/blob/main/LICENSE).

## Maintain the plugin

Edit the writing rules in `skills/engineering-writing/SKILL.md` and its documentation reference. Follow the [evaluation guide](evals/README.md#prepare-a-batch) to set `II_REPO` and check the required Git revisions before running `python3 -B -m unittest discover -s tests`. After changing the skill, validate it and check that its links resolve from the skill folder. After changing how the plugin is packaged, test that a fresh installation discovers the Engineering writing skill.

Bump the version in `plugin.json` and `.claude-plugin/plugin.json` in the same change whenever you edit the plugin, including changes to bundled writing guidance. Give both manifests the same new version and verify it before committing and pushing.

## Support and license

Daniel Medeiros maintains the plugin. Use [GitHub Issues](https://github.com/dpmedeiros/agent-engineering-writing-plugin/issues) for questions and bug reports. See the [privacy policy](PRIVACY.md) and [terms of service](TERMS.md).

Licensed under [Apache-2.0](LICENSE).
