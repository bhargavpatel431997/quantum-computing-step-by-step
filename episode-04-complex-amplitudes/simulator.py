"""Episode 4: Complex amplitudes. A phase gate for our NumPy simulator."""
import numpy as np

r = 1 / np.sqrt(2)                    # about 0.71

H = np.array([[r, r], [r, -r]])       # makes a mix, and undoes one
Z = np.array([[1, 0], [0, -1]])       # bottom slot times -1: a half turn
S = np.array([[1, 0], [0, 1j]])       # bottom slot times i: a quarter turn (1j is Python's i)

ket0 = np.array([1, 0])

# i times i is -1, so two S gates make one Z.
print(np.allclose(S @ S, Z))              # True

# The tiny program from Episode 3, with S in the middle instead of Z.
state = H @ S @ H @ ket0
print(np.round(state, 2))                 # [0.5+0.5j 0.5-0.5j]

# The chance of each outcome is the LENGTH of its amplitude, squared.
# This replaces state ** 2 from the earlier episodes.
print(np.round(abs(state) ** 2, 2))       # [0.5 0.5]


def phase_gate(turn):
    """Turn the bottom amplitude by a fraction of a full turn (0.25 is S, 0.5 is Z)."""
    return np.array([[1, 0], [0, np.exp(2j * np.pi * turn)]])


# The dial: the further the turn, the more often we read 1.
for turn in (0, 0.125, 0.25, 0.375, 0.5):
    probs = abs(H @ phase_gate(turn) @ H @ ket0) ** 2
    print(turn, np.round(probs, 2))


def measure(state, rng=np.random.default_rng(1)):
    """measure() from Episode 2, now using the squared length."""
    probs = abs(state) ** 2
    outcome = rng.choice(2, p=probs)
    after = np.zeros(2)
    after[outcome] = 1
    return outcome, after


shots = [measure(state)[0] for _ in range(1000)]
print(shots.count(0), shots.count(1))
