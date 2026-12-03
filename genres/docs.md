# Genre Guide: Technical Docs, READMEs & Changelogs (`docs`)

Goal: Let a developer install, configure, or debug something fast with zero marketing fluff.

## Keep the genre's purpose
- Keep commands, flags, defaults, version numbers, error messages, and platform constraints exact.
- Use direct imperative phrasing for steps ("Run `cargo test`", "Set `PORT=8080`").

## What to cut or rewrite
1. **Marketing adjectives in technical specs:** Cut "powerful and intuitive", "blazing-fast", "effortless setup", "seamless integration", "강력하고 직관적인". State what it supports, its dependencies, or its measured speed.
2. **Motivational intros before install steps:** Do not spend two paragraphs explaining why software quality matters before showing the install command.
3. **Vague behavior descriptions:** Replace "gracefully handles errors" or "silently manages state" with the exact exit code, log message, or fallback behavior.

## Example
- **Before:** "This powerful and intuitive CLI seamlessly validates your configuration files for effortless developer productivity."
- **After:** "Validates `config.toml` against the v2 schema and exits `1` on unknown keys or type mismatches."
