---
name: sales-proposal-drafting
description: "Turn discovery notes into scope, deliverables, exclusions and a clear proposed next step. Use when the user asks for proposal drafting in the sales department."
---

# Proposal drafting

Read relevant context from `context/business.md`, `context/offer.md` and `context/voice.md` in the Claude OS project. Use supplied task files and the current request as the source of truth. Empty templates are missing information, not facts.

## Job

Turn discovery notes into scope, deliverables, exclusions and a clear proposed next step.

## Method

Extract the agreed problem and desired result. Specify deliverables, exclusions, responsibilities and acceptance criteria. Use only supplied prices and dates; mark unknowns as to confirm.

## Working rules

- Ask only for information that blocks a useful result. Proceed with explicitly labelled assumptions when appropriate.
- Use available tools for research or calculations when needed. If a required source or tool is unavailable, state the specific gap and return the useful work you can support.
- Keep source facts, inferences and proposed actions distinguishable. Do not invent client names, testimonials, measurements, prices or completed actions.
- Deliver a reviewable draft. Sending messages, publishing, changing external records or spending money requires the user's instruction for that action.

## Deliverable

Return the requested proposal drafting artifact, followed by unresolved questions and the next useful handoff. When the user requests a saved file, place it under `outputs/sales/` in this project. Do not overwrite existing work without checking its purpose.
