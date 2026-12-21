"""Episode 2: Measurement. The same behaviour, checked in Qiskit."""
from qiskit.quantum_info import Statevector

state = Statevector([0.6, 0.8])
state.seed(1)                             # seeded, so runs repeat

# measure() does both steps: it returns the outcome and the collapsed state.
outcome, after = state.measure()
print(outcome, after.data)                # 1 [0.+0.j 1.+0.j]

# sample_counts() runs many shots on fresh copies of the state.
counts = state.sample_counts(1000)
print(counts['0'], counts['1'])           # 363 637
