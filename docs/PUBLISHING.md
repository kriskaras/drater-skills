# Publishing a skill

Written for a person or an AI agent. Each step says what "done" looks like.
Commands run from the repository root.

**Before the first publish (once):** the file `.internal-terms.txt` (a list of private
words `check` blocks) is never committed; copy it from a teammate into the repo root, or
`check` refuses to run. On GitHub, turn on Settings, Security, "Private vulnerability
reporting". Make sure your commits use a GitHub no-reply email (`git config user.email`).

A skill for a Drater reel: read [WRITING-A-REEL-SKILL.md](WRITING-A-REEL-SKILL.md) first.

## 1. Create the skill from the template

```bash
mkdir -p skills/<id>/references
cp templates/SKILL.md skills/<id>/SKILL.md
```

- `<id>`: lowercase, hyphens, no "claude" or "anthropic", for example `funnel-lead-magnet-fix`.
- Fill in the frontmatter. `name` must equal `<id>`. Start with `status: "draft"`.
- Write the workflow. Put checklists and benchmarks in `references/*.md` and mention each
  one in SKILL.md as `references/<file>.md`.
- The workflow must still work with no web access, no file upload and no code execution:
  it asks the user for the missing information instead of guessing.

Done when: SKILL.md has no template text left.

## 2. Build the browser version

```bash
python3 scripts/skills.py build
```

This writes `STANDALONE.md` (SKILL.md plus every reference, in one file), `ACTIVATION.md`,
the skill's `README.md`, the catalogue entry and the root README table.

Done when: the command prints `build ok`.

## 3. Check consistency and safety

```bash
python3 scripts/skills.py check
```

It fails if a generated file differs from what SKILL.md would produce, the frontmatter
breaks the Agent Skills rules, a reference is never mentioned, or any file contains
something that looks like a credential or an internal Drater term.

Done when: `check ok`. Then read the whole diff yourself (`git diff`) for anything
private the scanner cannot know about: client names, real numbers from client accounts,
internal prompts.

## 4. Get the activation prompt

```bash
python3 scripts/skills.py prompt <id>
```

Done when: you have the prompt text. It is also in `skills/<id>/ACTIVATION.md`.

## 5. Test on each platform

The links only work after the commit is on GitHub. Push to `main` with `status: "draft"`
first (a draft is not shown in the README table), then run the checklist in
[COMPATIBILITY.md](COMPATIBILITY.md) and record the results there.

Done when: every row you claim as working has a date and a result.

## 6. Package the native skill

```bash
python3 scripts/skills.py package <id>
```

Writes `dist/<id>.zip` with the skill folder at the ZIP root, as claude.ai requires.
Optional deeper check with the official reference validator (`skills-ref validate
skills/<id>`), installed from github.com/agentskills/agentskills.

Done when: the ZIP uploads in Claude (Customize, Skills, Upload a skill) and the skill
appears in the list.

## 7. Update the catalogue

Set `status: "published"`, bump `version` if anything changed, set `updated` to today,
then run `build` and `check` again. `catalog.json` is updated by the build.

## 8. Publish a GitHub release

```bash
git add -A && git commit -m "Publish <id> v<version>"
git push origin main
gh release create <id>-v<version> dist/<id>.zip --title "<Title> v<version>" --notes "<one line>"
```

The tag must be exactly `<id>-v<version>`: the catalogue's `native_url` depends on it.

Done when: the `native_url` from `catalog.json` downloads the ZIP.

## 9. Put it into Tally

Copy into the Tally confirmation page:

- The prompt from step 4.
- The manual fallback link: the `standalone_page` link in `ACTIVATION.md`.
- Optionally the ZIP link (`native_url`) for Claude users.

Done when: you have opened the Tally confirmation page and pasted the prompt into a fresh
chat, and the skill started.

## Updating a live skill

Activation prompts point at `main`, so a merged change reaches everyone who already has
the prompt. Bump the version, run `check`, test once on one platform, then push. Never push
a half-written skill to `main` under an existing id.

## Licence decision

**Decided 2026-12-04: option A.** All rights reserved, plus permission to use the skills
free with your own AI assistant for yourself or your own business. No redistribution,
resale or reposting; links may be shared. The wording in `LICENSE` is custom, not a
standard licence, and has not been checked by a lawyer. Options considered (not legal
advice):

| Option | What people may do | Fit for lead magnets |
|---|---|---|
| **A. Keep "all rights reserved" + a one-line permission to use the skills in your own AI assistant for your own business** | Use it; not copy, resell or republish | Strongest protection. Custom wording, so ideally checked by a lawyer |
| **B. CC BY-ND 4.0** | Share unchanged copies, with credit to Drater, even commercially; no edited versions | Standard and well understood; copies keep the Drater name, which spreads the brand. Others can repost the files |
| C. CC BY-NC 4.0 | Share and edit, non-commercial only | Poor: your audience are businesses, so their own use is commercial |
| D. MIT or CC BY 4.0 | Anything, including resale and rebranding | Weakest: competitors can rebrand the skills |

To change the licence later, edit `LICENSE` and this section together.
