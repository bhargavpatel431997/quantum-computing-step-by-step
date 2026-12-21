# Episode 2: Measurement

Code for the second episode of *Quantum Computing, Step by Step*.

## What the episode covers

- Reading a qubit twice: the second read always agrees with the first
- Collapse: the read replaces the state with the vector for the outcome it saw
- The measurement rule in two steps: pick an outcome, then collapse
- Why one qubit gives only one bit, and why real machines report counts over many shots
- Why the counts show the squares of the amplitudes but never their sign

## Files

- `simulator.py`: adds `measure()` to the NumPy simulator
- `check_qiskit.py`: the same behaviour with Qiskit's `Statevector`

## Run it

```
pip install -r ../requirements.txt
python simulator.py
python check_qiskit.py
```

## Expected output

Both scripts use a seeded random number generator, so the output repeats.

`simulator.py`

```
1 [0. 1.]
1
363 637
354 646
```

`check_qiskit.py`

```
1 [0.+0.j 1.+0.j]
363 637
```
