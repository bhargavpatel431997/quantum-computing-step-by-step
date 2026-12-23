"""Episode 5: let Qiskit draw the Bloch sphere for the state after H, then S.

Running this file saves the picture as bloch.png. The arrow points along y:
a quarter of the way round the equator, the same point our own bloch() function finds.
"""
from qiskit import QuantumCircuit
from qiskit.quantum_info import Statevector
from qiskit.visualization import plot_bloch_multivector

qc = QuantumCircuit(1)
qc.h(0)
qc.s(0)

state = Statevector(qc)
plot_bloch_multivector(state).savefig('bloch.png')
