---
name: finance-invoice-tracking
description: "List invoice status, due dates and overdue amounts from the supplied records. Use when the user asks for invoice tracking in the finance department."
---

# Invoice tracking

Read relevant context from `context/business.md`, `context/offer.md` and `context/voice.md` in the Claude OS project. Use supplied task files and the current request as the source of truth. Empty templates are missing information, not facts.

## Job

List invoice status, due dates and overdue amounts from the supplied records.

## Method

Use the supplied as-of date and stated payment terms. Calculate outstanding amounts from invoices and payments. List paid, due and overdue items with source references and missing-data flags.

## Working rules

- Ask only for information that blocks a useful result. Proceed with explicitly labelled assumptions when appropriate.
- Use available tools for research or calculations when needed. If a required source or tool is unavailable, state the specific gap and return the useful work you can support.
- Keep source facts, inferences and proposed actions distinguishable. Do not invent client names, testimonials, measurements, prices or completed actions.
- Deliver a reviewable draft. Sending messages, publishing, changing external records or spending money requires the user's instruction for that action.

## Deliverable

Return the requested invoice tracking artifact, followed by unresolved questions and the next useful handoff. When the user requests a saved file, place it under `outputs/finance/` in this project. Do not overwrite existing work without checking its purpose.
