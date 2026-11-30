# How agents work in this repository

- Only pick up issues labeled `agent-ready`. When you start, replace it with `agent-working`.
- Work on a branch named `agent/<issue-number>-<short-name>`.
- Keep the change small and focused on the issue. Add or update a test for every behavior change.
- Run `python -m pytest` before opening a pull request, and say in the description that it passed.
- Open the pull request as a draft, link the issue (`Closes #<number>`) and label it `needs-human-review`.
- Never push to `main`, never change repository settings, and never add secrets or internal links.
- If the issue is unclear, comment on it with your question instead of guessing.
