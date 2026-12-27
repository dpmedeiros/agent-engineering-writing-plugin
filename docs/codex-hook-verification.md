# Verify the Engineering Writing hook in Codex

Use this procedure after changing how the plugin registers or packages the writing reminder. At startup and after manual compaction, the hook should give the model a brief reminder to distinguish verified results from planned work. It should require no file lookup.

1. Use a scratch project and a disposable `CODEX_HOME`. Install the exact revision under test from a marketplace. For a release check, use the shared marketplace pin. Record the plugin revision and Codex version.
2. Open `/hooks`. Confirm that Engineering Writing registers one `SessionStart` handler from [`hooks/hooks.json`](../hooks/hooks.json) through the [portable manifest](../plugin.json). Review and trust the installed definition. Check that the command prints the reminder directly. Confirm separately that the host discovers `skills/engineering-writing/SKILL.md`.
3. Start a fresh thread and send a synthetic request. Inspect the first model request and confirm that it includes the reminder as developer context.
4. Run `/compact` in that thread and wait for compaction to complete. Send a second synthetic request. Confirm that its model request includes the reminder with the same wording.

A local scripted Responses endpoint can capture both requests without sending user content to a model service. Save the observed registration and delivery results with the release evidence. These checks establish that Codex delivered the reminder.

An earlier test covered Engineering Writing 0.5.15 at `c7d62075` with Codex CLI 0.179.0. The isolated test verified installation, trust and reminder delivery at startup and after manual compaction. [Published baseline evidence](https://github.com/dpmedeiros/llm-harness-md-files/blob/65aa8e008b2a8d5dfb9d889444b73526a96d958e/codex-hook-plugin-plan.md#published-package-verification) · [Codex hook trust](https://learn.chatgpt.com/docs/hooks#review-and-trust-hooks)
