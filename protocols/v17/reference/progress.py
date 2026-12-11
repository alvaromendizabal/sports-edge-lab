"""Compact V17 progress lines and a CPU-only demonstration using invented work."""
import argparse
from concurrent.futures import ProcessPoolExecutor, as_completed
from hashlib import sha256
import os
from time import monotonic


def capacity(requested, tokens, ready, cpu, memory_slots, io_slots):
    values = [tokens, ready, cpu, memory_slots, io_slots]
    if requested != "auto":
        values.append(int(requested))
    if any(type(n) is not int or n < 0 for n in values):
        raise ValueError("Nonnegative limits required")
    return min(42, *values)


def progress(stage, step, total, *, new=0, reused=0, failed=0, deferred=0,
             running=0, queued=0, active=0, admitted=0, rate=None, wait="measuring"):
    counters = [new, reused, failed, deferred, running, queued]
    if any(type(n) is not int or n < 0 for n in counters) or sum(counters) != total:
        raise ValueError("Nonexclusive task states or invalid total")
    if not 0 <= active <= admitted <= 42 or active > running:
        raise ValueError("Worker accounting error")
    done = new + reused
    n = 20 * done // total if total else 0
    left = queued + running
    eta = "0s" if not left else (f"{left/rate:.1f}s" if rate and rate > 0 else wait)
    return (f"{stage}  {step}  [{'█'*n}{'·'*(20-n)}] {done}/{total}  "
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
    cpu = len(os.sched_getaffinity(0)) if hasattr(os, "sched_getaffinity") else os.cpu_count() or 1
    n = capacity(cores, 4, 12, cpu, 4, 4)
    if not n:
        raise ValueError("No workers available")
    print(f"Offline example · 12 invented tasks · {n} workers admitted", flush=True)
    start = monotonic()
    with ProcessPoolExecutor(n) as pool:
        jobs = [pool.submit(_example, i) for i in range(12)]
        results = set()
        pids = set()
        for done, task in enumerate(as_completed(jobs), 1):
            pid, value = task.result()
            pids.add(pid)
            results.add(value)
            print(f"01/01  Hash examples  [{'█'*done}{'·'*(12-done)}] {done}/12  "
                  f"{12-done} left  {len(pids)} distinct workers seen  "
                  f"{done/max(monotonic()-start, 1e-6):.1f} tasks/s", flush=True)
    if len(results) != 12:
        raise RuntimeError("Missing demo output")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--cores", default="auto")
    demo(parser.parse_args().cores)
