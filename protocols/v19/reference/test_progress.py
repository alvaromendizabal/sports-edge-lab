"""Offline admission, resume and cost regressions. No threads or cloud operations."""
from time import monotonic
import unittest

from progress import ComputeMeter, capacity, progress


class CapacityTests(unittest.TestCase):
    def slots(self, **changes):
        host = dict(requested="auto", tokens=48, ready=300, cpu=48, memory_slots=60,
                    io_slots=60, qualified=True, solo=True, instance="ml.c7i.12xlarge")
        return capacity(**{**host, **changes})

    def test_grant_and_legacy_runner(self):
        self.assertEqual(capacity("auto", 48, 300, 48, 60, 60), 42)
        self.assertEqual(self.slots(), 47)
        for opts in (dict(cpu=47), dict(cpu=192), dict(instance=None),
                     dict(solo=False), dict(qualified=False)):
            with self.subTest(opts):
                self.assertEqual(self.slots(**opts), 42)

    def test_drain_recheck_and_share(self):
        sequence = [self.slots(**opts) for opts in (
            dict(tokens=4), {}, dict(waiting=1), dict(occupied=10, waiting=2),
            dict(occupied=42), dict(tokens=30, occupied=12), {})]
        self.assertEqual(sequence, [4, 47, 41, 30, 0, 30, 47])

    def test_larger_grants_require_exclusive_qualified_host(self):
        for size in (16,24,48):
            cpu = size * 4
            host = dict(instance=f"ml.c7i.{size}xlarge",cpu=cpu,tokens=cpu,
                        memory_slots=cpu,io_slots=cpu)
            self.assertEqual(self.slots(**host),cpu-1)
            self.assertEqual(self.slots(**host,native_threads=2),(cpu-1)//2)
            self.assertEqual(self.slots(**host,qualified=False),42)
            self.assertEqual(self.slots(**host,solo=False),42)
            self.assertEqual(self.slots(**host,waiting=1,occupied=1),40)
            self.assertEqual(self.slots(**host,max_workers=22),22)

    def test_effective_capacity(self):
        for changes, expected in (
            (dict(native_threads=2), 23), (dict(occupied=1, native_threads=2), 20),
            (dict(cpu=2), 2), (dict(requested="3"), 3), (dict(max_workers=6), 6),
            (dict(memory_slots=4), 4), (dict(io_slots=0), 0), (dict(ready=1), 1)):
            with self.subTest(changes):
                self.assertEqual(self.slots(**changes), expected)
        for opts in (dict(waiting=-1), dict(qualified="true"), dict(native_threads=0),
                     dict(solo=1), dict(tokens=47.5), dict(requested=True)):
            with self.subTest(opts), self.assertRaises(ValueError):
                self.slots(**opts)

    def test_enforce_recorded_grant(self):
        args = dict(stage="Train", step="Fit", total=47, running=47, active=47, admitted=47)
        meter = ComputeMeter(approved_instance="ml.c7i.12xlarge")
        with self.assertRaises(ValueError):
            progress(**args,grant=self.slots(),meter=meter)
        meter.set_verified_rate("ml.c7i.12xlarge",2.57)
        self.assertIn("47/47 active", progress(**args, grant=self.slots(), meter=meter))
        for grant in (42, 46, 48, True):
            with self.subTest(grant), self.assertRaises(ValueError):
                progress(**args, grant=grant, meter=meter)


class CostTests(unittest.TestCase):
    def setUp(self):
        self.now = 5.
        self.meter = ComputeMeter(clock=lambda: self.now, prior_reserved_usd=75,
                                  approved_instance="ml.c7i.12xlarge")
        self.budget = dict(current_bound_usd=20.03, proposed_usd=4, closeout_usd=1)

    def verify(self):
        self.meter.set_verified_rate("ml.c7i.12xlarge", 2.57)

    def test_pending_recheck_and_ineligible_rate(self):
        self.assertIn("rate pending", self.meter.line())
        self.assertIsNone(self.meter.snapshot()["run_instance_estimate_usd"])
        for host, price in (("other", 2.57), ("ml.c7i.12xlarge", 10),
                            ("ml.c7i.12xlarge", float("nan"))):
            self.verify()
            with self.assertRaises(ValueError):
                self.meter.set_verified_rate(host, price)
            with self.assertRaises(RuntimeError):
                self.meter.check_admission(**self.budget)

    def test_preferred_host_rate_and_worker_ceiling(self):
        meter = ComputeMeter(clock=lambda: self.now)
        with self.assertRaises(ValueError):
            meter.set_verified_rate("ml.c7i.12xlarge",2.57)
        with self.assertRaises(ValueError):
            meter.set_verified_rate("ml.c7i.48xlarge", 10.282)
        meter.set_verified_rate("ml.c7i.16xlarge", 3.427)
        self.now += 3600
        line = progress("Train", "Fit", 63, running=63, active=63, admitted=63, grant=63, meter=meter)
        self.assertIn("63/63 active", line)
        self.assertIn("$3.43 at $3.427/h", line)
        self.assertEqual(meter.snapshot()["run_instance_estimate_usd"], 3.427)
        with self.assertRaises(ValueError):
            progress("Train", "Fit", 64, running=64, active=64, admitted=64, grant=64, meter=meter)

    def test_larger_host_requires_specific_approval(self):
        meter = ComputeMeter(clock=lambda: self.now, approved_instance="ml.c7i.48xlarge")
        meter.set_verified_rate("ml.c7i.48xlarge",10.282)
        self.now += 3600
        line = progress("Train","Fit",191,running=191,active=191,admitted=191,grant=191,meter=meter)
        self.assertIn("191/191 active",line)
        self.assertIn("$10.28 at $10.282/h",line)
        self.assertEqual(meter.snapshot()["run_instance_estimate_usd"],10.282)
        with self.assertRaises(ValueError):
            progress("Train","Fit",192,running=192,active=192,admitted=192,grant=192,meter=meter)

    def test_preflight_heartbeat_and_upload(self):
        self.now += 120  # Time spent verifying prerequisites belongs to this invocation.
        self.verify()
        self.now += 480
        expected = "Estimated compute $0.43 at $2.57/h · Elapsed 00:10:00 · Safety guard $200"
        for n in (1, 47, 0):
            msg = progress("Train", "Wait", 50, running=n, reused=50-n,
                           active=n, admitted=n, grant=47, meter=self.meter)
            self.assertTrue(msg.startswith(expected))
        event = self.meter.check_admission(**self.budget)
        self.assertAlmostEqual(event["guard_bound_not_bill_usd"], 100.03)
        self.assertAlmostEqual(event["run_instance_estimate_usd"], 2.57 / 6)
        self.now += 1200
        self.assertAlmostEqual(self.meter.snapshot()["run_instance_estimate_usd"], 1.285)
        self.now += 1800  # Includes archive transfer and verification.
        self.assertAlmostEqual(self.meter.snapshot()["run_instance_estimate_usd"], 2.57)

    def test_interruption_warm_replay_and_guard(self):
        self.verify()
        self.now += 3600
        old = self.meter.check_admission(**self.budget)
        self.now += 7200  # App time outside the run.
        self.meter = ComputeMeter(clock=lambda: self.now,
                                  approved_instance="ml.c7i.12xlarge",
                                  prior_reserved_usd=old["guard_bound_not_bill_usd"])
        self.assertIn("rate pending", self.meter.line())
        self.verify()
        self.now += 600
        msg = progress("Warm", "Reuse", 1000, reused=1000, meter=self.meter)
        self.assertIn("Estimated compute $0.43", msg)
        self.assertIn("1000 reused", msg)
        self.assertEqual(self.meter.snapshot()["guard_prior_reserved_usd"], 100.03)
        for projected in (78.97, 100):
            with self.assertRaises(RuntimeError):
                self.meter.check_admission(current_bound_usd=20, proposed_usd=projected,
                                           closeout_usd=1)
        self.assertAlmostEqual(self.meter.snapshot()["run_instance_estimate_usd"], 2.57 / 6)

    def test_bad_clock_or_guard(self):
        self.verify()
        for value in (-1, True, float("nan"), float("inf")):
            with self.subTest(value), self.assertRaises(ValueError):
                self.meter.check_admission(**{**self.budget, "proposed_usd": value})
        self.now -= 1
        with self.assertRaises(ValueError):
            self.meter.snapshot()

    def test_real_elapsed_clock(self):
        before = monotonic()
        meter = ComputeMeter(approved_instance="ml.c7i.12xlarge")
        meter.set_verified_rate("ml.c7i.12xlarge", 2.57)
        event = meter.snapshot()
        elapsed = event["compute_elapsed_seconds"]
        self.assertTrue(0 <= elapsed <= monotonic() - before)
        self.assertEqual(event["run_instance_estimate_usd"], elapsed * 2.57 / 3600)


if __name__ == "__main__":
    unittest.main()
