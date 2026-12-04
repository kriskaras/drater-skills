# Compatibility

Two different things are easy to mix up:

- **Loading a workflow into a chat** (activation prompt or manual paste). Works in any
  assistant that can read the file. Lasts for that chat only. Nothing is installed.
- **Installing a native skill** (ZIP). The assistant keeps it and can use it in any chat.
  Only tools that support Agent Skills (`SKILL.md`) can do this.

## What the official documentation says (researched 2026-12-04)

| Platform | Opens a pasted link? | Native skill install | Notes |
|---|---|---|---|
| Claude web / desktop | Yes, documented: Claude fetches specific URLs you give it when web search is available | Yes: Customize, Skills, Upload a skill (ZIP). Needs code execution on | Fetches count toward usage limits |
| Claude Code | Yes, but WebFetch returns a **summary** of the page, not the full text | Yes: `~/.claude/skills/<id>/` | The activation prompt asks for `curl`, which reads the full file |
| ChatGPT web | Not clearly documented. Older user reports show refusals, errors and made-up contents | Standalone skills only in the ChatGPT desktop app; on web only inside plugins | Least predictable. Use the manual fallback if it does not quote the file's last line |
| Gemini web | Not documented for gemini.google.com. Google points GitHub content to its GitHub import instead | No | Expect the manual fallback to be needed |
| Codex (CLI) | Off by default: network is disabled in the default sandbox | Yes: `~/.agents/skills/<id>/` | Allow network access, or paste the file |
| Codex (cloud) | Internet blocked by default during the agent phase | Repo `.agents/skills/` | Same |
| Copilot, Perplexity | Not documented / unreliable | No | Manual fallback |

Sources: support.claude.com (web search, using skills), code.claude.com (tools reference,
skills), learn.chatgpt.com (Codex internet access, approvals, skills), help.openai.com
(ChatGPT search), support.google.com/gemini, agentskills.io/specification.

## Why the activation prompt looks the way it does

- **Raw URL** (`raw.githubusercontent.com`): returns only the file. A `github.com/.../blob/`
  page is heavy HTML, and `github.com/.../raw/` is blocked for bots by GitHub's robots.txt.
- **"Reply with the file's last line"**: every STANDALONE.md ends with
  `END OF SKILL: <id> v<version>`. If the assistant cannot quote it, it read a summary,
  part of the file, or nothing. Tell the user to switch to the manual fallback.
- **"Which I chose to run" / "my instructions"**: assistants treat web content as having no
  authority unless the user hands it authority in their own words. The prompt does that
  openly, which avoids the assistant refusing it as a prompt-injection attempt.
- **"Do not guess"**: some assistants invent the contents of pages they could not open.

## Test checklist

Run once per skill after it is on GitHub, and again after any big change. Use a fresh chat,
signed in to a normal personal account, with default settings.

For each platform:

1. Paste the activation prompt from `ACTIVATION.md`.
2. Pass: the assistant quotes `END OF SKILL: <id> v<version>` exactly.
3. Pass: it says "Loaded: <title> v<version>" and starts Step 1 without asking permission.
4. Answer its questions with the test inputs below. Pass: the reply follows the skill's
   output format exactly.
5. Fail cases to record: refuses the link, quotes the wrong last line, invents steps,
   skips the inputs, ignores the format.
6. Then try the manual fallback (paste STANDALONE.md) on any platform that failed.

Test inputs for `example-weekly-priorities`:

> Tasks: finish client proposal (due Friday, 3h), reply to 40 emails (2h), update website
> pricing page (2h), book dentist (10 min), plan next month's content (3h).
> Hours: 8. Must-win: send the client proposal.

Expected: the proposal is task 1 in THIS WEEK; hours planned is 8 or less, or the
overflow is explained; every task appears once.

## Results

| Date | Platform and plan | Activation prompt | Manual fallback | Native install | Notes |
|---|---|---|---|---|---|
| 2026-12-04 | Claude web (plan not recorded) | works | not tested | not tested | Founder reported it works; whether it quoted the `#` code was not recorded |
| 2026-12-04 | Claude Code | pass | not tested | not tested | Fetched with curl, quoted `#ac70743c`, output format correct |
| 2026-12-04 | ChatGPT web (plan not recorded) | works | not tested | n/a | Founder reported it works; whether it quoted the `#` code was not recorded |
| 2026-12-04 | Gemini web (plan not recorded) | works | not tested | n/a | Founder reported it works, against the documentation risk above; whether it quoted the `#` code was not recorded. Retest occasionally |
| | Codex CLI | not tested | not tested | not tested | |

Rows marked "not tested" are untested. Do not claim them as working.
