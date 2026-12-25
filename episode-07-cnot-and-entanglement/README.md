# Episode 7: CNOT and Entanglement

Code for the seventh episode of *Quantum Computing, Step by Step*.

## What the episode covers

- Why a new gate is needed: one-qubit gates leave two qubits as two separate machines, so one qubit has to be able to affect another
- On ordinary bits: flip the second bit (the target) only if the first bit (the control) is 1. That is a controlled NOT, or CNOT
- On the four-slot list of a pair, CNOT swaps the bottom two slots (10 and 11)
- How CNOT is drawn in a circuit: a dot on the control, a circle with a plus on the target
- H on the first qubit, then CNOT, turns 00 into the list 0.71, 0, 0, 0.71
- Measuring it: only 00 and 11 come up. Each qubit alone is a coin flip, but the two always agree
- A slot-by-slot check that no two separate qubits multiply out to that list. That is entanglement
- When CNOT entangles: only when the control is a mix

## Files

- `simulator.py`: the CNOT matrix, building the entangled pair, 1000 measurements, and `is_separate()`
- `check_qiskit.py`: the same circuit in Qiskit, with the circuit drawn as text

## Run it

```
pip install -r ../requirements.txt
python simulator.py
python check_qiskit.py
```

## Expected output

`simulator.py`

```
[0.71 0.   0.71 0.  ]
[0.71 0.   0.   0.71]
[507   0   0 493]
[1 0 0 0] -> [1 0 0 0]
[0 1 0 0] -> [0 1 0 0]
[0 0 1 0] -> [0 0 0 1]
[0 0 0 1] -> [0 0 1 0]
[0.8 0.  0.6 0. ] -> [0.8 0.  0.  0.6]
True False
```

`check_qiskit.py`

```
     ┌───┐     
q_0: ┤ H ├──■──
     └───┘┌─┴─┐
q_1: ─────┤ X ├
          └───┘
[0.71+0.j 0.  +0.j 0.  +0.j 0.71+0.j]
[0.5 0.  0.  0.5]
```

## A note on qubit order

In this course the first qubit is the bit written on the left, so the slots are 00, 01, 10, 11 with the first qubit first. Qiskit numbers its qubits from the right (qubit 0 is the rightmost bit), so its lists can come out in a different order from ours. For the state in this episode the two orders give the same list. Episode 8 deals with this properly.
