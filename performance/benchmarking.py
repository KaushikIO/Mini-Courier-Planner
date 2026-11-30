"""Repeatable runtime benchmarks for sorting and integrated planning stages."""
import csv, random, sys
from pathlib import Path
from time import perf_counter
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))
from algorithms.sorting import merge_sort, insertion_sort
from algorithms.knapsack import knapsack


def run_benchmarks():
    rng = random.Random(42)
    rows = []
    for n in (50, 100, 250, 500, 1000, 2000):
        data = [{"parcel_id": f"P{i}", "priority": rng.randint(1, 5), "deadline": rng.randint(1, 100),
                 "weight": rng.randint(1, 10), "value": rng.randint(10, 500)} for i in range(n)]
        for name, fn in (("Merge Sort", merge_sort), ("Insertion Sort", insertion_sort)):
            start = perf_counter(); fn(data); elapsed = perf_counter() - start
            rows.append({"dataset_size": n, "algorithm": name, "runtime_ms": round(elapsed * 1000, 6)})
        sample = data[:min(n, 100)]
        start = perf_counter(); knapsack(sample, 100); elapsed = perf_counter() - start
        rows.append({"dataset_size": len(sample), "algorithm": "Knapsack DP (capacity 100)", "runtime_ms": round(elapsed * 1000, 6)})
    out = ROOT / "results" / "runtime_results.csv"
    out.parent.mkdir(exist_ok=True)
    with out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=["dataset_size", "algorithm", "runtime_ms"]); writer.writeheader(); writer.writerows(rows)
    print(f"Saved measured benchmark data: {out}")
    try:
        import matplotlib.pyplot as plt
        for algorithm in ("Merge Sort", "Insertion Sort"):
            subset = [r for r in rows if r["algorithm"] == algorithm]
            plt.plot([r["dataset_size"] for r in subset], [r["runtime_ms"] for r in subset], marker="o", label=algorithm)
        plt.xlabel("Number of parcels"); plt.ylabel("Runtime (milliseconds)")
        plt.title("Sorting Algorithm Runtime Comparison"); plt.grid(True, alpha=.3); plt.legend(); plt.tight_layout()
        plt.savefig(ROOT / "results" / "sorting_runtime_comparison.png", dpi=180); plt.close()
        subset = [r for r in rows if r["algorithm"].startswith("Knapsack")]
        plt.bar([str(r["dataset_size"]) for r in subset], [r["runtime_ms"] for r in subset])
        plt.xlabel("Number of parcels"); plt.ylabel("Runtime (milliseconds)")
        plt.title("Knapsack DP Runtime (capacity 100)"); plt.tight_layout()
        plt.savefig(ROOT / "results" / "knapsack_runtime.png", dpi=180); plt.close()
        print("Saved runtime charts in results/ (actual measurements from this run).")
    except ImportError:
        print("Matplotlib not installed; CSV was saved. Install with: pip install matplotlib")

if __name__ == "__main__": run_benchmarks()
