# Continuous improvement: keeping the engineering system current (Phase 10)

This is how Team 3658 keeps the skills, agents, knowledge base and robot software current during the
2027 season. Claude can **find and recommend** changes; people decide. Nothing here changes robot
code, approved designs or device configuration on its own.

## Rules for every change

1. **Branch, PR, review.** Every change to skills, docs or code goes through a branch and a pull
   request into `main` (1 approval plus CI). No direct commits to `main`.
2. **Never silently change validated robot code or approved designs.** A change to a design packet
   marked approved, or to code covered by a passed commissioning step, needs a change-log entry
   (`records/change-log.md`) that names who approved it and what must be re-tested.
3. **Safety gates stay false** until commissioning evidence exists (`docs/Robot-Commissioning.md`).
   A version upgrade never flips a gate and may require re-commissioning.
4. **Sources first.** New facts go into `knowledge-base/sources.md` with a status before any skill
   uses them. Run `check_sources.py` after.
5. **Upgrades are decisions, not chores.** A newer WPILib or vendor version is reported, then
   evaluated against `docs/Software-Compatibility.md`; the lead programmer approves the PR.
6. **Re-validate after skill edits.** After changing a skill description, rerun its trigger evals
   (`docs/engineering/validation/run_trigger_evals.py --skills <name> --turns 4`) and update its
   verification line in `skills-index.json`, then `build_index.py`.

## What to watch

| # | Watch | Where to check | How often | Affects | Approver |
|---|---|---|---|---|---|
| 1 | FIRST Team Updates | FRC Game & Season page; game manual change log | Every Team Update day (usually Tue/Fri in build season); daily at events | `knowledge-base/game/`, frc-game-strategy, frc-rules-checker results, requirements | Strategy lead + mentor |
| 2 | Game rule changes and Q&A answers | Official Q&A, Team Updates | Weekly; before each event | Rule citations in design packets; inspection checklist | Strategy lead + mentor |
| 3 | WPILib changes | `check_versions.py --online`; WPILib release notes on GitHub | Weekly in build season | frc-java, `Software-Compatibility.md`, `build.gradle` | Lead programmer |
| 4 | Systemcore updates | SystemcoreTesting repo; WPILib release notes (image requirement) | Weekly; before each event | Imaging steps, Driver Station version, frc-electrical | Lead programmer + mentor |
| 5 | Vendor libraries (Phoenix 6, ChoreoLib, PhotonLib) | `check_versions.py --online`; vendor change logs | Weekly; freeze 1 week before each event | vendordeps, frc-java API notes (re-run javap API check) | Lead programmer |
| 6 | New hardware documentation | Vendor product pages listed in `sources.md` | When buying or changing hardware | `sources.md`, motor data in `frc_calcs.py`, frc-electrical | Mentor |
| 7 | New engineering techniques | Team discussion, open alliance posts, vendor guides | As found | Relevant skill reference file; label community sources as such | Mentor |
| 8 | Skill deficiencies | `records/skill-issues.md` (any team member adds a row) | Review weekly | The skill named in the row | Whoever owns that skill area |
| 9 | Lessons from robot testing | `records/test-log.md`, `records/defects.md`, `records/fmea.md` | After each test session | Design packets, FMEA, frc-test-and-reliability | Subsystem lead |
| 10 | Competition performance | `season/match-log.md`, scouting data, `season/optimization-log.md` | After each event (and between matches for urgent items) | Strategy, design priorities, skill gaps | Drive coach + mentor |

## Weekly maintenance session (about 30 minutes)

1. Run `python -I .claude/skills/frc-team-operations/scripts/check_versions.py --online` and
   `check_sources.py --online`. Record anything new as a row in `records/skill-issues.md` or open an issue.
2. Read new Team Updates; log each in `knowledge-base/game/` and run the frc-rules-checker agent on
   affected docs.
3. Review new rows in `records/skill-issues.md`; pick fixes for this week.
4. For each fix: branch, edit, run the skill tests and `build_index.py --check`, rerun trigger evals
   if a description changed, open a PR.
5. Run `frc-docs-auditor` monthly for stale or contradictory docs.

Claude can do steps 1–4 when asked ("run the weekly maintenance check"). It recommends; it does not
merge, upgrade vendordeps, or change device settings.

## Event freeze

From 7 days before each event (Chelsea 2027-03-12, Lakeview 2027-04-01) no library upgrades and no
skill changes that alter robot-code advice, unless a mentor approves a specific fix. At-event code
changes follow Stage 13 of `robot-workflow.md` once the team adopts it.

## Known items at the start of this process (2026-12-26)

- WPILib **2027.1-1.0-beta** was published 2026-12-19; the repo pins 2027.0.0-alpha-8. Evaluate
  before Kickoff: it pairs with the Phoenix 6 2027 release (CANBus objects required, `set()` renamed
  to `setThrottle()`, field-centre origin). Upgrade only through a reviewed PR with a full build and test.
- The Phoenix 6 vendordep's `jsonUrl` (`Phoenix6-frc2027-latest.json`) returns HTTP 404, so
  vendordep update checks cannot see new Phoenix versions. TODO: VERIFY the current 2027 manifest URL
  from CTRE's installation docs; do not guess it.
- PhotonLib's published manifest reports `v2027.0.0-alpha-2`; the repo pins a newer dev build
  (`dev-v2027.0.0-alpha-2-89-…`) on purpose (see `Software-Compatibility.md`).
