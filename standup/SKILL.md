---
name: standup
description: Run agent-driven daily alignment, create work tickets, and produce end-of-day reviews. Use when the user asks for a standup, morning alignment, daily plan, task or ticket creation, an EOD review, or a progress summary.
---

# Daily Alignment

Help the user align on active work, turn direction into an execution plan, and summarize progress at the end of the day.

## Operating principle

Report what the available sources show, let the user correct or redirect, and then execute approved work autonomously within the tools and permissions available.

Never assume a particular employer, identity, project key, ticket hierarchy, local path, or collaboration platform. Discover these from the current environment or ask the user when a missing value materially affects the result.

## Detect the mode

- Treat requests such as “standup,” “morning,” “align,” or “daily plan” as Daily Alignment.
- Treat requests such as “create a ticket,” “add task,” or “new issue” as Create Ticket.
- Treat requests such as “EOD,” “end of day,” or “update status” as EOD Review.

## Daily Alignment

### Gather context

Inspect the sources available in the current environment, preferably in parallel:

- Project notes or planning documents named by the user or discovered in the workspace
- Open issues assigned to the current user
- Active tasks, workers, automations, or background jobs
- Recent outputs, pull requests, decisions, and blockers

If a source or integration is unavailable, note the gap once and continue with the remaining evidence.

### Report the current state

For each active project, include:

1. Current state and recent progress
2. Active tasks and owners
3. Running or stale background work
4. Decisions, blockers, and open questions

Present facts as facts and label inferences. Flag items with no recent activity and ask whether they remain active.

Use this compact structure:

```markdown
# Daily Alignment — [date]

## [Project]
**Where we are:** [current state]
**Recent progress:** [completed or changed items]
**Active work:** [tasks and owners]
**Stale or blocked:** [items needing attention]
**Open questions:** [decisions needed]
```

### Confirm direction and plan

Save corrections to the appropriate project notes only when the user has authorized those edits. Propose a short execution plan that says what will be done, how it will be handled, and which decisions would require the user.

After approval, create tasks or dispatch background work using the orchestration tools available in the environment. Do not claim work was created or started unless the tool call succeeded.

### Execute and surface blockers

Continue independently on technical implementation and ordinary tool recovery. Return to the user for stakeholder decisions, inaccessible systems, contradictions with the agreed plan, or review required before external sharing.

## Create Ticket

Extract:

- A concise summary
- Context, goal, and useful links
- Priority inferred from urgency
- Issue type such as task, bug, or story
- Appropriate project and owner, discovered from context

Confirm any required project key, parent issue, or assignee that cannot be safely inferred. Create the issue with the available tracker integration and return its link or identifier. If the issue is suitable for agent execution, offer to begin it.

## EOD Review

Review work completed or changed today across tasks, workers, code changes, notes, and issue trackers. Summarize:

```markdown
# EOD Summary — [date]

## Completed
## Still in progress
## Blockers for tomorrow
## Context captured today
## Suggested priorities for tomorrow
```

Ask for corrections only when needed, and save new context only to user-approved destinations.

## Rules

- Separate operational or support work from planned project work.
- Do not fabricate status, ownership, metrics, links, or tool results.
- Avoid repeatedly retrying an unavailable integration.
- Keep the alignment focused; ask only what the available evidence cannot answer.
- Preserve privacy when summarizing messages, tickets, and internal documents.

