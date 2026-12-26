# Electrical troubleshooting trees

General order: **safe the robot (disabled, battery out if touching wiring) → reproduce → read logs
(Driver Station, .wpilog, .hoot) → isolate → one change → retest → record** (frc-test-and-reliability
failure-analysis.md).

## Brownout or reboot under load
1. Log check: battery voltage minimum, total current, which mechanisms were running.
2. Battery: test it on a battery analyzer and swap in a known-good one. Is the main terminal or
   lug loose or warm?
3. Main power path: main breaker, power-distribution device terminals, crimp quality, wire gauge.
4. Load: are current limits applied on every Kraken (read back the configs)? Is a mechanism stalled
   or binding?
5. Fix order: mechanical binding → current limits → power path → software staggering.

## CAN device missing or intermittent
1. Which bus and which devices? If everything past one point drops out, look at the wiring between
   the last good and first bad device.
2. Unpowered: termination about 60 Ω? Open (~120 Ω) means a missing terminator or a break. Near
   0 Ω means a short.
3. Connectors: pull-test, look for pushed-back pins or swapped CAN-H/L.
4. Device: lights on? Firmware matches? Duplicate ID on that bus?
5. Load: utilization near the limit? Error counters rising?

## Motor or controller fault
1. Read the Talon FX faults (Tuner X or logged signals): over-temperature, undervoltage
   (`Fault_Undervoltage`), bridge brownout (`Fault_BridgeBrownout`; there is no `Fault_BrownoutDetected`
   in 26.70.0-alpha-2), unlicensed-feature (`Fault_UnlicensedFeatureInUse`: FOC or Pro request without an active
   license).
2. Hot motor → stall or bind, wrong current limit, or a gear ratio too fast for the load.
3. Wrong direction → inversion config versus the commissioning record. Never "fix" it with a
   sign flip in random code.

## Radio or communication loss
1. Driver Station log: was it a comms loss or a robot reboot? (Reboot → see brownout.)
2. Radio power, Ethernet seating, radio placement near metal or motors.
3. Field and FTA logs at events. Ask the FTA/CSA; that's what they're there for.
