# Intakes, indexers, transport (A16, A17)

**Game-piece geometry, material and handling rules come from the 2027 manual.** Nothing here
assumes a BIOCORE game piece.

## Intake concepts
- **Over-the-bumper roller intake:** deploys outside the frame perimeter (check the 2027
  extension rules). Wide acquisition zone, but exposed to impacts.
- **Under-the-bumper / inside-the-frame intake:** protected and simpler, but a narrower
  acquisition zone and a ground-clearance constraint.
- **Claw or grabber:** for game pieces that must be oriented or held precisely. Slower to
  acquire.
- "Touch it, own it": the acquisition zone width and the tolerance to game-piece orientation
  usually matter more than roller speed.

## Key parameters (prototype them; don't guess)
Compression (how much the rollers squeeze the game piece), roller surface (grip material),
roller surface speed vs. robot drive speed (rollers usually need to run faster than the robot
approaches), roller spacing, and deploy angle. Vary one at a time (test-plan.md §Prototype).

## Indexer and transport
- Define the game-piece path and each **state** (empty, acquiring, staged, ready, feeding). Each
  state boundary needs a sensor (beam break, distance sensor, current spike) for the software
  state machine (frc-java).
- Avoid handoffs where possible. Every handoff is a jam point. Where one is needed, overlap the
  two contact zones.
- Plan jam clearing: a reverse function and access for hands in the pit.

## Sizing
- Roller motor: intake rollers are usually speed-limited, not torque-limited. Check the stall
  case anyway (a game piece wedged in) against the current limit.
- Deploy mechanism: treat it as an arm (arm.md), with hard stops at both ends and impact loads
  from robot contact.

## Failure modes
Bent deploy arms from contact, roller belts slipping, game piece jammed at the handoff, sensor
misalignment, polycarbonate cracking at bolt holes, wiring damage at the deploy pivot.
