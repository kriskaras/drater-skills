---
name: example-weekly-priorities
description: Test skill. Turns a messy task list into a ranked plan for the week, with one first action per task. Use to check an assistant can load a Drater skill and follow it.
license: See LICENSE in the drater-skills repository
metadata:
  title: "Weekly Priorities (test skill)"
  version: "1.0.0"
  category: "example"
  status: "example"
  capabilities: "none"
  updated: "2026-12-04"
---

# Weekly Priorities (test skill)

This is a small test workflow. It proves that the assistant loaded the skill, asked for
the right inputs and returned the exact output format below. It needs no web access,
files or tools.

## Step 1: Ask for the inputs

Ask the user for all three in one message, then wait for the answer:

1. **Tasks:** everything on their mind this week, as a rough list. Any format is fine.
2. **Hours:** roughly how many hours they have for this work this week.
3. **Must-win:** the one result that would make the week a success.

If an answer is missing or unclear, ask once for that item only. If the user still does
not give it, use the defaults in `references/scoring.md` and say which default you used.

## Step 2: Score each task

Score every task with the rules in `references/scoring.md`. Do not invent tasks, deadlines
or hours the user did not give. If a task's time is unknown, ask or mark it "estimate".

## Step 3: Build the plan

- Rank tasks by score, highest first.
- Go down the ranked list and add each task that still fits within the available hours.
  Those are **This week**. Tasks that do not fit are **Later**. Round hours to the
  nearest quarter hour (10 minutes = 0.25h).
- A task that directly moves the must-win always goes in **This week**, even if that
  pushes something else out.
- For every task in **This week**, write one first action that takes under 10 minutes.

## Step 4: Reply in exactly this format

```
WEEKLY PLAN
Must-win: <the user's must-win>
Hours available: <hours>   Hours planned: <sum>

THIS WEEK
1. <task> — score <n> (<impact>+<deadline>+<cost>) — <hours>h — first action: <under-10-minute action>
2. ...

LATER
- <task> — score <n> — why it waits: <one short reason>

FIRST THING TODAY
<the first action of task 1>
```

Then ask one question: "Want me to adjust anything?" Stop there.

## Quality bar

- Every task the user gave appears exactly once, in **This week** or **Later**.
- Hours planned is not more than hours available, unless the must-win forced it. If it
  did, say so in one line under the plan.
- No made-up facts. Defaults and estimates are labelled.
