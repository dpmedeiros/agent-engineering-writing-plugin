# Engineering writing

Draft and revise documentation, change summaries, review comments and work messages for the intended reader. [Writing guide](skills/engineering-writing/WRITING.md)

Architectural reduction review is now part of [Design Walkthrough](https://github.com/dpmedeiros/agent-design-walkthrough-plugin).

## Install the skills

For any application that supports Agent Skills, copy the full `skills/engineering-writing/` folder into that application's skills directory. Ask for the skill by name using the application's usual method.

### Install as a Claude Code plugin

Register this repository as a marketplace and install the plugin.

```sh
claude plugin marketplace add dpmedeiros/agent-engineering-writing-plugin
claude plugin install engineering-writing@engineering-writing
```

From a local clone, use `claude plugin marketplace add .` in place of the first command. Start a new session and run `/engineering-writing:engineering-writing`.

The plugin also tells every Claude Code session to read `WRITING.md` before its first reply, through a session-start hook that fires at the start and again after each compaction. The hook prints a reading instruction because the full guide exceeds Claude Code's limit for injected hook output. The guide itself says when to reread it, and the skill reads it only when it isn't already in context.

### Install as a Codex plugin

Register this repository as a marketplace and install the plugin.

```sh
codex plugin marketplace add dpmedeiros/agent-engineering-writing-plugin --ref main
codex plugin add engineering-writing@engineering-writing
```

From a local clone, use `codex plugin marketplace add .` in place of the first command. On a desktop client that supports repository marketplaces, add `dpmedeiros/agent-engineering-writing-plugin` in the Plugins directory and install **Engineering writing**. [OpenAI plugin packaging guide](https://developers.openai.com/plugins/build/plugins)

Start a new chat and select the Engineering writing skill. In Codex, you can also use `$engineering-writing:engineering-writing`.

## Further reading

Matt Pocock's public skills cover [working with pull requests](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md), [writing instructions for agents](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md) and [working through design decisions](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md). They are optional resources under the [upstream MIT license](https://github.com/mattpocock/skills/blob/main/LICENSE).

## Maintain the plugin

Edit the writing rules in `skills/engineering-writing/WRITING.md` and its linked references. After changing the skill, validate it and check that its links resolve from the skill folder. After changing how the plugin is packaged, test that a fresh installation discovers the Engineering writing skill.

Bump the version in `plugin.json` and `.claude-plugin/plugin.json` in the same change whenever you edit the plugin, including changes to bundled writing guidance. Give both manifests the same new version and verify it before committing and pushing.

## Support and license

Daniel Medeiros maintains the plugin. Use [GitHub Issues](https://github.com/dpmedeiros/agent-engineering-writing-plugin/issues) for questions and bug reports. See the [privacy policy](PRIVACY.md) and [terms of service](TERMS.md).

Licensed under [Apache-2.0](LICENSE).
