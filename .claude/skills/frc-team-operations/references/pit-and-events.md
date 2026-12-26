# Pit operations and emergency repair

## Pit layout
Robot cart in the center with all-around access; battery charging station away from the
walkway; tools on a wall or tool chest by category; spares bins labeled by subsystem; a clean
table for electrical work. Follow the event's pit safety rules (eye protection, no running,
battery handling); those come from FIRST and the event, not this file.

## Between-match checklist (robot)
- [ ] Battery swapped (fresh, tested, logged by battery ID)
- [ ] Bumpers correct alliance color and secure
- [ ] Visual check: loose fasteners, cracked printed parts, chain or belt tension, wiring pulled loose
- [ ] Driver Station log reviewed for brownouts or comms loss from the last match
- [ ] Mechanisms move freely by hand (robot disabled)
- [ ] Code version on the robot matches the release tag

## Emergency repair (match in under 30 minutes)
1. Safe the robot, then diagnose with the troubleshooting trees (frc-electrical, frc-java).
2. Choose the **fastest dependable fix** (swap in a spare part over repairing it). Note a
   fallback (disable a mechanism in software, run a simpler auto).
3. Retest on the cart (disabled moves, then a short enabled test with approval).
4. Log it (failure-analysis.md) to fix properly after the event.
Software changes at events follow the frc-java skill: smallest fix, verified, with a fallback.
