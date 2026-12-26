---
name: frc-team-operations
description: FRC team operations for Team 3658 - bill of materials and budget tracking, procurement and vendor ordering, lead times, build-season schedule and milestones from Kickoff to events, task assignment by subteam, pit setup and pit operations, spare parts (Kraken X60/X44 spares and licenses), event packing lists, travel-day checklists, and emergency repair planning. Use for BOM, budget, ordering, schedule, pit, spares, packing or event-logistics questions.
---

# FRC team operations (Team 3658)

## Facts gate: check first
`docs/engineering/knowledge-base/team-profile.md`: robot budget **under $5,000**, **under 15
students**, events registered but names and dates not yet recorded. Don't invent dates, exact
dollar amounts or event names. With a small team and tight budget, keep parallel workstreams
few, reuse last season's parts where legal, and spend on the drivetrain, spares and batteries
first. Build templates with placeholders and ask for the real values. Kickoff is 2027-01-09
(FIRST, in docs/Software-Compatibility.md). Event dates come from the team's registrations.

Cost-accounting and purchasing **rules** (cost limits, what counts toward them) come from the
manual. Mark them "per manual, TBD" until it's added (rules gate in frc-game-strategy).

## Rules
1. **Prices and lead times come from the vendor page on the day you check**, with the date
   recorded. Never quote a price from memory.
2. **Spreadsheets for living data** (BOM, budget, orders, part log). Use the xlsx skill to make
   them, or the team's shared spreadsheet if it has one.
3. **Mentors approve spending.** This skill drafts orders and budgets. It never places an order or
   enters payment details.
4. **Standard hardware first:** the motor policy (Kraken X60/X44 only) and the standard fasteners
   (frc-manufacturing) keep the spares list short.

## References
| Topic | File |
|---|---|
| BOM structure, budget, ordering, vendors | references/bom-budget.md |
| Build schedule and milestones | references/schedule.md |
| Pit setup, pit operations, emergency repair | references/pit-and-events.md |
| Spares and packing lists | references/spares-packing.md |

## Knowledge base upkeep
The team's sources live in `docs/engineering/knowledge-base/` (catalog.md, sources.md,
engineering-standards.md). When a source is added or reviewed, update its row and run
`python -I .claude/skills/frc-team-operations/scripts/check_sources.py` (add `--online` at Kickoff,
after Team Updates and before events). Record decided standards only; leave OPEN items to the team.
The master skills index is generated: edit `docs/engineering/skills-index.json`, then run
`python -I .claude/skills/frc-team-operations/scripts/build_index.py` (CI runs it with `--check`).

## Related
frc-cad (BOM from CAD) · frc-manufacturing (part log) · frc-test-and-reliability (readiness) ·
frc-robot-architecture (design-freeze gates) · xlsx skill (spreadsheets)
