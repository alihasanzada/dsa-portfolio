"""Eyni giriş və əməliyyatlar; 3 təkrarın medianı, millisaniyə."""
import csv
import platform
import random
from pathlib import Path
from statistics import median
from time import perf_counter

from emergency_system import PatientRequest, SortedArrayTriageSystem, TriageHeapHashSystem

HERE = Path(__file__).resolve().parent
SIZES = (1000, 10000, 100000)
LOOKUPS = 200
REPEATS = 3


def measure(cls, requests, queries):
    system = cls()
    t0 = perf_counter()
    for req in requests:
        system.admit_request(req)
    t1 = perf_counter()
    treated = [system.treat_next() for _ in range(len(requests) // 2)]
    t2 = perf_counter()
    histories = [system.lookup_fin(fin) for fin in queries]
    t3 = perf_counter()
    return [(b - a) * 1000 for a, b in ((t0, t1), (t1, t2), (t2, t3), (t0, t3))], treated, histories


def draw_chart(rows):
    # Hər N üçün ayrıca xətti miqyas; dəqiq ms etiketləri göstərilir.
    svg = ['<svg xmlns="http://www.w3.org/2000/svg" width="780" height="475" viewBox="0 0 780 475">',
           '<rect width="780" height="475" fill="white"/>',
           '<g font-family="sans-serif" fill="#162333">',
           '<text x="26" y="34" font-size="22" font-weight="bold">Ümumi icra müddəti (ms)</text>',
           '<text x="26" y="58" font-size="13">3 təkrarın medianı · hər N üçün ayrıca xətti miqyas</text>',
           '<rect x="26" y="76" width="15" height="15" fill="#087c82"/>',
           '<text x="48" y=" 89" font-size="13">Heap + Hash</text>',
           '<rect x="200" y="76" width="15" height="15" fill="#d97b32"/>',
           '<text x="222" y="89" font-size="13">Sorted Array</text>']
    for i, n in enumerate(SIZES):
        pair = [row for row in rows if row["n"] == n]
        max_ms = max(row["total_ms"] for row in pair)
        y = 128 + i * 112
        svg.append(f'<text x="26" y="{y}" font-size="16" font-weight="bold">N = {n:,}</text>')
        for j, row in enumerate(pair):
            yy = y + 12 + j * 28
            width = 530 * row["total_ms"] / max_ms
            color = "#087c82" if row["system"] == "Heap + Hash" else "#d97b32"
            svg.append(f'<rect x="26" y="{yy}" width="{width:.2f}" height="20" rx="3" fill="{color}"/>')
            svg.append(f'<text x="{36+width:.2f}" y="{yy+15}" font-size="13">{row["total_ms"]:.2f} ms</text>')
    svg.append('</g></svg>')
    (HERE / "benchmark.svg").write_text("\n".join(svg), encoding="utf-8")


def run_benchmark():
    rows = []
    for n in SIZES:
        rng = random.Random(42 + n)
        fins = [f"AZ{i:07d}" for i in range(max(1, n // 5))]
        requests = [PatientRequest(rng.choice(fins), rng.randint(1, 10), i, "T")
                    for i in range(n)]
        queries = [rng.choice(fins) if i % 2 == 0 else f"MISS{i}" for i in range(LOOKUPS)]
        samples = {"Heap + Hash": [], "Sorted Array": []}
        systems = {"Heap + Hash": TriageHeapHashSystem, "Sorted Array": SortedArrayTriageSystem}
        for repeat in range(REPEATS):
            order = list(systems)
            if repeat % 2:
                order.reverse()
            results = {}
            for name in order:
                times, treated, histories = measure(systems[name], requests, queries)
                samples[name].append(times)
                results[name] = (treated, histories)
            assert results["Heap + Hash"] == results["Sorted Array"]
        for name in systems:
            ms = [median(s[i] for s in samples[name]) for i in range(4)]
            row = dict(zip(("admit_ms", "treat_ms", "lookup_ms", "total_ms"), ms))
            row.update(n=n, system=name)
            rows.append(row)
            print(n, name, " ".join(f"{x:.2f} ms" for x in ms), flush=True)
    with (HERE / "benchmark.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["n", "system", "admit_ms", "treat_ms", "lookup_ms", "total_ms"], lineterminator="\n")
        writer.writeheader()
        for row in rows:
            writer.writerow({k: f"{v:.6f}" if isinstance(v, float) else v for k, v in row.items()})
    draw_chart(rows)
    print("Python", platform.python_version(), "|", platform.platform(), "|", platform.machine())


if __name__ == "__main__":
    run_benchmark()
