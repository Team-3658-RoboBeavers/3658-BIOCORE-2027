"""Team 3658 FRC engineering calculations (stdlib only, SI units internally).

Every result here is a THEORETICAL PREDICTION. It must be confirmed by measurement before it is
treated as robot performance. Motor model follows WPILib's DCMotor (linear brushed-DC
approximation): R = V/I_stall, Kt = T_stall/I_stall, Kv = w_free/(V - R*I_free).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

G = 9.80665  # m/s^2, standard gravity

# ---------------------------------------------------------------- unit helpers
IN = 0.0254          # m per inch
LB = 0.45359237      # kg per pound-mass
LBF = 4.4482216152605  # N per pound-force


def rpm_to_radps(rpm: float) -> float:
    return rpm * 2 * math.pi / 60


def radps_to_rpm(w: float) -> float:
    return w * 60 / (2 * math.pi)


# ---------------------------------------------------------------- motor model
@dataclass(frozen=True)
class DCMotor:
    name: str
    free_speed_rpm: float
    stall_torque_nm: float
    stall_current_a: float
    free_current_a: float
    nominal_voltage: float = 12.0
    source: str = ""

    @property
    def free_speed_radps(self) -> float:
        return rpm_to_radps(self.free_speed_rpm)

    @property
    def resistance_ohm(self) -> float:
        return self.nominal_voltage / self.stall_current_a

    @property
    def kt(self) -> float:
        """N*m per amp."""
        return self.stall_torque_nm / self.stall_current_a

    @property
    def kv(self) -> float:
        """rad/s per volt."""
        return self.free_speed_radps / (
            self.nominal_voltage - self.resistance_ohm * self.free_current_a)

    def current(self, speed_radps: float, voltage: float) -> float:
        """Stator current (A) for one motor at a shaft speed and applied voltage."""
        return (voltage - speed_radps / self.kv) / self.resistance_ohm

    def torque(self, current_a: float) -> float:
        return self.kt * current_a

    def speed_at_torque(self, torque_nm: float, voltage: float) -> float:
        """Steady-state shaft speed (rad/s) when delivering torque_nm at voltage."""
        return self.kv * (voltage - self.resistance_ohm * torque_nm / self.kt)

    def gearbox(self, n: int) -> "DCMotor":
        """n identical motors on one shaft, modelled as one motor (as WPILib does)."""
        return replace(self, name=f"{n}x {self.name}",
                       stall_torque_nm=self.stall_torque_nm * n,
                       stall_current_a=self.stall_current_a * n,
                       free_current_a=self.free_current_a * n)


_WCP_X60 = ("WCP docs, Kraken X60 motor performance, read 2026-12-26: https://docs.wcproducts.com/"
            "welcome/electronics/kraken-x60/kraken-x60-motor/overview-and-features/motor-performance.md")
_WCP_X44 = ("WCP docs, Kraken X44 motor performance, read 2026-12-26: https://docs.wcproducts.com/"
            "welcome/electronics/kraken-x44/kraken-x44-motor/overview-and-features/motor-performance.md")

# Nominal voltage is not published on the WCP pages; 12 V is the FRC/WPILib convention (assumption).
MOTORS: dict[str, DCMotor] = {
    "kraken_x60": DCMotor("Kraken X60 (trapezoidal)", 6000, 7.09, 366, 2, source=_WCP_X60),
    "kraken_x60_foc": DCMotor("Kraken X60 (FOC)", 5800, 9.37, 483, 2, source=_WCP_X60),
    "kraken_x44": DCMotor("Kraken X44 (trapezoidal)", 7758, 4.11, 279, 3, source=_WCP_X44),
    "kraken_x44_foc": DCMotor("Kraken X44 (FOC)", 7368, 5.01, 329, 3, source=_WCP_X44),
}


# Team decision 2026-12-26: every motor is a Kraken X60 or X44, and the team has Phoenix Pro, so FOC
# data is the default. Check designs with foc=False too, in case a device's license isn't active.
TEAM_MOTORS = ("x60", "x44")


def team_motor(model: str, foc: bool = True) -> DCMotor:
    model = model.lower().replace("kraken", "").replace("_", "").strip()
    if model not in TEAM_MOTORS:
        raise ValueError(f"team uses only Kraken X60/X44, not {model!r}")
    return MOTORS[f"kraken_{model}" + ("_foc" if foc else "")]


_SDS_MK5I = ("SDS MK5i product page + gear-ratio image (MK5n_Gear_Ratios.png), read 2026-12-26: "
             "https://www.swervedrivespecialties.com/products/mk5i-swerve-module")

# Exact ratios from the published tooth counts; SDS rounds them to 7.03 / 6.03 / 5.27.
# Wheel diameter is the nominal 4 in tread OD; effective diameter shrinks with wear, so measure it.
SDS_MK5I = {
    "drive_ratio": {
        "R1": (54 / 12) * (25 / 32) * (30 / 15),
        "R2": (54 / 14) * (25 / 32) * (30 / 15),
        "R3": (54 / 16) * (25 / 32) * (30 / 15),
    },
    "steer_ratio": 26.0,
    "wheel_diameter_m": 4 * 0.0254,
    "source": _SDS_MK5I,
}


# ---------------------------------------------------------------- drivetrain
def drive_free_speed_mps(motor: DCMotor, ratio: float, wheel_diameter_m: float) -> float:
    """Theoretical free speed. Real robots typically reach noticeably less: measure it."""
    return motor.free_speed_radps / ratio * wheel_diameter_m / 2


def traction_limit_n(robot_mass_kg: float, mu: float) -> float:
    return mu * robot_mass_kg * G


def wheel_force_n(motor: DCMotor, n_motors: int, ratio: float, wheel_diameter_m: float,
                  current_limit_a: float | None = None, efficiency: float = 1.0) -> float:
    """Max tractive force from motors (stall, or at the stator current limit if given)."""
    i = motor.stall_current_a if current_limit_a is None else min(current_limit_a,
                                                                   motor.stall_current_a)
    return n_motors * motor.torque(i) * ratio * efficiency / (wheel_diameter_m / 2)


# ---------------------------------------------------------------- linear mechanisms
@dataclass
class LinearResult:
    reached: bool
    time_s: float
    final_velocity_mps: float
    peak_current_per_motor_a: float


def simulate_linear(motor: DCMotor, n_motors: int, ratio: float, drum_radius_m: float,
                    mass_kg: float, distance_m: float, *, gravity: bool = True,
                    voltage: float = 12.0, current_limit_a: float | None = None,
                    efficiency: float = 1.0, max_force_n: float | None = None,
                    dt: float = 0.0005, max_time_s: float = 10.0) -> LinearResult:
    """Time to move a mass distance_m from rest at full voltage (elevator if gravity, drive if not).

    Simplifications: constant voltage (no battery sag), current limit applied to stator current,
    no friction except `efficiency`, no deceleration phase (time to reach, not to stop at).
    Like WPILib's DCMotor, torque = Kt*I ignores the free-current loss, so unloaded top speed is
    voltage*Kv (about 0.5% above the published free speed for a Kraken X60).
    """
    g = G if gravity else 0.0
    # Back-EMF damping time constant shrinks with ratio^2; explicit Euler is unstable if dt > tau.
    damping = n_motors * motor.kt * ratio ** 2 * efficiency / (
        drum_radius_m ** 2 * motor.kv * motor.resistance_ohm)
    dt = min(dt, 0.1 * mass_kg / damping)
    x = v = t = peak = 0.0
    while x < distance_m:
        w_motor = v / drum_radius_m * ratio
        i = motor.current(w_motor, voltage)
        if current_limit_a is not None:
            i = min(i, current_limit_a)
        peak = max(peak, i)
        force = n_motors * motor.torque(i) * ratio * efficiency / drum_radius_m
        if max_force_n is not None:
            force = min(force, max_force_n)
        net = force - mass_kg * g
        if t == 0.0 and net <= 0:
            raise ValueError(f"cannot move load: available force {force:.1f} N "
                             f"<= gravity load {mass_kg * g:.1f} N")
        v += net / mass_kg * dt
        x += v * dt
        t += dt
        if t >= max_time_s:
            return LinearResult(False, t, v, peak)
    return LinearResult(True, t, v, peak)


def sweep_ratio(evaluate, ratios):
    """Return (best_ratio, best_value, all_results) minimising evaluate(ratio); skips ValueError."""
    results = []
    for r in ratios:
        try:
            results.append((r, evaluate(r)))
        except ValueError:
            continue
    if not results:
        raise ValueError("no ratio in the sweep works")
    best = min(results, key=lambda p: p[1])
    return best[0], best[1], results


# ---------------------------------------------------------------- arms
def arm_gravity_torque_nm(mass_kg: float, cg_distance_m: float, angle_from_horizontal_rad: float) -> float:
    return mass_kg * G * cg_distance_m * math.cos(angle_from_horizontal_rad)


def arm_hold_current_a(motor: DCMotor, n_motors: int, ratio: float, torque_nm: float,
                       efficiency: float = 1.0) -> float:
    """Per-motor stator current to hold a static torque (stalled)."""
    return torque_nm / (ratio * efficiency * n_motors * motor.kt)


# ---------------------------------------------------------------- projectile (no drag)
def projectile_speed_for_target(dx_m: float, dy_m: float, angle_rad: float) -> float:
    """Launch speed to pass through (dx, dy) at a launch angle. Ignores drag, spin and lift."""
    denom = 2 * math.cos(angle_rad) ** 2 * (dx_m * math.tan(angle_rad) - dy_m)
    if denom <= 0:
        raise ValueError("target unreachable at this angle")
    return math.sqrt(G * dx_m ** 2 / denom)


def projectile_angles_for_target(speed_mps: float, dx_m: float, dy_m: float) -> tuple[float, float]:
    """(low, high) launch angles in rad to hit (dx, dy). Ignores drag."""
    v2 = speed_mps ** 2
    disc = v2 ** 2 - G * (G * dx_m ** 2 + 2 * dy_m * v2)
    # Tolerance lets the exact max-range (single-solution) case survive float rounding.
    if disc < -1e-9 * v2 ** 2:
        raise ValueError("target out of range at this speed")
    root = math.sqrt(max(disc, 0.0))
    return math.atan((v2 - root) / (G * dx_m)), math.atan((v2 + root) / (G * dx_m))


# ---------------------------------------------------------------- stability
def static_tip_angle_rad(cg_height_m: float, cg_to_tipping_edge_m: float) -> float:
    """Tilt angle at which the CG passes over the tipping edge."""
    return math.atan2(cg_to_tipping_edge_m, cg_height_m)


def tip_acceleration_mps2(cg_height_m: float, cg_to_tipping_edge_m: float) -> float:
    """Horizontal acceleration (or braking) that starts lifting the wheels on flat ground."""
    return G * cg_to_tipping_edge_m / cg_height_m


def combined_cg(items):
    """items: iterable of (mass_kg, (x, y, z)). Returns (total_mass, (x, y, z))."""
    items = list(items)
    m = sum(i[0] for i in items)
    return m, tuple(sum(i[0] * i[1][k] for i in items) / m for k in range(3))


# ---------------------------------------------------------------- structures
def rect_tube_area_moment(width: float, height: float, wall: float) -> float:
    """Second moment of area about the axis bending across `height` (same length units^4)."""
    return (width * height ** 3 - (width - 2 * wall) * (height - 2 * wall) ** 3) / 12


def cantilever_end_deflection(force_n: float, length_m: float, e_pa: float, i_m4: float) -> float:
    return force_n * length_m ** 3 / (3 * e_pa * i_m4)


def simply_supported_center_deflection(force_n: float, length_m: float, e_pa: float, i_m4: float) -> float:
    return force_n * length_m ** 3 / (48 * e_pa * i_m4)


def bending_stress_pa(moment_nm: float, extreme_fiber_m: float, i_m4: float) -> float:
    return moment_nm * extreme_fiber_m / i_m4


def safety_factor(allowable: float, actual: float) -> float:
    return math.inf if actual == 0 else allowable / actual


# ---------------------------------------------------------------- electrical
def battery_terminal_voltage(open_circuit_v: float, total_current_a: float, resistance_ohm: float) -> float:
    """Resistance must be MEASURED (battery analyzer + wiring); there is no safe default."""
    return open_circuit_v - total_current_a * resistance_ohm


def wire_voltage_drop(current_a: float, length_m_round_trip: float, ohm_per_m: float) -> float:
    return current_a * length_m_round_trip * ohm_per_m


def awg_ohm_per_m(awg: int, temp_c: float = 20.0) -> float:
    """Resistance of solid-equivalent annealed copper of a given AWG size.

    Diameter from the AWG definition (ASTM B258): d = 0.127 mm * 92**((36 - n) / 39).
    Resistivity: IACS annealed copper, 1.7241e-8 ohm*m at 20 C, coefficient 0.00393 per C.
    Stranded wire runs a few percent higher; prefer the wire maker's ohm/m when it's known.
    """
    d_m = 0.127e-3 * 92 ** ((36 - awg) / 39)
    rho = 1.7241e-8 * (1 + 0.00393 * (temp_c - 20.0))
    return rho / (math.pi * d_m ** 2 / 4)


# ---------------------------------------------------------------- sensitivity
def sensitivity(fn, params: dict, key: str, pct: float = 10.0) -> dict:
    """Output at params[key] -pct/0/+pct. fn takes **params and returns a number."""
    base = fn(**params)
    out = {"base": base}
    for sign in (-1, 1):
        p = dict(params)
        p[key] = params[key] * (1 + sign * pct / 100)
        out[f"{sign * pct:+g}%"] = fn(**p)
    return out
