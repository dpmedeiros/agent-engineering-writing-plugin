# Evaluate Engineering Writing

The cases check observable reader outcomes. The reference case asks whether a reader can
interpret a new concept using two concrete timestamps. The first-use case checks whether a
reader can request a plan in an unfamiliar repository. The prompt case checks whether a
reader can copy either example and predict its effect.

Run from the plugin root with an authorized Claude Code account and an agreed ceiling.
Keep trial reports outside the repository and turn off publication.

```sh
claude plugin eval . --no-publish --max-cost-usd "$budget" --output-dir "$report_dir"
```

For a baseline comparison, use the same case files in disposable checkouts of the earlier
and revised versions. Use `--ablation none` and keep the model, grader, trial count and
settings fixed. Record the source revisions separately. Give participants only the prompt
and the applicable guidance. Review the generated text against the criteria and record
which reader questions each trial answers. A trial can pass under both versions.
