# Pneumatics, springs, counterbalances (A22, A23)

## Pneumatics
- Pneumatic system rules (allowed components, pressures, required safety devices) come **only
  from the 2027 manual**. They are strict and change. Cite the rule for every component.
- Cylinder force = pressure × piston area (extend) or × (piston − rod area) (retract). Use the
  working pressure allowed by the manual, minus losses.
- Air budget: the volume per actuation × actuations per match vs. the stored volume and the
  compressor rate. Calculate it explicitly. Running out of air mid-match is a common failure.
- Good for two-position motions (deploy and retract, clamps, brakes). Poor for intermediate
  positions.

## Springs and counterbalance
- **Gas springs:** near-constant force over the stroke; good for counterbalancing arms and
  elevators. Force falls off with temperature and over time. Use the vendor's force rating, cited.
- **Constant-force springs:** good for elevator counterbalance (near-constant force over long
  travel).
- **Extension and torsion springs:** force changes with deflection (F = k·x). Size them so the
  spring torque matches the gravity torque curve over the arm's range as closely as practical.
  Plot both curves.
- Counterbalancing cuts the holding current and makes the control easier, but it adds a hazard.
  Stored energy must be safe during maintenance (procedure to relieve it, guarding).

## Stored-energy safety
Every stored-energy device (springs, gas springs, pneumatics, catapults) needs: a safe-state
procedure for pit work, guarding where it could pinch or launch, and a design-review sign-off.
Check the 2027 manual's safety and stored-energy rules.
