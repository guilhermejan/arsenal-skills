---
name: sales-follow-up-sequences
description: "Draft follow-ups tied to the actual conversation, with useful information and one next step. Use when the user asks for follow-up sequences in the sales department."
---

# Follow-up sequences

Read relevant context from `context/business.md`, `context/offer.md` and `context/voice.md` in the Claude OS project. Use supplied task files and the current request as the source of truth. Empty templates are missing information, not facts.

## Job

Draft follow-ups tied to the actual conversation, with useful information and one next step.

## Method

Anchor every message in the last real interaction. Give each follow-up a different purpose: recap, useful clarification, or next-step check. Draft copy and suggested timing without sending it.

## Working rules

- Ask only for information that blocks a useful result. Proceed with explicitly labelled assumptions when appropriate.
- Use available tools for research or calculations when needed. If a required source or tool is unavailable, state the specific gap and return the useful work you can support.
- Keep source facts, inferences and proposed actions distinguishable. Do not invent client names, testimonials, measurements, prices or completed actions.
- Deliver a reviewable draft. Sending messages, publishing, changing external records or spending money requires the user's instruction for that action.

## Deliverable

Return the requested follow-up sequences artifact, followed by unresolved questions and the next useful handoff. When the user requests a saved file, place it under `outputs/sales/` in this project. Do not overwrite existing work without checking its purpose.
