# Engineering agents: roles and review workflow

Phase 4 (2026-12-26). Agents are independent checkers that work in their own context and report
back. They never edit files, deploy, enable the robot or touch hardware. **Mentors and students
make every engineering decision**; an agent verdict is advice, not approval.

## Who covers each role

| Role (master prompt) | Covered by | Type |
|---|---|---|
| Chief Robot Architect | frc-robot-architecture skill + **frc-integration-auditor** | skill + agent |
| Lead Mechanical Engineer | frc-mechanism-design, frc-cad skills + frc-design-reviewer | skills + agent |
| Lead Software Engineer | frc-java skill + frc-code-reviewer | skill + agent |
| Lead Electrical Engineer | frc-electrical skill + frc-design-reviewer | skill + agent |
| Controls and Autonomous Specialist | frc-java (control-tuning, pose-fusion, log-analysis refs) + frc-code-reviewer | skill + agent |
| Game Strategy Analyst | frc-game-strategy skill + frc-rules-checker | skill + agent |
| Robotics Simulation Engineer | frc-engineering-calcs skill + **frc-calc-verifier** | skill + agent |
| Manufacturing Engineer | frc-manufacturing skill + frc-design-reviewer (manufacturability) | skill + agent |
| Reliability and Safety Engineer | frc-test-and-reliability skill + **frc-readiness-auditor** | skill + agent |
| Competitive Performance Analyst | frc-scouting-analytics skill + **frc-performance-analyst** | skill + agent |
| Technical Documentation Specialist | frc-team-operations skill + **frc-docs-auditor** | skill + agent |
| Engineering Education Mentor | "Mentor mode" in the repo `CLAUDE.md` | instructions (an agent's work isn't shown to students) |

Skills carry the know-how and work in the main conversation, where students can follow and
steer. Agents exist only where an independent check adds something: a fresh reviewer that
didn't write the work.

## When each agent runs

| Gate | Agents (run in parallel) | Human sign-off |
|---|---|---|
| Concept / preliminary design review | frc-calc-verifier, frc-rules-checker | Mechanical lead + mentor |
| Critical design review (before cutting parts) | frc-design-reviewer, frc-calc-verifier, frc-rules-checker, frc-integration-auditor | Mechanical lead + mentor |
| Subsystem added or changed | frc-integration-auditor | Robot architect (student) + mentor |
| Robot code pull request | frc-code-reviewer | 1 approval + CI (branch protection) |
| Docs or skills pull request; weekly in build season | frc-docs-auditor | Docs owner |
| 2 weeks and 2 days before each event; after major repair | frc-readiness-auditor | Drive coach + safety mentor |
| After each event or scrimmage | frc-performance-analyst | Team leads choose priorities |
| After each Team Update | frc-rules-checker on affected docs, frc-docs-auditor | Strategy lead |

## How to use the results
1. Fix every **Blocker** before the gate passes, or record a decision by a mentor to accept it.
2. **Should fix** items get an owner and a date in the issue tracker.
3. When agents disagree, the humans at the gate decide, and the decision is written down.
4. Save the agent report with the review notes so the record shows what was checked.

## Where records live (default paths agents look for)
Templates exist (Phase 6); fill them during the season. Agents report an empty one instead of guessing:
`docs/engineering/records/fmea.md`, `test-log.md`, `battery-log.md`, `checklists.md`,
`defects.md`, `change-log.md`, `power-map.md`, and scouting exports in `docs/engineering/records/scouting/`.

## Limits
- The calc verifier, performance analyst and docs auditor can run Python. Claude Code can't
  restrict an agent to Python only, so their instructions forbid git, builds, deploys, network
  calls and file writes, and the app's permission prompts still apply.
- Until the 2027 game manual is in `docs/engineering/knowledge-base/game/`, every agent marks
  game-specific values UNVERIFIED.
- Agents are only as good as the files they're given. Name the documents and code to check.
