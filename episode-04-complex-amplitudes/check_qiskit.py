"""Episode 4: Complex amplitudes. The H, S, H circuit, checked in Qiskit."""
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector

qc = QuantumCircuit(1)
qc.h(0)
qc.s(0)      # bottom slot times i: a quarter turn
qc.h(0)

state = Statevector(qc)
print(state.data.round(2))                # [0.5+0.5j 0.5-0.5j]
print(state.probabilities().round(2))     # [0.5 0.5]
