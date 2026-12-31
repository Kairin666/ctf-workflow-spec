# Contributing to ctf-workflow-spec

Thank you for helping improve `ctf-workflow-spec`!

## Local Setup

```bash
git clone https://github.com/Kairin666/ctf-workflow-spec.git
cd ctf-workflow-spec
```

## Guidelines

1. Keep runtime dependencies at **zero** unless discussed in an issue first.
2. Every bug fix or new rule/metric must include unit tests or regression fixtures.
3. Never commit real credentials, private logs, or unverified third-party assets.
4. Keep PRs focused, with clear before/after CLI output in the description.

## Running Checks

`python -m unittest discover -s tests -v`
