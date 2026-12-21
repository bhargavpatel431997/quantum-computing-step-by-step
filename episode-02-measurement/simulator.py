"""Episode 2: Measurement. Adding measure() to our NumPy simulator."""
import numpy as np

rng = np.random.default_rng(1)   # a seeded random number generator, so runs repeat


def measure(state):
    """Read a qubit: pick an outcome, then collapse the state onto it."""
    probs = state ** 2                    # the chance of each outcome
    outcome = rng.choice(2, p=probs)      # step 1: pick 0 or 1 with those chances
    after = np.zeros(2)                   # step 2: the collapsed state
    after[outcome] = 1
    return outcome, after


state = np.array([0.6, 0.8])

# One read gives one bit, and the state collapses.
outcome, after = measure(state)
print(outcome, after)                     # 1 [0. 1.]

# Reading the collapsed state again always agrees with the first read.
print(measure(after)[0])                  # 1

# To see the chances, repeat on fresh copies of the state. Each run is a shot.
shots = [measure(state)[0] for _ in range(1000)]
print(shots.count(0), shots.count(1))     # 363 637

# The sign of an amplitude does not show up in the counts.
minus = np.array([0.6, -0.8])
shots_minus = [measure(minus)[0] for _ in range(1000)]
print(shots_minus.count(0), shots_minus.count(1))
