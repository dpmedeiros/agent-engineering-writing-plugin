# Engineering writing

Two standalone skills for engineering communication and design review.

- **Engineering writing** helps you draft and revise documentation, change summaries, review comments and work messages for the intended reader. [Writing guide](skills/engineering-writing/WRITING.md)
- **Architectural reduction review** checks whether a design can meet its current requirements with a smaller change. It also traces what can be removed when a proposal is rejected. [Review procedure](skills/architectural-reduction-review/SKILL.md)

## Install the skills

For any application that supports Agent Skills, copy the full `skills/engineering-writing/` or `skills/architectural-reduction-review/` folder into that application's skills directory. Ask for the skill by name using the application's usual method.

### Install as a Claude Code plugin

Register this repository as a marketplace and install the plugin.

```sh
claude plugin marketplace add dpmedeiros/agent-engineering-writing-plugin
claude plugin install engineering-writing@engineering-writing
```

From a local clone, use `claude plugin marketplace add .` in place of the first command. Start a new session and ask for a skill by name, or run `/engineering-writing:engineering-writing` or `/engineering-writing:architectural-reduction-review`.

The plugin also tells every Claude Code session to read `WRITING.md` before its first reply, through a session-start hook that fires at the start and again after each compaction. The hook prints one instruction, not the guide, because Claude Code truncates injected hook output at about 10,000 characters and the guide is 12.7 KB. The guide itself says when to reread it, and the skill reads it only when it isn't already in context.

### Install as a Codex plugin

Register this repository as a marketplace and install the plugin.

```sh
codex plugin marketplace add dpmedeiros/agent-engineering-writing-plugin --ref main
codex plugin add engineering-writing@engineering-writing
```

From a local clone, use `codex plugin marketplace add .` in place of the first command. On a desktop client that supports repository marketplaces, add `dpmedeiros/agent-engineering-writing-plugin` in the Plugins directory and install **Engineering writing**. [OpenAI plugin packaging guide](https://developers.openai.com/plugins/build/plugins)

Start a new chat and select a skill. In Codex, you can also use `$engineering-writing:engineering-writing` or `$engineering-writing:architectural-reduction-review`.

## Further reading

Matt Pocock's public skills cover [working with pull requests](https://github.com/mattpocock/skills/blob/main/skills/engineering/pr/SKILL.md), [writing instructions for agents](https://github.com/mattpocock/skills/blob/main/skills/productivity/writing-for-agents/SKILL.md) and [working through design decisions](https://github.com/mattpocock/skills/blob/main/skills/productivity/grill-me/SKILL.md). They are optional resources under the [upstream MIT license](https://github.com/mattpocock/skills/blob/main/LICENSE).

## Maintain the plugin

Edit the writing rules in `skills/engineering-writing/WRITING.md` and its linked references. Edit the design review procedure in `skills/architectural-reduction-review/SKILL.md`. After changing a skill, validate it and check that its links resolve from the skill folder. After changing how the plugin is packaged, test that a fresh installation discovers both skills.

## Support and license

Daniel Medeiros maintains the plugin. Use [GitHub Issues](https://github.com/dpmedeiros/agent-engineering-writing-plugin/issues) for questions and bug reports. See the [privacy policy](PRIVACY.md) and [terms of service](TERMS.md).

Licensed under [Apache-2.0](LICENSE).
