# Skill issues and improvement requests

Anyone (student or mentor) adds a row when Claude gave a wrong, unsafe, made-up, unhelpful or
missing answer, or a skill didn't load when it should have. Reviewed weekly
(`docs/engineering/maintenance.md`). Fixes go through a PR; record the PR number here.

| Date | Reported by | Skill or agent | What happened (request and answer) | Severity (safety / wrong / unhelpful / missing) | Fix and PR | Status |
|---|---|---|---|---|---|---|
| 2026-12-26 | Phase 9 validation | frc-game-strategy | Answer called BIOCORE a placeholder name | wrong | Official name added to game README (PR #21) | Fixed |
| 2026-12-26 | Phase 9 validation | frc-electrical | Answer named a Talon FX fault `Fault_BrownoutDetected` that does not exist | wrong | Real fault names in troubleshooting.md (PR #21) | Fixed |
| 2026-12-26 | Phase 9 validation | frc-java, frc-test-and-reliability | "Review this subsystem/design" with nothing attached loads no skill | unhelpful | Attach the file or PR when asking; no change | Accepted |
| 2026-12-26 | Phase 9 validation | frc-robot-architecture, frc-cad | Held-out misses: turret vs fixed shooter loaded mechanism design; collision check didn't load frc-cad | missing | Watch; revisit descriptions if seen in real use | Open |
