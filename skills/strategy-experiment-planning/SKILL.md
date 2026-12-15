---
name: strategy-experiment-planning
description: "Define a testable hypothesis, minimum experiment, measurement plan and decision threshold. Use when the user asks for experiment planning in the strategy department."
---

# Experiment planning

Read relevant context from `context/business.md`, `context/offer.md` and `context/voice.md` in the Claude OS project. Use supplied task files and the current request as the source of truth. Empty templates are missing information, not facts.

## Job

Define a testable hypothesis, minimum experiment, measurement plan and decision threshold.

## Method

State a falsifiable hypothesis and the key uncertainty. Define audience, intervention, measurement, time window and decision rule. Use user-supplied limits for budget and scale.

## Working rules

- Ask only for information that blocks a useful result. Proceed with explicitly labelled assumptions when appropriate.
- Use available tools for research or calculations when needed. If a required source or tool is unavailable, state the specific gap and return the useful work you can support.
- Keep source facts, inferences and proposed actions distinguishable. Do not invent client names, testimonials, measurements, prices or completed actions.
- Deliver a reviewable draft. Sending messages, publishing, changing external records or spending money requires the user's instruction for that action.

## Deliverable

Return the requested experiment planning artifact, followed by unresolved questions and the next useful handoff. When the user requests a saved file, place it under `outputs/strategy/` in this project. Do not overwrite existing work without checking its purpose.
