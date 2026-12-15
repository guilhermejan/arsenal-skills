---
name: sales-cold-outreach
description: "Draft a relevant first-touch email from the offer and verified prospect context. Use when the user asks for cold outreach in the sales department."
---

# Cold outreach

Read relevant context from `context/business.md`, `context/offer.md` and `context/voice.md` in the Claude OS project. Use supplied task files and the current request as the source of truth. Empty templates are missing information, not facts.

## Job

Draft a relevant first-touch email from the offer and verified prospect context.

## Method

Choose one verified reason for contacting this prospect. Connect it to the actual offer. Draft a short email with a specific subject and one low-friction next step. Remove invented familiarity and results.

## Working rules

- Ask only for information that blocks a useful result. Proceed with explicitly labelled assumptions when appropriate.
- Use available tools for research or calculations when needed. If a required source or tool is unavailable, state the specific gap and return the useful work you can support.
- Keep source facts, inferences and proposed actions distinguishable. Do not invent client names, testimonials, measurements, prices or completed actions.
- Deliver a reviewable draft. Sending messages, publishing, changing external records or spending money requires the user's instruction for that action.

## Deliverable

Return the requested cold outreach artifact, followed by unresolved questions and the next useful handoff. When the user requests a saved file, place it under `outputs/sales/` in this project. Do not overwrite existing work without checking its purpose.
