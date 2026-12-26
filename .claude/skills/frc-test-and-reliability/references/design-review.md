# Design review checklist (A39)

Report findings as **Blocker / Should fix / Nit**, each with the evidence (drawing, calc, test)
and the smallest fix. If you can't verify something, say "not verified" rather than passing it.

## Requirements and rules
- [ ] Traces to requirement IDs. Meets them by analysis or test (status stated honestly).
- [ ] Rule compliance checked against the **2027 manual sections** (cited): size, extension,
      weight, safety, bumpers, electrical.

## Mechanical
- [ ] Load path identified. Critical parts have a calculated stress or deflection with a safety
      factor (frc-engineering-calcs), with the material and temper cited.
- [ ] Shafts retained, bearings supported on both sides where loaded, no fastener carrying
      bearing load.
- [ ] Belt and chain tensioning and wrap; hard stops sized for impact.
- [ ] Fasteners: locking method, accessible with standard tools.
- [ ] Mass within allocation. CG effect checked (budgets.md).
- [ ] Manufacturable with the team's actual tools (frc-manufacturing).
- [ ] Serviceable: wear parts swap in the pit within the target time.
- [ ] Pinch, shear and stored-energy hazards guarded or controlled.

## Electrical
- [ ] Every motor has a planned current limit. Wiring routed through motion with strain relief.
- [ ] Sensors for homing and limits are planned. CAN ID and bus assignment comes from the repo's
      CAN docs (no invented IDs).

## Controls and software
- [ ] Control approach (open loop / PID + feedforward / profile) and the needed sensors identified.
- [ ] Safe state on disable and interrupt, travel limits, jam detection, interlocks with other
      mechanisms.
- [ ] Testable in simulation before hardware where practical.

## Integration
- [ ] No interference across the full range of motion (CAD check).
- [ ] Handoffs to and from other mechanisms are defined and tested.
