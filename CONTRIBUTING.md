# Contributing

Skills in this repository are written and published by the Drater team. We do not accept
outside pull requests for new skills. Issues reporting a broken link or a skill that gives
wrong instructions are welcome.

## For the Drater team

- You write only `skills/<id>/SKILL.md` and, if needed, `skills/<id>/references/*.md`.
- Every other file for a skill is generated. Never edit `STANDALONE.md`, `ACTIVATION.md`,
  the skill's `README.md`, `catalog.json` or the skills table in the root README by hand.
- Run `python3 scripts/skills.py build`, then `python3 scripts/skills.py check`, before
  every commit. `check` must pass.
- Full steps: [docs/PUBLISHING.md](docs/PUBLISHING.md).
