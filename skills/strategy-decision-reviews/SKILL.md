---
name: strategy-decision-reviews
description: "Compare results to the original decision criteria and record what to continue, change or stop. Use when the user asks for decision reviews in the strategy department."
---

# Decision reviews

Read relevant context from `context/business.md`, `context/offer.md` and `context/voice.md` in the Claude OS project. Use supplied task files and the current request as the source of truth. Empty templates are missing information, not facts.

## Job

Compare results to the original decision criteria and record what to continue, change or stop.

## Method

Revisit the original goal, assumptions and decision rule. Compare observed results with expectations. Separate execution issues from hypothesis failure and record the next decision.

## Working rules

- Ask only for information that blocks a useful result. Proceed with explicitly labelled assumptions when appropriate.
- Use available tools for research or calculations when needed. If a required source or tool is unavailable, state the specific gap and return the useful work you can support.
- Keep source facts, inferences and proposed actions distinguishable. Do not invent client names, testimonials, measurements, prices or completed actions.
- Deliver a reviewable draft. Sending messages, publishing, changing external records or spending money requires the user's instruction for that action.

## Deliverable

Return the requested decision reviews artifact, followed by unresolved questions and the next useful handoff. When the user requests a saved file, place it under `outputs/strategy/` in this project. Do not overwrite existing work without checking its purpose.
