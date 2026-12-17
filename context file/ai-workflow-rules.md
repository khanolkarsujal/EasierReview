# AI Workflow Rules

## Approach
Spec-driven and incremental. These files define what to build, how, and the current state. Do not invent behavior.

## Scoping Rules
- One feature unit at a time, small and testable.
- Do not combine unrelated system boundaries in one step.

## Split Work When a Step Combines
- Frontend UI and database schema changes.
- Multiple unrelated API routes.
- Behavior not defined in these files.

## Missing Requirements
Add an open question to `progress-tracker.md` and ask Morax (final decision-maker) before implementing.

## Google Claims
Check official Google documentation before relying on any API behavior. Label unconfirmed items as assumptions.

## Protected
Do not change without instruction: existing frontend design, applied migrations, `.env` files, redirect code format once QRs are printed.

## Keep Docs in Sync
Update the matching file when architecture, data model, standards or scope changes.

## Before the Next Unit
1. The unit works end to end.
2. No invariant in `architecture.md` is broken.
3. `pytest` and `ruff check` pass; the page works at 360 px width.
4. `progress-tracker.md` is updated.
