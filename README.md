# Drater Skills

Free AI skills from Drater, a growth systems company. Each skill is a step-by-step
workflow that turns your AI assistant into a specialist for one problem in your marketing,
sales or funnel. It asks for what it needs, checks your situation and gives you a clear
plan.

## Use a skill in 30 seconds

1. Open the skill's folder below and open `ACTIVATION.md`.
2. Copy the prompt.
3. Paste it into ChatGPT, Claude, Gemini or another AI assistant that can open web links.

The assistant reads the workflow from this repository and starts straight away.

**If your assistant cannot open links:** open the skill's `STANDALONE.md`, copy the whole
file (or download it), paste or upload it into the chat and say "Run this workflow".

## Install a skill in Claude

Each skill is also a native Claude skill. Download the skill's ZIP from the
[Releases](../../releases) page. Do not unzip it.

- **Claude (web or desktop app):** open Customize, then Skills. Choose "+", then
  "Create skill", then "Upload a skill", and pick the ZIP. Code execution must be on
  (Settings, Capabilities). Availability depends on your Claude plan.
- **Claude Code:** unzip the file into `~/.claude/skills/` so that you get
  `~/.claude/skills/<skill-id>/SKILL.md`.
- **Codex and other tools that support Agent Skills:** unzip into that tool's skills folder
  (for Codex: `~/.agents/skills/`).

## Available skills

<!-- skills-table:start -->
| Skill | Comment keyword | Link to send | What it does |
|---|---|---|---|
| [Weekly Priorities (test skill)](skills/example-weekly-priorities/) |  |  | Test skill. Turns a messy task list into a ranked plan for the week, with one first action per task. Use to check an assistant can load a Drater skill and follow it. |
| [Sell the Free Thing on the First Screen](skills/web-signup-first-screen/) | FOLD | https://tally.so/r/PR5KEQ?skill=web-signup-first-screen | Checks what your free guide's sign-up page shows on a phone before any scroll, then rewrites the first screen so it sells the free thing, with the email field and button on it. |
| [Put Your Proof Where Your Promise Is](skills/youtube-header-proof-line/) | HEADER | https://tally.so/r/PR5KEQ?skill=youtube-header-proof-line | Checks whether your YouTube channel header shows proof next to its promise, finds proof you already state elsewhere on your channel, and rewrites the header line proof first. |
| [Lay Out Your Channel in the Order Your Promise Runs](skills/youtube-home-layout-path/) | PATH | https://tally.so/r/PR5KEQ?skill=youtube-home-layout-path | Checks whether your YouTube Home tab runs in the same order as the promise in your banner or bio, and writes a new section order and step-numbered playlist names so new visitors can follow it. |
| [Build a Bridge From What They Click to What They Need](skills/youtube-hook-bridge/) | BRIDGE | https://tally.so/r/PR5KEQ?skill=youtube-hook-bridge | Finds the gap between the Shorts topics people click and the skill you teach, then writes 3 bridge Shorts that open on the click topic and cross to your skill. Use for YouTube Shorts. |
| [Give Before You Ask: A Free Step Before Your Form](skills/youtube-lead-magnet-checklist/) | CHECKLIST | https://tally.so/r/PR5KEQ?skill=youtube-lead-magnet-checklist | Checks whether your YouTube channel offers a free step before your form, then writes a one-page checklist from your featured video, plus the link, opt-in page and delivery email. |
| [Put Your Ask on the Video They Find Today](skills/youtube-newest-video-ask/) | ASK | https://tally.so/r/PR5KEQ?skill=youtube-newest-video-ask | Finds the free offer your older YouTube titles already ask for, checks your newest video for an ask, and writes the title, first line and pinned comment that move one current ask onto it. |
| [Put Your Proof Where the Eyes Are](skills/youtube-proof-placement/) | PROOF | https://tally.so/r/PR5KEQ?skill=youtube-proof-placement | Checks if your YouTube client results get far fewer views than your popular videos, then writes the lines to place one real result inside the videos people already watch. |
| [Copy the Shape of Your Best Titles](skills/youtube-title-template/) | TITLES | https://tally.so/r/PR5KEQ?skill=youtube-title-template | Finds the titles on your YouTube channel that already say what the viewer gets, names their shape, then rewrites your vague titles in that shape using only facts you give. |
| [Point Your Winning Videos at One Door](skills/youtube-winning-videos/) | WINNERS | https://tally.so/r/PR5KEQ?skill=youtube-winning-videos | Finds the one story your most-viewed YouTube videos share, picks one next step for viewers, and writes closing lines, pinned comments and description lines that point every winner at it. |
<!-- skills-table:end -->

The same list is in [`catalog.json`](catalog.json) for tools.

## Compatibility and limits

- A skill runs inside your own AI assistant. Results depend on that assistant and on what
  you give it.
- Pasting the activation prompt only loads the workflow into the current chat. It does not
  install anything. Start a new chat and you paste it again.
- Some assistants cannot open web links, or only open some sites. Use the manual fallback.
- What we have tested on each platform is listed in
  [docs/COMPATIBILITY.md](docs/COMPATIBILITY.md). Untested means untested.
- Skills never ask for passwords or payment details and never tell your assistant to send
  your data anywhere.

## For the Drater team

How to publish a skill: [docs/PUBLISHING.md](docs/PUBLISHING.md).
Security rules: [SECURITY.md](SECURITY.md). Licence: [LICENSE](LICENSE).
