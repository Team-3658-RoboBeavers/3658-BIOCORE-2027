# ARCHIVED BASELINE: Phase 1 skills audit (December 2026)

> Historical record, copied unchanged from the Phase 1 working folder. It describes the system
> **before** Phases 2–10. Paths such as `frc-2027-engineering-system/` refer to that working folder.
> The current state is in `01-04-skills-audit-and-architecture.md`.


Audit date: 2026-12-26 (14 days before Kickoff on 2027-01-09, per the Dec 2 compatibility review).
Scope: everything Claude Code can see on this laptop plus the claude.ai account. **Nothing was
changed.** Every proposal below is waiting for your approval.

---

## 1. What exists today (inventory)

### 1.1 Skills

| Skill | Where it lives | Loaded in this session? | Notes |
|---|---|---|---|
| **frc-java** | claude.ai upload (`skill_01AsDSE53kUBoCQcu3NgKL1C`); repo `3658-BIOCORE-2027/.claude/skills/frc-java/` (source of truth per repo CLAUDE.md, PR #8); backup at `~/.claude/skills-removed/frc-java/` (does not load); zip at `C:\claude\frc-java-skill.zip` | Yes, as `frc-java:frc-java` (from the claude.ai upload) | All four copies are **byte-identical** apart from line endings (checked file by file). SKILL.md is 110 lines, plus 3 reference files (Commands v3 patterns, review checklist, verification). |
| Anthropic built-ins: docx, pdf, pptx, xlsx, skill-creator, deep-research, docs, google-workspace, browser/computer-use, morning, import-memory, widget builders | claude.ai, synced to `~/.claude/skills/synced/` | Yes | Not FRC-specific. Useful ones: **skill-creator** (builds and evaluates the new skills), **xlsx** (BOM, budget, scouting sheets), **deep-research** (vendor and component research), **pdf** (reading the game manual). |

No other personal or project skills exist. `~/.claude/skills/` holds only the synced folder.

### 1.2 Agents

| Agent | Where it lives | Tools | Status |
|---|---|---|---|
| **frc-code-reviewer** | `~/.claude/agents/` and repo `.claude/agents/` (identical) | Read, Grep, Glob (read-only on purpose) | Working. First run 2026-12-03 found 4 real issues, all fixed in PR #7. Covers **Java robot code only.** |

### 1.3 Instructions (CLAUDE.md and memory)

| File | Status |
|---|---|
| `~/.claude/CLAUDE.md` (global) | Good. Scope control, no invented APIs, `// TODO: VERIFY`, plan before complex changes. No conflicts with FRC work. |
| `3658-BIOCORE-2027/CLAUDE.md` | Good and current on `origin/main` (stack, safety gates, conventions, hardware-action rule). Software-only. |
| `C:\Code\CLAUDE.md` | **No longer stale.** It now points to the 2027 repo as the source of truth. |
| Memory (4 files) | Current except the tooling notes (updated in this audit). |

### 1.4 Plugins, MCP servers, tools

| Item | State | Relevance |
|---|---|---|
| claude.ai plugins | None enabled | — |
| claude-artifacts MCP | Connected | Publishes pages, plus the **3D Builds** artifact type (STEP/STL/3MF/DXF, build steps, cut lists, simulation and stress checks, as the server describes it). This is the only real CAD-generation path available today. |
| Claude Docs MCP | Connected | Shareable documents for students and mentors (design reviews, requirements). |
| scheduled-tasks MCP | Connected | Could run a weekly "check Team Updates and vendor releases" task. |
| base44 MCP | Needs sign-in (`/mcp`) | Not relevant to FRC. |
| Built-in browser, Claude in Chrome, computer use | Available | Onshape is browser-based, so it can be driven through the browser with your sign-in. Vendor sites and docs too. |
| gh CLI | Installed, account `github3658` | PR workflow for the repo. |
| Python 3.14 | Installed (no CadQuery) | Engineering calculation scripts. |
| WPILib | `2027_alpha7` installed; project pins **alpha-8** | Known mismatch. The build works with the alpha7 JDK. |
| Bambu Studio, Creality slicers | Installed | 3D printing workflow (A31). |
| SolidWorks, Autodesk Fusion, FreeCAD | **Not installed** | Only specifications and scripts are possible for these, not live models. |

### 1.5 Repo housekeeping found during the audit (not changed)

1. The local checkout is on the **merged branch `vision/keep-drained-results`, 5 commits behind
   `origin/main`** (PRs #7–#9). The working tree is clean, so `git switch main; git pull` is safe.
   Your call.
2. Versions were last verified on **Dec 2**. Alpha releases move fast, so re-check WPILib,
   Phoenix 6, ChoreoLib, PhotonVision and the Systemcore image before Kickoff.

---

## 2. Audit of each existing FRC asset

### frc-java — **ENHANCE** (priority: HIGH)
- **Purpose:** FRC Java robot-code partner. It enforces safety rules, version-verified APIs and
  evidence-based verification.
- **When it activates:** any FRC/WPILib Java work (the description is broad and triggers well).
- **Discipline:** software (Category B).
- **What it does well:** orients from the repo before changing anything; separates Commands v2
  from v3; covers safety gates, units and frames, fail-stopped autonomous, debugging at events,
  and teaching. It reads season facts from the repo instead of hard-coding them, which is the
  right design.
- **What it lacks:** deep reference material on swerve kinematics and odometry; PID, feedforward
  and motion-profile tuning procedures; SysId; pose-estimator fusion (the next big software task,
  gated on `POSE_FUSION_VERIFIED`); Choreo follower tuning; telemetry and log analysis; simulation
  patterns for mechanisms; a release and competition-branch checklist; CAN device commissioning.
- **Dependencies:** repo CLAUDE.md and docs/, the pinned vendordeps.
- **Compatibility concerns:** two loaded copies (claude.ai upload and repo) can drift, and
  sessions opened in the repo may load both. The content is identical today.
- **Recommendation:** keep it as the software hub. Add about 7 reference files (progressive
  disclosure, so they load only when needed). Keep it Java-only, because the team does not use
  C++, Python, REV or Limelight (B03, B04, B22, B40 are **not needed**, so they get only a pointer).

### frc-code-reviewer agent — **KEEP** (small ENHANCE later)
- Read-only, robot-safety-first, proven on a real PR. Possible additions: check vision timestamp
  conversion and the gate test as named items. Low priority.

### Anthropic built-in skills — **KEEP** (used as dependencies, not modified)

---

## 3. Coverage matrix (Categories A–H against today's assets)

Legend: ✅ covered · 🟡 partial · ❌ none · ⛔ not applicable to 3658's stack · ⏸ blocked until
Kickoff (game-specific)

| Category | Items | Today | Notes |
|---|---|---|---|
| **A** Mechanical (A01–A40) | 40 | ❌ all | No mechanical, CAD, manufacturing or design-review skill exists. |
| **B** Software (B01–B50) | 50 | 🟡 B01–B02, B05–B08, B09–B10 (guardrails only), B11/B13 (Choreo, not PathPlanner), B21, B34–B38, B39, B41, B43, B45–B48 · ❌ B14–B17, B18–B20 deep, B23–B28, B29–B30, B31–B33 deep, B44, B49–B50 · ⛔ B03, B04, B22, B32 (AdvantageKit is not used; the team uses WPILib Telemetry), B40 | Strong on safety process, thin on control and estimation depth. |
| **C** Electrical (C01–C20) | 20 | ❌ (C05 CAN is partly covered by repo docs/CAN-Networks.md) | Needs current FRC electrical rules, which are released at Kickoff. |
| **D** Physics/Math (D01–D20) | 20 | ❌ | No verified calculation tooling. |
| **E** Game strategy (E01–E25) | 25 | ❌ · ⏸ E01–E12, E15–E25 | The pre-Kickoff part (method, templates, scouting app design) can be built now. |
| **F** Design optimization (F01–F20) | 20 | ❌ (F12 change management is partly covered by the PR process) | |
| **G** Operations (G01–G20) | 20 | ❌ (G18 teaching is partly in frc-java) | |
| **H** Advanced (H01–H15) | 15 | ❌ | Optional by your own brief. Defer most. |

**Bottom line:** about 25 of the 210 listed capabilities have any coverage, and all of them are in
software.

---

## 4. Missing-skills report and recommended architecture

### 4.1 Why not 210 skills

Every skill's description is loaded into context in every session so Claude can decide what to
trigger. With 210 narrow, overlapping skills (for example "Belt and Pulley Systems" and "Chain and
Sprocket Systems" and "Gearbox Design"), triggering becomes unreliable, context is wasted, and 210
files must be kept current all season. The brief itself asks for modular skills, progressive
disclosure and no duplication.

**Recommendation:** about **10 discipline skills**. Each has a short SKILL.md (workflow, rules,
when to load what) and a `references/` folder that holds the 210 topics as on-demand files. Every
item A01–H15 still gets a home, mapped in the master index (Phase 8).

### 4.2 Proposed skill set

| # | Skill | Status | Covers | Main references (loaded on demand) | Can build before Kickoff? |
|---|---|---|---|---|---|
| 1 | **frc-java** | ENHANCE | B (all applicable), H05–H07 | swerve-odometry, control-tuning (PID/FF/profiles/SysId), pose-estimation-vision, choreo-autonomous, telemetry-log-analysis, simulation-testing, can-commissioning, release-checklist | Yes |
| 2 | **frc-robot-architecture** | NEW | A01, A26–A27, E25, F01–F07, F11–F12, F17–F18 | requirements template, concept generation, weighted decision matrix, trade-study template, weight/CG budget, design-freeze gates | Yes (generic method; game inputs filled after Kickoff) |
| 3 | **frc-mechanism-design** | NEW | A08–A23, A35 | drivetrain (MK5i), power-transmission (gears/belts/chain/bearings/shafts), intake-indexer, shooter, elevator, arm-linkage, climber, pneumatics, springs-counterbalance | Yes |
| 4 | **frc-engineering-calcs** | NEW | D01–D20, A24–A25, H11 | Python scripts with **test cases**: DC motor model, gear-ratio optimizer, linear and rotary mechanism timing, projectile, tipping/CG, beam deflection, battery voltage sag; motor-spec table with a source and date for each value | Yes |
| 5 | **frc-cad** | NEW | A02–A07, A33, A37–A38, Phase 3 | Onshape workflow (browser now; REST API if you create keys), 3D Builds artifact workflow (STEP/STL/DXF), vendor-CAD import, parameter-table format, drawing and BOM conventions, SolidWorks/Fusion as spec-only | Yes |
| 6 | **frc-manufacturing** | NEW | A28–A32, A34, G01–G02, G10–G11 | DFM rules, shop equipment profile (**needs your list**), 3D printing (Bambu/Creality), sheet and router, lathe, fasteners and joints, QC checklists | Partly (needs the shop inventory) |
| 7 | **frc-electrical** | NEW | C01–C20, B38 | Systemcore integration, CAN topology (from repo docs), power distribution and breakers, wiring standards, voltage drop, troubleshooting tree, inspection checklist | Skeleton now; rules-dependent values ⏸ until the manual |
| 8 | **frc-game-strategy** | NEW (gated) | E01–E12, E18–E24 | manual-analysis workflow, rule-citation format, scoring and cycle-time model, Team Update tracker, match simulation | Workflow and templates now; content ⏸ |
| 9 | **frc-scouting-analytics** | NEW | E13–E17, F20, H13, B50 | scouting form design, data model, contribution estimation (OPR-style), pick-list method, log analysis | Data model now; fields ⏸ |
| 10 | **frc-test-and-reliability** | NEW | A36, A39–A40, F08–F10, F13–F16, F19, D18–D19 | test-plan template, FMEA worksheet, prototype experiment design, design-review checklist, competition readiness checklist | Yes |
| 11 | **frc-team-operations** | NEW | G03–G09, G12–G17, G20 | procurement and vendor list, BOM and budget (xlsx), build schedule, pit operations, spares, packing list, emergency repair | Yes |
| — | Teaching (G18–G19, "student-friendly explanations") | FOLD IN | All | One shared "explain it to students" section in every skill. It does not need a skill of its own. | — |
| — | Advanced research (H01–H04, H08–H10, H12, H14–H15) | DEFER | — | Kept as an index entry with a "justify the competitive benefit first" gate, as your brief asks | — |

### 4.3 Knowledge base (Phase 5): a folder, not a skill

`knowledge-base/sources.md` is a registry with source, URL, publication date, season, hardware or
software version, verification status and last review date. It holds only official FIRST, WPILib,
CTRE, PhotonVision, Choreo, SDS and vendor documents, and **no specifications I have not read from
a source**. The skills cite it instead of carrying numbers inside SKILL.md.

### 4.4 Agents (Phase 4): 3 agents instead of 12

Subagents start cold with no context and cost tokens on every call. Twelve role personas (Chief
Architect, Lead Mechanical, and so on) would duplicate the skills above. Agents earn their place
where an **independent, read-only second opinion** catches mistakes:

| Agent | Status | Job |
|---|---|---|
| frc-code-reviewer | KEEP | Robot-code safety and correctness review before every PR |
| **frc-design-reviewer** | NEW | Read-only review of a mechanism, electrical or CAD proposal against requirements, calculations, rules, manufacturability and serviceability |
| **frc-rules-checker** | NEW (after Kickoff) | Checks any design or strategy claim against the official manual and Team Updates, cites rule numbers, flags anything uncited |
| (optional) frc-calc-checker | MAYBE | Recomputes an important calculation independently. It could instead be one step in the design reviewer. |

Human mentors and students keep final authority. Agents report and never edit.

---

## 5. CAD integration assessment (Phase 3)

| Platform | Live model creation | How | What needs a human |
|---|---|---|---|
| **3D Builds artifact** (claude-artifacts) | **Yes** (per the server's description) | Parametric parts and assemblies → STEP/STL/3MF/DXF, cut lists | Final review; import into Onshape. Accuracy must be checked on each export (it has not been tested here yet: Phase 9). |
| **Onshape** | Possible | (a) Drive the browser with your Onshape sign-in, or (b) the Onshape REST API with **API keys you create**. That second option is not set up, and I won't invent endpoint details: they get verified against Onshape's docs when built. | Sign-in or API keys; design approval |
| SolidWorks | **No** (not installed) | Parameter tables, modeling steps, and macros only if you install it and we verify the API | Everything inside SolidWorks |
| Autodesk Fusion | **No** (not installed) | Same as SolidWorks; Fusion's Python API is possible if installed | Same |
| STEP / STL / DXF | Yes | 3D Builds; Python (CadQuery could be installed with your OK) | — |
| Drawings, BOM | Partly | BOM via xlsx; drawings via Onshape (human) or DXF | Dimensioned drawings in Onshape |

Rule carried into the CAD skill: **never say a model exists unless a file or link exists.**

## 6. Robot programming integration assessment

- Stack confirmed from the repo: Java 25, GradleRIO 2027.0.0-alpha-8, Commands v3, Systemcore,
  Phoenix 6 26.70.0-alpha-2, ChoreoLib 2027.0.0-alpha-3, PhotonLib dev-v2027.0.0-alpha-2-89,
  CameraServer.
- The build command and CI are known and working. The safety-gate test protects 4 gates.
- Gaps are depth, not guardrails (see §2). The next software milestones (pose fusion, Choreo
  follower tuning, commissioning) map directly onto the proposed frc-java references.
- Not needed: C++, Python/RobotPy, REV, Limelight, PathPlanner, AdvantageKit. The index gets a
  pointer saying "not our stack; verify before adopting."

---

## 7. Prioritized implementation roadmap

| Phase | When | Work | Why first |
|---|---|---|---|
| **2a** | Now → Jan 2 | Knowledge-base skeleton and sources registry; **frc-engineering-calcs** (scripts and tests); **frc-robot-architecture**; **frc-test-and-reliability**; master index v1 | Needed in the first 48 hours after Kickoff for concept and trade studies; none of it depends on the game |
| **2b** | Jan 2 → Jan 8 | **frc-mechanism-design**, **frc-cad** (with a 3D Builds test part and export check), **frc-game-strategy** workflow shell, frc-design-reviewer agent; re-verify software versions | Ready before Kickoff |
| **2c** | Kickoff week | Load the official manual into the knowledge base; fill strategy, electrical-rules and scouting content; frc-rules-checker agent | Depends on official documents |
| **2d** | Weeks 2–4 | **frc-java** reference expansion (control, pose fusion, Choreo), **frc-electrical**, **frc-manufacturing** (after the shop inventory), **frc-team-operations** | Matches build-season order |
| **2e** | Pre-event | **frc-scouting-analytics**, competition readiness, release checklist | Needed by Week 1 events |
| **9** | After each phase | Validation with skill-creator evals: triggering tests, calculation checks against hand calculations, generated-file validity. Anything needing hardware or missing tools is marked **NOT TESTED**. | |
| **10** | Weekly | Scheduled check of Team Updates and vendor releases → proposed changes only, through PRs | |

Each phase ends with a report: work completed, skills created or enhanced, tests run, results,
gaps, next steps.

---

## 8. Decisions only you can make

1. **Architecture:** about 10 consolidated skills with references (recommended), or literally one
   skill per listed item?
2. **Where the new skills live:**
   (a) in the robot repo `.claude/skills/`, through PRs (consistent with the current rule, but
   mechanical and strategy content would sit in a code repo);
   (b) a new team repo such as `3658-engineering-ai`, plus claude.ai uploads for students who use
   chat; or
   (c) personal `~/.claude/skills` only.
   Recommended: **(b)** for non-code skills, while frc-java and the reviewer stay in the robot repo.
3. **Agents:** 3 (recommended) or the full 12?
4. **Shop equipment and materials list** (CNC router? lathe? which printers? sheet stock?).
   frc-manufacturing needs it.
5. **Onshape:** is the team on Onshape? If you want API automation, create API keys yourself; I
   won't handle the secret values in chat.
6. **CadQuery:** OK to `pip install cadquery` for scripted STEP/DXF generation?
7. **Housekeeping:** switch the local repo checkout to `main` and pull?

## 9. Validation performed in Phase 1

| Check | Result |
|---|---|
| frc-java copies identical (repo, upload zip, removed backup) | PASSED (compared file by file, ignoring line endings) |
| frc-java loads in this session | PASSED (listed as an enabled claude.ai skill and available as `frc-java:frc-java`) |
| frc-code-reviewer personal and repo copies identical | PASSED |
| frc-code-reviewer produces useful findings | PASSED previously (2026-12-03 run, 4 findings fixed in PR #7). Not re-run today. |
| Robot code build | NOT TESTED today (not needed for an audit) |
| CAD generation of any kind | NOT TESTED |
