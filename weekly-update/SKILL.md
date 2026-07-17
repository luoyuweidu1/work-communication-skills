---
name: weekly-update
description: Gather a user's recent work and draft a concise weekly update from documents, messages, issue trackers, local coding conversations, and meeting materials. Use when the user asks to write or draft a weekly update, team update, project update, huddle entry, or a summary of what they worked on this week.
---

# Weekly Update

Gather recent evidence of the user's work, identify the most important outcomes or learnings, and draft a polished update without exposing unrelated private information.

## Configure from context

Discover or confirm the following values rather than assuming a specific person or organization:

- Author name and team or section
- Reporting window and timezone
- Target document or destination
- Preferred entry labels and format
- Available document, messaging, issue-tracker, and meeting integrations
- Local conversation directory, if the user wants local work included

If the user's environment does not provide a value and it materially affects the result, ask for it.

## Gather source material

Search the authorized sources available in the environment, preferably in parallel:

1. Documents created, updated, or commented on by the current user during the reporting window
2. Messages or threads where the user shared findings, progress, or decisions
3. Recent local coding conversations, using `scripts/extract_conversations.py` when applicable
4. Issues assigned to or reported by the current user that changed during the reporting window
5. Recent team meeting notes or slides

Read promising sources in enough detail to verify the outcome. Inspect a recent update in the target destination to match its format. If an integration fails, record the gap and continue.

Example local extraction command:

```bash
python3 scripts/extract_conversations.py --days 7 --projects-dir /path/to/conversations
```

Treat extracted conversations as private source material. Summarize only information relevant to the requested update.

## Select what is worth sharing

Prioritize:

- New results or findings as `[Learning]`
- Shipped capabilities or completed deliverables as `[Milestone]`
- Major issues or investigations requiring broader awareness as `[Headsup]`

Drop routine activity, work with no meaningful change, and items already covered in a previous update. Rank entries by impact.

## Draft entries

Use the user's preferred labels. When none are specified, use:

```text
[Type] Headline — a direct sentence stating the finding or milestone. Context: what was done and why. Impact: quantified result and scope when available. Next step: what happens next. Learn more: [link]. [POC: author]
```

Keep each entry readable in about 30 seconds and usually no more than four lines. State why the work matters. Include concrete metrics, sample size, and uncertainty only when supported by a source. If a number is unavailable, say `impact TBD` and flag the gap rather than inventing it.

Avoid vague openers such as “work continued” or “analysis is ongoing.” Explain acronyms that the intended audience may not know.

## Deliver the update

Write the draft to the requested destination only when the user has authorized that write. Otherwise return a paste-ready draft in chat.

Use this structure for a standalone document:

```markdown
# [Team or section] — Week of [date]

[Entry 1]

[Entry 2, if warranted]

---
Sources reviewed:
- Documents: [titles or links]
- Messages: [threads or channels]
- Issues: [identifiers and titles]
- Local conversations: [projects or topics]
- Meeting materials: [date or title]
```

Share the resulting link when a document is created. Summarize what was drafted and identify missing evidence or inaccessible sources.

