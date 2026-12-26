# Competition software release

A competition build is a **tagged, reviewed, CI-green commit on `main`**. Nothing else goes on the
robot at an event.

## Before the event (target: schedule week 8, Mar 6–11, for Chelsea)
1. All release PRs merged through the normal review; CI checks `test (ubuntu-latest)` and
   `test (windows-latest)` green.
2. `frc-code-reviewer` run on the release diff since the last tag. Blockers fixed.
3. Safety gates in `Constants` match commissioning evidence (docs/Robot-Commissioning.md). Never
   flipped to make a release work.
4. Every autonomous routine tested on the real robot from both alliance stations, including the
   fail-stopped cases. A simple fallback auto selected and tested.
5. Vendordeps and WPILib unchanged since the last robot test (no version bumps in event week).
6. Tag: `event-<event>-v<n>` (proposal, e.g. `event-chelsea-v1`) with release notes: what
   changed, what was tested, known issues.
7. Keep the previous tag as the rollback build. Confirm the driver laptop and a backup laptop can
   both build and deploy it offline.

## Deploying
Deploying to the robot is a person's decision, made with the robot in a safe state. Claude never
deploys or enables the robot (repo CLAUDE.md). After deploy: check the version shown in telemetry
matches the tag, and run the disabled checks from the pit checklist.

## At the event (hotfix)
Smallest fix that solves the problem, on a branch from the event tag, built and tested (sim or
bench) before it goes on the robot. Reviewed by a second person even if informally. Tagged
`event-<event>-v<n+1>`. Merge back to `main` after the event through a normal PR. If the fix
can't be tested, prefer the fallback (disable the mechanism, run the simple auto).
