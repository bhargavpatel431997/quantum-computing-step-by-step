"""Episode 7: H then CNOT in Qiskit.

Note: Qiskit numbers its qubits from the right, so its lists can come out in a
different order from ours. For this state it makes no difference (Episode 8 sorts it out).
"""
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(2)
qc.h(0)
qc.cx(0, 1)
print(qc.draw())

state = Statevector(qc)
print(state.data.round(2))
print(state.probabilities().round(2))
