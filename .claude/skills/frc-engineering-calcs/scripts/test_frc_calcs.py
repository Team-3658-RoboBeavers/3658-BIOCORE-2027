"""Hand-calculated checks for frc_calcs. Run: python -I test_frc_calcs.py (from this folder's path)."""

import math
import os
import sys
import unittest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import frc_calcs as fc  # noqa: E402

X60 = fc.MOTORS["kraken_x60"]


class MotorModel(unittest.TestCase):
    def test_derived_constants_match_hand_calc(self):
        self.assertAlmostEqual(X60.kt, 7.09 / 366, places=9)
        self.assertAlmostEqual(X60.resistance_ohm, 12 / 366, places=9)
        # 628.3185 rad/s / (12 - 0.0327869*2)
        self.assertAlmostEqual(X60.kv, 52.6475, places=3)

    def test_current_endpoints(self):
        self.assertAlmostEqual(X60.current(0, 12), 366, places=6)
        self.assertAlmostEqual(X60.current(X60.free_speed_radps, 12), 2.0, places=6)

    def test_speed_at_zero_torque_is_free_speed_without_friction(self):
        # Model ignores free-current torque loss, so zero-torque speed slightly exceeds free speed.
        self.assertAlmostEqual(X60.speed_at_torque(0, 12), 12 * X60.kv, places=6)

    def test_gearbox_scales_torque_not_speed(self):
        g = X60.gearbox(2)
        self.assertAlmostEqual(g.stall_torque_nm, 14.18)
        self.assertAlmostEqual(g.free_speed_rpm, 6000)
        self.assertAlmostEqual(g.kt, X60.kt)

    def test_awg_resistance_matches_standard_table(self):
        # Standard solid-copper values at 20 C (mohm/m): 6 AWG 1.296, 10 AWG 3.277, 12 AWG 5.211, 18 AWG 20.95
        for awg, mohm in ((6, 1.296), (10, 3.277), (12, 5.211), (18, 20.95)):
            self.assertAlmostEqual(fc.awg_ohm_per_m(awg) * 1000, mohm, delta=mohm * 0.005)
        self.assertGreater(fc.awg_ohm_per_m(12, temp_c=60), fc.awg_ohm_per_m(12))

    def test_team_motor_policy(self):
        self.assertIs(fc.team_motor("x60"), fc.MOTORS["kraken_x60_foc"])  # Pro licensed: FOC default
        self.assertIs(fc.team_motor("Kraken X44", foc=False), fc.MOTORS["kraken_x44"])
        with self.assertRaises(ValueError):
            fc.team_motor("neo")

    def test_every_motor_has_a_source(self):
        for m in fc.MOTORS.values():
            self.assertTrue(m.source.startswith("WCP docs"), m.name)


class Drivetrain(unittest.TestCase):
    def test_free_speed(self):
        # 6000 rpm / 6 = 1000 rpm at a 4 in wheel -> pi*0.1016 m * 1000/60
        v = fc.drive_free_speed_mps(X60, 6.0, 4 * fc.IN)
        self.assertAlmostEqual(v, math.pi * 0.1016 * 1000 / 60, places=9)

    def test_matches_sds_published_mk5i_free_speeds(self):
        # SDS gear-ratio table, Kraken X60 rows (ft/s, rounded to 0.1)
        published = {("kraken_x60_foc", "R1"): 14.4, ("kraken_x60_foc", "R2"): 16.8,
                     ("kraken_x60_foc", "R3"): 19.2, ("kraken_x60", "R1"): 14.9,
                     ("kraken_x60", "R2"): 17.4, ("kraken_x60", "R3"): 19.9}
        mk5i = fc.SDS_MK5I
        for (motor, ratio), fps in published.items():
            v = fc.drive_free_speed_mps(fc.MOTORS[motor], mk5i["drive_ratio"][ratio],
                                        mk5i["wheel_diameter_m"])
            self.assertAlmostEqual(v / 0.3048, fps, delta=0.05, msg=(motor, ratio))

    def test_traction_limit(self):
        self.assertAlmostEqual(fc.traction_limit_n(50, 1.0), 50 * 9.80665)

    def test_current_limited_force(self):
        f = fc.wheel_force_n(X60, 4, 6.0, 0.1016, current_limit_a=60)
        self.assertAlmostEqual(f, 4 * X60.kt * 60 * 6.0 / 0.0508, places=6)


class Linear(unittest.TestCase):
    def test_horizontal_never_faster_than_unloaded_top_speed(self):
        r = fc.simulate_linear(X60, 1, 10.0, 0.02, 5.0, 1.0, gravity=False)
        top = 12 * X60.kv / 10.0 * 0.02  # model's no-load speed (see simulate_linear docstring)
        self.assertTrue(r.reached)
        self.assertGreater(r.time_s, 1.0 / top)
        self.assertLessEqual(r.final_velocity_mps, top)

    def test_cannot_lift_raises(self):
        # stall force = 7.09*1/0.05 = 141.8 N < 20 kg * g = 196 N
        with self.assertRaises(ValueError):
            fc.simulate_linear(X60, 1, 1.0, 0.05, 20.0, 1.0)

    def test_current_limit_respected(self):
        r = fc.simulate_linear(X60, 2, 8.0, 0.0254, 8.0, 1.2, current_limit_a=40)
        self.assertLessEqual(r.peak_current_per_motor_a, 40 + 1e-9)

    RATIOS = [0.1, 1, 2, 3, 4, 5, 6, 8, 10, 12, 15, 20, 30, 40]

    def _best(self, mass):
        def t(ratio):
            return fc.simulate_linear(X60, 2, ratio, 0.0254, mass, 1.2, current_limit_a=60).time_s
        return fc.sweep_ratio(t, self.RATIOS)

    def test_sweep_skips_infeasible_and_finds_interior_optimum(self):
        best, _, results = self._best(8.0)
        # ratio 0.1: stall force 2*7.09*0.1/0.0254 = 55.8 N < 8 kg*g = 78.5 N
        self.assertNotIn(0.1, [r for r, _ in results])
        self.assertNotIn(best, (self.RATIOS[1], self.RATIOS[-1]))

    def test_optimal_ratio_rises_with_load(self):
        self.assertLess(self._best(8.0)[0], self._best(25.0)[0])

    def test_high_ratio_is_numerically_stable(self):
        # Regression: with a fixed 0.5 ms step, ratio 40 diverged and returned 0.006 s.
        r = fc.simulate_linear(X60, 2, 40, 0.0254, 8.0, 1.2)
        top = 12 * X60.kv / 40 * 0.0254
        self.assertGreater(r.time_s, 1.2 / top)


class ArmProjectileStability(unittest.TestCase):
    def test_arm_torque(self):
        self.assertAlmostEqual(fc.arm_gravity_torque_nm(2, 0.5, 0), 2 * 9.80665 * 0.5)
        self.assertAlmostEqual(fc.arm_gravity_torque_nm(2, 0.5, math.pi / 2), 0, places=9)

    def test_hold_current(self):
        i = fc.arm_hold_current_a(X60, 1, 50, 10)
        self.assertAlmostEqual(i, 10 / (50 * X60.kt))

    def test_projectile_45_deg_flat_range(self):
        v = fc.projectile_speed_for_target(10, 0, math.radians(45))
        self.assertAlmostEqual(v, math.sqrt(10 * 9.80665), places=9)
        low, high = fc.projectile_angles_for_target(v, 10, 0)
        self.assertAlmostEqual(low, math.radians(45), places=6)
        self.assertAlmostEqual(high, math.radians(45), places=6)

    def test_projectile_unreachable(self):
        with self.assertRaises(ValueError):
            fc.projectile_angles_for_target(3, 10, 0)

    def test_tipping(self):
        self.assertAlmostEqual(fc.static_tip_angle_rad(0.3, 0.3), math.pi / 4)
        self.assertAlmostEqual(fc.tip_acceleration_mps2(0.3, 0.3), 9.80665)

    def test_combined_cg(self):
        m, cg = fc.combined_cg([(1, (0, 0, 0)), (3, (4, 0, 2))])
        self.assertEqual(m, 4)
        self.assertEqual(cg, (3, 0, 1.5))


class StructuresElectrical(unittest.TestCase):
    def test_rect_tube(self):
        # 1x2 in, 1/16 wall, bending across the 2 in side: (8 - 0.875*1.875^3)/12
        self.assertAlmostEqual(fc.rect_tube_area_moment(1, 2, 0.0625), 0.186015, places=5)

    def test_beams(self):
        self.assertAlmostEqual(fc.cantilever_end_deflection(100, 1, 200e9, 1e-8), 1 / 60)
        self.assertAlmostEqual(fc.simply_supported_center_deflection(100, 1, 200e9, 1e-8), 1 / 960)
        self.assertAlmostEqual(fc.bending_stress_pa(10, 0.01, 1e-8), 1e7)

    def test_battery_and_wire(self):
        self.assertAlmostEqual(fc.battery_terminal_voltage(12.8, 200, 0.02), 8.8)
        self.assertAlmostEqual(fc.wire_voltage_drop(40, 2, 0.005), 0.4)

    def test_sensitivity(self):
        s = fc.sensitivity(lambda a, b: a * b, {"a": 2, "b": 5}, "a", 10)
        self.assertAlmostEqual(s["base"], 10)
        self.assertAlmostEqual(s["-10%"], 9)
        self.assertAlmostEqual(s["+10%"], 11)


if __name__ == "__main__":
    unittest.main(verbosity=2)
