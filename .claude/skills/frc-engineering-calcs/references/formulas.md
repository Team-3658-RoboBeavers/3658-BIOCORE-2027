# Governing equations (as implemented in scripts/frc_calcs.py)

Standard textbook mechanics. Symbols in SI. g = 9.80665 m/s².

## 1. DC motor (WPILib DCMotor model)
- R = V_nom / I_stall  · Kt = T_stall / I_stall  · Kv = ω_free / (V_nom − R·I_free)
- I(ω, V) = (V − ω/Kv) / R  · T = Kt·I  · ω(T, V) = Kv·(V − R·T/Kt)
- n identical motors on one shaft: T_stall, I_stall, I_free × n; ω_free unchanged.
- Gear ratio r (motor turns per output turn): ω_out = ω_motor / r, T_out = T_motor · r · η.

## 2. Drivetrain
- v_free = ω_free / r · D/2
- F_motor = n · Kt · I · r · η / (D/2), where I = stall current or the stator current limit
- F_traction = μ · m · g. Usable force = min(F_motor, F_traction). μ must be measured for the
  team's wheel tread on carpet. Do not assume a value.

## 3. Linear mechanism (elevator, or drive with gravity off)
- m·a = n·Kt·I(ω)·r·η / r_drum − m·g, with ω = v/r_drum·r. Integrated with explicit Euler.
  The step is limited to 0.1·τ, where τ = m·r_drum²·Kv·R / (n·Kt·r²·η) is the back-EMF damping
  time constant. A larger step diverges at high ratios (regression-tested).
- Feasibility: n·Kt·I_max·r·η / r_drum > m·g, or the mechanism cannot start.
- Optimal ratio: sweep r and minimise time. Low r stalls or crawls under load; high r is
  speed-limited.

## 4. Arm
- τ_gravity = m·g·L_cg·cos θ (θ from horizontal). Maximum is at horizontal.
- Holding current per motor = τ / (r·η·n·Kt). Check it against the stator current limit and the
  motor's thermal limits for sustained holds. Prefer counterbalance or a brake for long holds.

## 5. Projectile (no drag)
- Speed for target (Δx, Δy) at angle θ: v² = g·Δx² / [2cos²θ·(Δx·tanθ − Δy)]
- Angles for speed v: tanθ = [v² ± √(v⁴ − g(gΔx² + 2Δy·v²))] / (gΔx)
- Real game pieces have drag and spin. Use these only to size the test matrix.

## 6. Stability
- CG = Σmᵢrᵢ / Σmᵢ
- Static tip angle about an edge: θ = atan(d / h). d = horizontal CG-to-edge distance, h = CG height.
- Acceleration that unloads the rear wheels: a = g·d / h (also applies to braking and to
  defensive hits, approximately).

## 7. Structures
- Rectangular tube: I = [b·h³ − (b−2t)(h−2t)³] / 12
- Cantilever, end load: δ = F·L³ / (3EI) · Simply supported, centre load: δ = F·L³ / (48EI)
- Bending stress σ = M·c / I · Safety factor = allowable / actual
- E and yield strength must come from a cited source for the exact alloy and temper.

## 8. Electrical
- V_terminal = V_oc − I_total·R_internal. R comes from a battery analyzer. No default.
- Copper wire Ω/m by gauge: `fc.awg_ohm_per_m(awg, temp_c)` (ASTM B258 diameter, IACS resistivity;
  solid-equivalent, so stranded wire is a few percent higher).
- Wire drop: ΔV = I · L_round-trip · (Ω/m). Ω/m comes from the wire manufacturer or a gauge table
  with a cited source.
