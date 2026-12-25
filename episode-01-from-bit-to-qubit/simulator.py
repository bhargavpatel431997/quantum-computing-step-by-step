"""Episode 1: From Bit to Qubit. Our simulator, built by hand in NumPy."""
# Numpy is easy but Qiskit is way more easier you will find out soon.
import numpy as np

# A bit as a vector: the top slot is "how much 0", the bottom slot is "how much 1".
ket0 = np.array([1, 0])

# The NOT gate as a matrix. Quantum people call it X.
X = np.array([[0, 1],
              [1, 0]])

# Apply a gate with matrix multiplication.
print(X @ ket0)        # [0 1]

# A qubit: the slots hold in-between numbers (amplitudes) whose squares add to one.
state = np.array([0.6, 0.8])

# Squaring each amplitude gives the chance of reading 0 and of reading 1.
print(state ** 2)      # [0.36 0.64]

# The same X gate works on any qubit: it swaps the two amplitudes.
print(X @ state)       # [0.8 0.6]
