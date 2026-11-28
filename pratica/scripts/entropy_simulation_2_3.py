#!/usr/bin/env python3
import math
import random


def run_mc_trial(space_size: int, k: int, trials: int) -> float:
    if k >= space_size:
        return 100.0
    successes = 0
    for _ in range(trials):
        targets = set(random.sample(range(space_size), k))
        guesses = set(random.sample(range(space_size), k))
        if targets.intersection(guesses):
            successes += 1
    return (successes / trials) * 100


def compare_with_bits(
    k_values: list[int], trials: int = 500, rtt_window: float = 0.150
) -> None:
    b2, b3 = 16, 32
    n2, n3 = 2**b2, 2**b3

    header = (
        f"{'k':>7} | {'Min pps':>8} | "
        f"{f'Scen 2 ({b2}b, N={n2:,}) Theo/Emp':>28} | "
        f"{f'Scen 3 ({b3}b, N={n3:,}) Theo/Emp':>33}"
    )
    print(header)
    print("-" * len(header))

    for k in k_values:
        min_pps = k / rtt_window
        theo_s2 = (1 - math.exp(-(k**2) / n2)) * 100
        emp_s2 = run_mc_trial(n2, k, trials)

        theo_s3 = (1 - math.exp(-(k**2) / n3)) * 100
        emp_s3 = run_mc_trial(n3, k, trials)

        s2_str = f"{theo_s2:6.2f}% / {emp_s2:6.2f}%"
        s3_str = f"{theo_s3:8.4f}% / {emp_s3:6.2f}%"
        print(f"{k:>7,} | {min_pps:>8,.0f} | {s2_str:>28} | {s3_str:>33}")


if __name__ == "__main__":
    k_list = [50, 100, 213, 400, 1000, 5000, 15000, 30000, 54562, 80000, 100000]
    compare_with_bits(k_values=k_list, trials=500)