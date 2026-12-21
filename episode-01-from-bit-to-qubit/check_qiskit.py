"""Episode 1: From Bit to Qubit. The same result, checked in Qiskit."""
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(1)   # one qubit, which Qiskit starts in ket zero
qc.x(0)                  # the X gate (NOT)

# The +0.j means Qiskit stores amplitudes as complex numbers (Episode 4).
print(Statevector(qc).data)   # [0.+0.j 1.+0.j]
