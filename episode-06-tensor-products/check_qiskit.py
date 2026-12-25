"""Episode 6: the tensor product of two qubits, checked in Qiskit."""
from qiskit.quantum_info import Statevector

first = Statevector([0.8, 0.6])
second = Statevector([0.5 ** 0.5, 0.5 ** 0.5])

pair = first.tensor(second)
print(pair.data.round(2))
print(pair.probabilities().round(2))
