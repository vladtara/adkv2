# Repository Guidelines

## Project Structure

This repository supports the four-day ADK v2 course with two Codex skills under `.agents/skills/`.

- `adkv2-tutor/` provides lessons, quizzes, and guided practice. Its course index lives in `references/course-map.md`.
- `adkv2-guru/` helps diagnose and fix lab failures. See `references/troubleshooting.md` and `scripts/agent_status.py`.

Each skill defines its behavior in `SKILL.md` and its display name and starter prompt in `agents/openai.yaml`. Check that referenced lab paths exist before running commands. Some examples assume a separate course checkout.

## Development and Validation

There is no build step. Run these checks from the repository root. Skill validation uses the Codex skill-creator installation and PyYAML.

```sh
validator="${CODEX_HOME:-$HOME/.codex}/skills/.system/skill-creator/scripts/quick_validate.py"
python3 "$validator" .agents/skills/adkv2-tutor
python3 "$validator" .agents/skills/adkv2-guru
```

These commands check skill names, frontmatter, and unfinished placeholders. Exercise the diagnostic helper offline with synthetic input.

```sh
printf '%s\n' '{"kind":"Agent","status":{"conditions":[{"type":"Ready","status":"False"}]}}' |
  python3 .agents/skills/adkv2-guru/scripts/agent_status.py
```

Expect `firstReportedFalse` to equal `Ready`. Exit code 0 means parsing succeeded.

## Style and Naming

Use lowercase, hyphenated skill names that match their directories. Indent YAML with two spaces and Python with four. Use `snake_case` for Python functions and files. Keep learner-facing guidance in Ukrainian by default. Preserve English technical terms, API identifiers, and commands.

## Testing Guidelines

No test framework, linter, or coverage threshold is configured. For helper changes, check stale generations, out-of-order conditions, malformed JSON, and redaction. Name new Python test files `test_*.py`. For lesson changes, verify slide numbers and transcript lines against local sources.

## Commit and Pull Request Guidelines

Git history contains only `Initial commit`. Use concise imperative subjects such as `Handle stale Agent conditions`. Describe the affected skill, behavior change, and checks run. Link related issues when available. Distinguish offline checks from live cluster results.

## Private Materials

Keep `.docs/` and `.env` local. Use synthetic examples in tests and remove credentials, raw tokens, and sensitive trace content from PR evidence.
