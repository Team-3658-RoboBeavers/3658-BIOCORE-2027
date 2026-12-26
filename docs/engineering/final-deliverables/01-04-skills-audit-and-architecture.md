# Deliverables 1–4: skills audit, coverage matrix, missing skills, architecture (as built, 2026-12-26)

Baseline for comparison: [baseline-phase1-audit.md](baseline-phase1-audit.md) (before Phases 2–10).
Live, generated detail for every skill: [../MASTER-INDEX.md](../MASTER-INDEX.md).

## 1. Existing skills audit: before and after

| Asset | Phase 1 (start) | Now | Evidence |
|---|---|---|---|
| FRC skills | 1 (`frc-java`, ENHANCE) | 11 skills in `.claude/skills/` | MASTER-INDEX.md |
| frc-java | Strong guardrails, thin on tuning, odometry, pose fusion, logs | Enhanced: 7 references (Commands v3, control tuning, pose fusion, log analysis, verification, release, review checklist); Kraken/FOC/Pro policy | `.claude/skills/frc-java/references/` |
| Agents | 1 (`frc-code-reviewer`) | 8 read-only agents | `agent-workflow.md` |
| Tested scripts | 0 | 8 test suites (calcs 27 tests, Onshape client, citations, match model, workflow, scouting, index, sources) plus version check | CI job `engineering-checks` |
| Knowledge base | none | 44 registered sources, catalog, standards, team profile | `knowledge-base/` |
| CAD | untested | 3D Builds parts/assemblies/STEP/STL verified; Onshape read-only API verified | `frc-cad/references/cad-validation.md` |
| Validation | none | Trigger evals (62/66 should-load, 44/44 should-not, 16/18 held-out); 10/10 task evals | `validation/validation-report.md` |

## 2. Coverage matrix (categories A–H of the master prompt)

| Category | Phase 1 | Now | Skills covering it | Still limited by |
|---|---|---|---|---|
| A Mechanical (A01–A40) | none | Covered | frc-mechanism-design, frc-cad, frc-manufacturing, frc-robot-architecture, frc-test-and-reliability | Game-specific mechanisms wait for the manual |
| B Software (B01–B50) | partial (guardrails) | Covered for our stack | frc-java (+ frc-code-reviewer) | 4 safety gates need hardware commissioning |
| C Electrical (C01–C20) | none (CAN doc only) | Covered | frc-electrical, frc-engineering-calcs (voltage drop, sag) | Breaker/wire rules wait for the manual |
| D Physics/Math (D01–D20) | none | Covered, tested | frc-engineering-calcs | Efficiencies, friction are assumptions until measured |
| E Game strategy (E01–E25) | none | Method and tools ready; content gated | frc-game-strategy, frc-scouting-analytics | Manual released 2027-01-09 |
| F Design optimization (F01–F20) | minimal | Covered | frc-robot-architecture, frc-test-and-reliability | Needs test data from the robot |
| G Operations (G01–G20) | minimal | Covered | frc-team-operations, frc-manufacturing; teaching folded into every skill | Budget and roster details are team-owned |
| H Advanced (H01–H15) | none | Selected items only (H05–H07 in frc-java, H11 in calcs, H13 in scouting) | — | Deferred by design (see section 3) |

## 3. Missing skills report

Deliberately **not** built as skills (decided in Phase 1, still correct after validation):

- **Teaching (G18–G19):** folded into every skill as a "why, for students" section; a separate
  skill would duplicate content and compete for triggering.
- **Advanced research (H01–H04, H08–H10, H12, H14–H15):** deferred. Revisit only with a written
  competitive-benefit case.
- **Not our stack:** C++, Python/RobotPy, REV, Limelight, PathPlanner, AdvantageKit. Verify before adopting.
- **12 role-persona agents:** replaced by 8 read-only checkers; personas duplicate skills and start cold.

Real gaps found since Phase 1 (tracked in `../records/skill-issues.md`):

- Game content (rules, field, scoring) until Kickoff.
- Measured team data (efficiencies, friction, battery resistance, machine offsets): `measured-data.md`
  is created on first measurement.
- Some neighbouring-skill routing misses (see validation report).

## 4. Recommended (and implemented) skill architecture

- **11 consolidated skills, one per discipline,** each a short SKILL.md plus reference files loaded
  only when needed, plus scripts with tests where numbers matter. This keeps every description
  small enough to trigger reliably (measured in Phase 9).
- **Agents are independent, read-only second opinions** that report and never edit.
- **One source registry** (`sources.md`); skills cite S-IDs instead of carrying numbers.
- **Generated index** (`skills-index.json` → `MASTER-INDEX.md`, checked in CI).
- **Robot repo is the source of truth;** claude.ai copies are re-uploaded after merges.
- **CLAUDE.md "Skills first" rule** makes Claude load the matching skill before searching or answering.
