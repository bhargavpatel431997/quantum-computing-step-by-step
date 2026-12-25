"""Episode 7: CNOT and entanglement.

One-qubit gates cannot make qubits work together: one qubit has to affect another.
CNOT flips the second qubit (the target) when the first qubit (the control) is 1.
On the four-slot list of a pair, that swaps the bottom two slots: 10 and 11.
H on the first qubit, then CNOT, gives a pair that no two separate qubits can make.
"""
import numpy as np

r = 1 / np.sqrt(2)
H = np.array([[r, r], [r, -r]])
ket0 = np.array([1, 0])
ket1 = np.array([0, 1])


def tensor(a, b):
    """Each amplitude of a, times a full copy of b (Episode 6)."""
    return np.array([x * y for x in a for y in b])


# each row has a single 1, marking which old slot it takes
CNOT = np.array([[1, 0, 0, 0],      # slot 00 keeps its own amplitude
                 [0, 1, 0, 0],      # slot 01 keeps its own amplitude
                 [0, 0, 0, 1],      # slot 10 takes what was in slot 11
                 [0, 0, 1, 0]])     # slot 11 takes what was in slot 10

pair = tensor(H @ ket0, ket0)           # H on the first qubit, then join it to a plain 0
print(np.round(pair, 2))                # [0.71 0.   0.71 0.  ]
bell = CNOT @ pair
print(np.round(bell, 2))                # [0.71 0.   0.   0.71]   the list from the end of Episode 6

rng = np.random.default_rng(1)
shots = rng.choice(4, size=1000, p=abs(bell) ** 2)
print(np.bincount(shots, minlength=4))  # only 00 and 11 ever come up

# CNOT on plain readings: the second bit flips only when the first bit is 1
for a in (ket0, ket1):
    for b in (ket0, ket1):
        print(tensor(a, b), '->', CNOT @ tensor(a, b))

# the example from the episode: 0.8, 0.6 joined to a plain 0
print(tensor(np.array([0.8, 0.6]), ket0), '->', CNOT @ tensor(np.array([0.8, 0.6]), ket0))


def is_separate(state):
    """True if the list can be made from two separate qubits.
    For separate qubits a, b and c, d the slots are ac, ad, bc, bd,
    so slot 00 times slot 11 always equals slot 01 times slot 10."""
    return bool(np.isclose(state[0] * state[3], state[1] * state[2]))


print(is_separate(pair), is_separate(bell))     # True False
