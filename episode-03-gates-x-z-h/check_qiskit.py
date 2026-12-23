"""Episode 3: Gates X, Z and H. The same circuits, checked in Qiskit."""
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

# A circuit is written in time order: H, then Z, then H.
qc = QuantumCircuit(1)
qc.h(0)
qc.z(0)
qc.h(0)
print(Statevector(qc).data.round(2))   # [0.+0.j 1.+0.j]

# Without the Z gate, the two H gates cancel and we are back at ket zero.
qc2 = QuantumCircuit(1)
qc2.h(0)
qc2.h(0)
print(Statevector(qc2).data.round(2))  # [1.+0.j 0.+0.j]
