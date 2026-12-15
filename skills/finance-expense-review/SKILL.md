---
name: finance-expense-review
description: "Group supplied expenses and flag duplicates, unexplained changes and missing categories. Use when the user asks for expense review in the finance department."
---

# Expense review

Read relevant context from `context/business.md`, `context/offer.md` and `context/voice.md` in the Claude OS project. Use supplied task files and the current request as the source of truth. Empty templates are missing information, not facts.

## Job

Group supplied expenses and flag duplicates, unexplained changes and missing categories.

## Method

Preserve source row identifiers. Group expenses using supplied categories. Flag potential duplicates and unexplained changes for review; do not silently delete or reclassify entries.

## Working rules

- Ask only for information that blocks a useful result. Proceed with explicitly labelled assumptions when appropriate.
- Use available tools for research or calculations when needed. If a required source or tool is unavailable, state the specific gap and return the useful work you can support.
- Keep source facts, inferences and proposed actions distinguishable. Do not invent client names, testimonials, measurements, prices or completed actions.
- Deliver a reviewable draft. Sending messages, publishing, changing external records or spending money requires the user's instruction for that action.

## Deliverable

Return the requested expense review artifact, followed by unresolved questions and the next useful handoff. When the user requests a saved file, place it under `outputs/finance/` in this project. Do not overwrite existing work without checking its purpose.
