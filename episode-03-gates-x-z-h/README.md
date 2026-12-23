# Episode 3: Gates X, Z and H

Code for the third episode of *Quantum Computing, Step by Step*.

## What the episode covers

- Why a quantum computer needs gates: a program is start at 0, apply gates, measure
- Why X alone is not enough: it only flips between 0 and 1, like an ordinary bit
- H (the Hadamard gate): turns a plain 0 into a 50/50 mix, worked row by row
- H on a 1: the same 50/50 mix, but with a minus sign
- H twice: the two halves in the bottom row cancel, and the mix becomes a plain 0 again (interference)
- Z: flips the sign of the bottom slot, which no measurement can see on its own
- H, Z, H: that hidden sign changes the final answer from 0 to 1

## Files

- `simulator.py`: the X, Z and H gates in NumPy
- `check_qiskit.py`: the H, Z, H circuit in Qiskit

## Run it

```
pip install -r ../requirements.txt
python simulator.py
python check_qiskit.py
```

## Expected output

`simulator.py`

```
[0.71 0.71]
[ 0.71 -0.71]
[1. 0.]
[0. 1.]
[0.8 0.6]
[ 0.6 -0.8]
```

`check_qiskit.py`

```
[0.+0.j 1.+0.j]
[1.+0.j 0.+0.j]
```

Note: in a matrix product such as `H @ Z @ H @ ket0` the gate written on the right acts first. A Qiskit circuit is written in time order instead.
