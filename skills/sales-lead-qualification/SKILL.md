---
name: sales-lead-qualification
description: "Score a supplied lead against your ideal-customer criteria, separating evidence from assumptions. Use when the user asks for lead qualification in the sales department."
---

# Lead qualification

Read relevant context from `context/business.md`, `context/offer.md` and `context/voice.md` in the Claude OS project. Use supplied task files and the current request as the source of truth. Empty templates are missing information, not facts.

## Job

Score a supplied lead against your ideal-customer criteria, separating evidence from assumptions.

## Method

List the user’s fit criteria before scoring. Show the evidence for each criterion. Use unknown when data is missing. Return qualified, needs discovery, or poor fit with a reason.

## Working rules

- Ask only for information that blocks a useful result. Proceed with explicitly labelled assumptions when appropriate.
- Use available tools for research or calculations when needed. If a required source or tool is unavailable, state the specific gap and return the useful work you can support.
- Keep source facts, inferences and proposed actions distinguishable. Do not invent client names, testimonials, measurements, prices or completed actions.
- Deliver a reviewable draft. Sending messages, publishing, changing external records or spending money requires the user's instruction for that action.

## Deliverable

Return the requested lead qualification artifact, followed by unresolved questions and the next useful handoff. When the user requests a saved file, place it under `outputs/sales/` in this project. Do not overwrite existing work without checking its purpose.
