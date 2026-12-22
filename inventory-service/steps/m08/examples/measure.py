"""Send 200 requests to one local path and print the latency: python measure.py /slow"""
import statistics
import sys
import time

import httpx2

path = sys.argv[1] if len(sys.argv) > 1 else "/"
with httpx2.Client(base_url="http://127.0.0.1:8000", trust_env=False) as client:
    client.get(path).raise_for_status()  # The first request also prepares the connection.
    times = []
    for _ in range(200):
        start = time.perf_counter()
        client.get(path).raise_for_status()
        times.append((time.perf_counter() - start) * 1000)
cuts = statistics.quantiles(times, n=100)
print(f"{path}: median {cuts[49]:.1f} ms, p95 {cuts[94]:.1f} ms, maximum {max(times):.1f} ms")
