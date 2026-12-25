"""Episode 6: Tensor products.

Two qubits have four slots: one amplitude for each of the readings 00, 01, 10, 11.
For two separate qubits, chances multiply, so amplitudes multiply.
tensor() builds the four amplitudes of the pair from the two amplitudes of each qubit.
"""
import numpy as np

r = 1 / np.sqrt(2)
H = np.array([[r, r], [r, -r]])
ket0 = np.array([1, 0])
ket1 = np.array([0, 1])


def tensor(a, b):
    """Each amplitude of a, times a full copy of b."""
    return np.array([x * y for x in a for y in b])


first = np.array([0.8, 0.6])
second = H @ ket0                       # the mix: 0.71, 0.71
pair = tensor(first, second)
print(np.round(pair, 2))                # [0.57 0.57 0.42 0.42]   slots 00, 01, 10, 11
print(np.round(abs(pair) ** 2, 2))      # [0.32 0.32 0.18 0.18]   the four chances
print(np.allclose(pair, np.kron(first, second)))   # True: NumPy calls the same recipe kron

# measure the pair 1000 times: each shot reads two bits (0 = 00, 1 = 01, 2 = 10, 3 = 11)
rng = np.random.default_rng(1)
shots = rng.choice(4, size=1000, p=abs(pair) ** 2)
print(np.bincount(shots))               # how often each reading came up

# states we know
print(tensor(ket0, ket1))                             # [0 1 0 0]   the two bits 01
print(np.round(tensor(H @ ket0, H @ ket0), 2))        # [0.5 0.5 0.5 0.5]   all four readings, 25% each

# every new qubit doubles the list
three = tensor(pair, H @ ket0)
print(len(first), len(pair), len(three))              # 2 4 8
for n in (10, 30, 50):
    print(n, 2 ** n, 2 ** n * 16 / 2 ** 30, 'GB')     # amplitudes, and memory at 16 bytes each

# a legal list that no two separate qubits multiply out to (next episode)
mystery = np.array([r, 0, 0, r])
print(np.round(abs(mystery) ** 2, 2), np.round(np.sum(abs(mystery) ** 2), 2))   # [0.5 0.  0.  0.5] 1.0
