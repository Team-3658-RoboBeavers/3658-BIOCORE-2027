# Competition readiness assessment (F16)

Rate each line **Ready / At risk / Not ready / NOT TESTED**, with evidence.

## Robot
- [ ] Passes a self-inspection against the 2027 inspection checklist (official, cited version).
- [ ] Weight with margin for event repairs (weighed, not CAD).
- [ ] Reliability run completed for each scoring mechanism (failures / cycles).
- [ ] FMEA actions for S ≥ 9 closed. S ≥ 7 have spares and a practiced swap.
- [ ] Batteries: count, ages, analyzer results, charging plan.

## Software
- [ ] Competition build is a tagged commit on `main`, CI green, reviewed (frc-code-reviewer).
- [ ] Safety gates reflect the actual commissioning evidence (robot repo
      docs/Robot-Commissioning.md).
- [ ] Every autonomous routine was tested on the real robot, from both alliance stations, with
      fail-stopped behavior verified.
- [ ] Fallback autonomous (simple, reliable) selected and tested.
- [ ] A known-good previous build is available for rollback.
- [ ] Release steps in frc-java references/release.md done (tag, notes, offline deploy check).

## Drive team
- [ ] Practice hours logged. Cycle times measured in practice.
- [ ] Controls reference card. Driver and operator agree on every binding.
- [ ] Pre-match and post-match checklists exist and have been rehearsed.

## Pit
- [ ] Spares list and tool kit packed (frc-team-operations), including spare Kraken X60 and X44
      motors with Talon FX firmware matching the robot's Phoenix version.
- [ ] Repair procedures for the top 5 failure modes.

## Timing (team-profile.md events)
Run this assessment in schedule week 8 (Mar 6–11) before Chelsea (Mar 12–14), and again in the
week before Lakeview (Apr 1–3) after the Chelsea fixes.

## Summary format
Overall: Ready / Ready with risks / Not ready. Then the top 3 risks, each with mitigation and
owner, then a list of everything NOT TESTED.
