# Robot-code review checklist

Rate each finding **Blocker** (unsafe or wrong behavior), **Should fix**, or **Nit**. Cite
`file:line`. Only report issues you can point to in the code.

## Safety
- [ ] Every actuator command leaves outputs in a defined safe state on end **and** interruption.
- [ ] Disabled, mode changes, and re-enable cannot leave stale outputs or duplicate bindings.
- [ ] No safety/commissioning gate (`*_VERIFIED`, startup guards) changed without evidence plus
      an updated test.
- [ ] No invented hardware values (CAN IDs, ratios, offsets, inversions, limits, gains).
      Placeholders are clearly marked.
- [ ] Current/output limits, travel limits or homing, and interlocks are present for new actuators.
- [ ] Autonomous fails stopped on bad input, unknown alliance, timeout, and stale sensors.

## Correctness
- [ ] Mechanism ownership/requirements are correct; no two commands fight over hardware.
- [ ] Units, signs, coordinate frames, and angle wrap are correct and documented.
- [ ] Sensor data validity is checked (NaN, stale timestamps, disconnected devices).
- [ ] Timestamps use the right time base (e.g. Phoenix vs WPILib time for vision measurements).
- [ ] Alliance handling and field-relative directions are correct for both alliances.

## Loop timing
- [ ] No blocking calls, sleeps, unbounded waits, or file I/O in periodic/command loops.
- [ ] No per-loop allocations or heavy work that could overrun the loop period.

## APIs and dependencies
- [ ] APIs exist in the pinned WPILib/vendordep versions (not prior-season names).
- [ ] Vendordep changes match an official compatibility matrix.

## Tests and maintainability
- [ ] New behavior has tests; safety tests would actually fail if the guard broke.
- [ ] Matches existing style; no unrelated refactors; comments explain *why*.
- [ ] Telemetry is useful and not flooding.
