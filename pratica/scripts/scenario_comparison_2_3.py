import random


def simulate_collision(
    bit_space: int, k_packets: int, n_queries: int, trials: int = 1000
) -> float:
    """Simulates the Birthday Paradox collision probability for a given entropy space.

    Args:
        bit_space: Number of entropy bits (e.g., 16 for TXID only, 32 for TXID +
          Source Port).
        k_packets: Number of forged/guessed packets sent within the race
          window.
        n_queries: Number of concurrent identical queries pending on the
          resolver.
        trials: Number of Monte Carlo iterations to run.

    Returns:
        Empirical collision success rate as a percentage.
    """
    total_space = 2**bit_space
    successes = 0

    for _ in range(trials):
        # Set of expected (TXID, Source Port) tuples awaiting an authoritative response
        targets = set(random.sample(range(total_space), n_queries))

        # Set of guessed (TXID, Source Port) tuples generated during the RTT window
        guesses = set(random.sample(range(total_space), k_packets))

        # Check if at least one guessed tuple matches a pending query
        if targets.intersection(guesses):
            successes += 1

    return (successes / trials) * 100


if __name__ == "__main__":
    # Scenario 2: 16-bit entropy (fixed source port), k=213 packets, n=213 concurrent queries
    p_scenario_2 = simulate_collision(
        bit_space=16, k_packets=213, n_queries=213
    )

    # Scenario 3: 32-bit entropy (16-bit TXID + 16-bit RFC 5452 randomized source port)
    p_scenario_3 = simulate_collision(
        bit_space=32, k_packets=213, n_queries=213
    )

    print(f"Scenario 2 (16-bit space): {p_scenario_2:.2f}% collision rate")
    print(f"Scenario 3 (32-bit space): {p_scenario_3:.4f}% collision rate")