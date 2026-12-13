---
description: Run the plan -> develop -> review pipeline on a task using the planner, developer, and reviewer subagents in sequence.
argument-hint: <task description>
---

Run the following pipeline for this task: $ARGUMENTS

Execute these three steps strictly in sequence, each depending on the previous one's output (do not run them in parallel):

1. Call the `planner` subagent with the task description. Get back an implementation plan.
2. Call the `developer` subagent, giving it the original task plus the full plan from step 1. Get back a report of the changes made.
3. Call the `reviewer` subagent, giving it the original task, the plan from step 1, and the developer's report from step 2. Have it inspect the actual resulting code changes (e.g. via `git diff`) and report findings.

After all three steps complete, give the user a short summary: what was planned, what was built, and the review findings (and whether any of them need follow-up fixes). If the reviewer found important issues, ask the user whether they want you to address them before considering the task done.

Once the user is satisfied with the result (no unresolved important findings, or they've said to proceed anyway), ask whether they'd like to push the changes and open a pull request. If they say yes, call the `reviewer` subagent again and explicitly instruct it to commit the working tree's changes, push a branch, and open a pull request.
