# Dispatch It Anywhere: booth demo repo

This is the public repository the Dispatch booth demo works in. Agents pick up issues here and open pull requests. A person reviews every pull request before it merges.

## What you'll see

1. An issue gets the `agent-ready` label.
2. The triage agent reads it and hands it to the coding agent.
3. The coding agent opens a draft pull request that links back to the issue.
4. A person reviews and merges it. Nothing reaches `main` without that review.

## The project

`relnotes` is a small command-line tool that turns a list of changes into release notes in Markdown.

```bash
printf 'feat: add search\nfix: handle empty input\n' | python -m relnotes
```

Run the tests:

```bash
python -m pip install pytest
python -m pytest
```

## Ground rules for this repository

- It's public, so it never holds secrets, internal links or customer data.
- Agents work on branches and open pull requests. `main` is protected.
- See [AGENTS.md](AGENTS.md) for how agents work here, and [CONTRIBUTING.md](CONTRIBUTING.md) for people.
