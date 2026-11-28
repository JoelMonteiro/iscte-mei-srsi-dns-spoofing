import math
import random

# 16-bit Transaction ID (TXID) space: 2^16 = 65,536 possible values
TXID_SPACE = 65536


def theoretical_single_query(k: int, n_space: int = TXID_SPACE) -> float:
    """Calculate theoretical collision probability for a single query (Eq. 2)."""
    return (1.0 - (1.0 - 1.0 / n_space) ** k) * 100.0


def theoretical_birthday(k: int, n_space: int = TXID_SPACE) -> float:
    """Calculate theoretical birthday paradox collision probability for n=m=k (Eq. 4)."""
    return (1.0 - math.exp(-(k * k) / n_space)) * 100.0


def simulate_single_query(k_responses: int, trials: int = 5000) -> float:
    """
    Scenario 1 Simulation:
    1 pending client query vs. k concurrent guessed responses.
    """
    hits = 0
    for _ in range(trials):
        target_txid = random.randint(0, TXID_SPACE - 1)
        guessed_txids = random.sample(range(TXID_SPACE), min(k_responses, TXID_SPACE))
        if target_txid in guessed_txids:
            hits += 1
    return (hits / trials) * 100.0


def simulate_birthday_paradox(k: int, trials: int = 5000) -> float:
    """
    Scenario 2 Simulation (Birthday Paradox):
    k simultaneous pending queries vs. k concurrent guessed responses (n = m = k).
    """
    hits = 0
    for _ in range(trials):
        open_queries = set(random.sample(range(TXID_SPACE), min(k, TXID_SPACE)))
        candidate_responses = set(random.sample(range(TXID_SPACE), min(k, TXID_SPACE)))
        # Check if at least one TXID collides between open queries and responses
        if open_queries & candidate_responses:
            hits += 1
    return (hits / trials) * 100.0


if __name__ == "__main__":
    print("=== Scenario 1: Single Pending Query (n = 1, N = 65,536) ===")
    print(f"{'k':>7} | {'Theoretical (%)':>16} | {'Empirical (%)':>14}")
    print("-" * 44)
    for k in [213, 1000, 5000, 10000, 32768]:
        theo = theoretical_single_query(k)
        emp = simulate_single_query(k)
        print(f"{k:7d} | {theo:15.2f}% | {emp:13.2f}%")

    print("\n=== Scenario 2: Birthday Paradox (n = m = k, N = 65,536) ===")
    print(f"{'k':>7} | {'Theoretical (%)':>16} | {'Empirical (%)':>14}")
    print("-" * 44)
    for k in [50, 100, 150, 213, 300, 400]:
        theo = theoretical_birthday(k)
        emp = simulate_birthday_paradox(k)
        print(f"{k:7d} | {theo:15.2f}% | {emp:13.2f}%")