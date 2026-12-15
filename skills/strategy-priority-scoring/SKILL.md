---
name: strategy-priority-scoring
description: "Compare options against explicit criteria and weights, showing the reasoning and assumptions. Use when the user asks for priority scoring in the strategy department."
---

# Priority scoring

Read relevant context from `context/business.md`, `context/offer.md` and `context/voice.md` in the Claude OS project. Use supplied task files and the current request as the source of truth. Empty templates are missing information, not facts.

## Job

Compare options against explicit criteria and weights, showing the reasoning and assumptions.

## Method

Ask for or propose explicit criteria and weights. Score each option with evidence and assumptions visible. Show whether reasonable weight changes would alter the ranking.

## Working rules

- Ask only for information that blocks a useful result. Proceed with explicitly labelled assumptions when appropriate.
- Use available tools for research or calculations when needed. If a required source or tool is unavailable, state the specific gap and return the useful work you can support.
- Keep source facts, inferences and proposed actions distinguishable. Do not invent client names, testimonials, measurements, prices or completed actions.
- Deliver a reviewable draft. Sending messages, publishing, changing external records or spending money requires the user's instruction for that action.

## Deliverable

Return the requested priority scoring artifact, followed by unresolved questions and the next useful handoff. When the user requests a saved file, place it under `outputs/strategy/` in this project. Do not overwrite existing work without checking its purpose.
