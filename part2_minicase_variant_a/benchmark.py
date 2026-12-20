import random, time
from emergency_system import PatientRequest, SortedArrayTriageSystem, TriageHeapHashSystem

def run_benchmark() -> None:
    rng = random.Random(42)
    for n in (1000, 10000, 100000):
        fins = [f"AZ{rng.randint(1000000, 9999999)}" for _ in range(max(100, n // 5))]
        reqs = [PatientRequest(rng.choice(fins), rng.randint(1, 10), i, "T") for i in range(n)]
        t0 = time.perf_counter()
        hh = TriageHeapHashSystem()
        for r in reqs: hh.admit_request(r)
        for _ in range(n // 2): hh.treat_next()
        for i in range(n // 2): hh.lookup_fin(fins[i % len(fins)])
        hh_ms = (time.perf_counter() - t0) * 1000
        if n <= 10000:
            t1 = time.perf_counter()
            arr = SortedArrayTriageSystem()
            for r in reqs: arr.admit_request(r)
            for _ in range(n // 2): arr.treat_next()
            for i in range(n // 2): arr.lookup_fin(fins[i % len(fins)])
            arr_s = f"{(time.perf_counter() - t1) * 1000:.2f} ms"
        else:
            arr_s = "SKIP"
        print(f"N={n:<6} | Heap+Hash={hh_ms:.2f} ms | SortedArray={arr_s}")

if __name__ == "__main__":
    run_benchmark()
