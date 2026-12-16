"""Compact V18 progress lines and a CPU-only demonstration using invented work."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from datetime import datetime, timezone
from hashlib import sha256
from math import fsum, isfinite
import os
from time import monotonic

from janus import POLICY

EXECUTION = POLICY["execution"]
SHARED = EXECUTION["absolute_shared_max"]
SOLO_BY_INSTANCE = EXECUTION["qualified_solo_max_by_instance"]
COORDINATION = EXECUTION["coordination_vcpus"]
INSTANCE = EXECUTION["preferred_instance"]
HOURLY_USD = EXECUTION["example_rates_by_instance"][INSTANCE]
GUARD_USD = EXECUTION["max_compute_cost_usd"]


def capacity(requested, tokens, ready, cpu, memory_slots, io_slots, *,
             instance=None, qualified=False, solo=False, occupied=0,
             waiting=0, native_threads=1, max_workers=max(SOLO_BY_INSTANCE.values())):
    """Recompute after admission or a safe drain. This cannot acquire a lease.

    tokens is the coordinator's available thread grant to this job. cpu is
    the effective host quota before job affinity. occupied and waiting cover
    other users of the shared pool. Apply those to the global ceiling only.
    """
    limits = [tokens, ready, cpu, memory_slots, io_slots, occupied, waiting,
              native_threads, max_workers]
    if isinstance(requested, str) and requested.isdecimal():
        requested = int(requested)
    if requested != "auto":
        limits.append(requested)
    if any(type(n) is not int or n < 0 for n in limits) or not native_threads:
        raise ValueError("Nonnegative limits and positive thread count required")
    if type(qualified) is not bool or type(solo) is not bool:
        raise ValueError("Explicit qualification and solo flags required")
    host_cap = SOLO_BY_INSTANCE.get(instance,0)
    exclusive = (qualified and solo and host_cap and cpu == host_cap + COORDINATION
                 and not occupied and not waiting)
    ceiling = host_cap if exclusive else max(0, SHARED - occupied - waiting)
    slots = min(tokens, cpu, ceiling) // native_threads
    return min(slots, ready, memory_slots, io_slots, max_workers,
               max_workers if requested == "auto" else requested)


def _amount(n):
    if type(n) not in (int, float) or not isfinite(n) or n < 0:
        raise ValueError("Finite nonnegative amount required")
    return n


class ComputeMeter:
    """One invocation, including startup and recovery. No billing or lease API.

    Construct at entry. The caller authenticates the running app and current
    price before supplying the verified rate. Keep the persistent ledger and
    stricter production stops outside this display helper.
    """
    def __init__(self, *, clock=monotonic, prior_reserved_usd=0, approved_instance=INSTANCE,
                 approved_hourly_usd=None):
        self._clock = clock
        self._start = self._last = _amount(clock())
        self._utc = datetime.now(timezone.utc).isoformat()
        self._prior = _amount(prior_reserved_usd)
        if approved_instance not in SOLO_BY_INSTANCE:
            raise ValueError("Unsupported worker host")
        self.approved_instance = approved_instance
        if approved_hourly_usd is None:
            approved_hourly_usd = EXECUTION["example_rates_by_instance"][approved_instance]
        if not _amount(approved_hourly_usd):
            raise ValueError("Positive hourly rate required")
        self._approved_rate = approved_hourly_usd
        self._hourly = None

    def set_verified_rate(self, instance, hourly_usd):
        self._hourly = None
        if instance != self.approved_instance or _amount(hourly_usd) != self._approved_rate:
            raise ValueError("Instance or rate outside approved scope")
        self._hourly = hourly_usd

    @property
    def worker_ceiling(self):
        return SOLO_BY_INSTANCE[self.approved_instance] if self._hourly is not None else SHARED

    def snapshot(self):
        now = _amount(self._clock())
        if now < self._last:
            raise ValueError("Monotonic clock moved backwards")
        self._last = now
        elapsed = now - self._start
        estimate = None if self._hourly is None else elapsed * self._hourly / 3600
        return dict(start_utc=self._utc, as_of_utc=datetime.now(timezone.utc).isoformat(),
                    instance=self.approved_instance, compute_elapsed_seconds=elapsed,
                    verified_hourly_usd=self._hourly,
                    run_instance_estimate_usd=estimate, guard_limit_usd=GUARD_USD,
                    guard_prior_reserved_usd=self._prior)

    def check_admission(self, *, current_bound_usd, proposed_usd, closeout_usd):
        """Check disjoint guard amounts supplied by the existing ledger."""
        event = self.snapshot()
        estimate = event["run_instance_estimate_usd"]
        if estimate is None:
            raise RuntimeError("Rate pending")
        bound = fsum((self._prior, max(_amount(current_bound_usd), estimate),
                      _amount(proposed_usd), _amount(closeout_usd)))
        if bound >= GUARD_USD:
            raise RuntimeError("Safety guard exhausted")
        return {**event, "guard_bound_not_bill_usd": bound}

    def line(self):
        event = self.snapshot()
        minutes, seconds = divmod(int(event["compute_elapsed_seconds"]), 60)
        hours, minutes = divmod(minutes, 60)
        amount = event["run_instance_estimate_usd"]
        quote = ("rate pending" if amount is None else
                 f"${amount:.2f} at ${self._hourly}/h")
        return (f"Estimated compute {quote} · Elapsed {hours:02}:{minutes:02}:{seconds:02}"
                f" · Safety guard ${GUARD_USD}")


def progress(stage, step, total, *, new=0, reused=0, failed=0, deferred=0,
             running=0, queued=0, active=0, admitted=0, rate=None, wait="measuring",
             grant=SHARED, meter=None):
    counters = [new, reused, failed, deferred, running, queued]
    if type(total) is not int or any(type(n) is not int or n < 0 for n in counters) or sum(counters) != total:
        raise ValueError("Nonexclusive task states or invalid total")
    ceiling = meter.worker_ceiling if meter is not None else SHARED
    if (any(type(n) is not int for n in (active, admitted, grant))
            or not 0 <= active <= admitted <= grant <= ceiling or active > running):
        raise ValueError("Worker accounting error")
    done = new + reused
    n = 20 * done // total if total else 0
    left = queued + running
    eta = "0s" if not left else (f"{left/rate:.1f}s" if rate and rate > 0 else wait)
    # Older callers can still format counters before pricing is available.
    prefix = meter.line() if meter is not None else f"Estimated compute rate pending · Safety guard ${GUARD_USD}"
    return (f"{prefix}  {stage}  {step}  [{'█'*n}{'·'*(20-n)}] {done}/{total}  "
            f"{new} new + {reused} reused  {failed} failed  {deferred} deferred  "
            f"{left} left ({running} running, {queued} queued)  "
            f"{active}/{admitted} active  ETA {eta}")


def _example(i):
    # Fixed, independent work to confirm distinct live worker processes.
    value = str(i).encode()
    for _ in range(50000):
        value = sha256(value).digest()
    return os.getpid(), value.hex()


def demo(cores):
    meter = ComputeMeter()
    meter.set_verified_rate(INSTANCE, HOURLY_USD)  # Synthetic example only.
    cpu = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count() or 1
    n = capacity(cores, 4, 12, cpu, 4, 4)
    if not n:
        raise ValueError("No workers available")
    print(f"Offline example · {meter.line()} · 12 invented tasks · {n} workers admitted", flush=True)
    start = monotonic()
    with ProcessPoolExecutor(n) as pool:
        jobs = [pool.submit(_example, i) for i in range(12)]
        results = set()
        pids = set()
        for done, task in enumerate(as_completed(jobs), 1):
            pid, value = task.result()
            pids.add(pid)
            results.add(value)
            print(f"Offline example · {meter.line()} · 01/01  Hash examples  [{'█'*done}{'·'*(12-done)}] {done}/12  "
                  f"{12-done} left  {len(pids)} distinct workers seen  "
                  f"{done/max(monotonic()-start, 1e-6):.1f} tasks/s", flush=True)
    if len(results) != 12:
        raise RuntimeError("Missing demo output")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cores", default="auto")
    demo(parser.parse_args().cores)
