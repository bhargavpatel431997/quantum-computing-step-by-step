# Episode 1: From Bit to Qubit

Code for the first episode of *Quantum Computing, Step by Step*.

Watch the episode: https://youtu.be/bIXgo4jPFwI

## What the episode covers

- A bit written as a vector, and the NOT gate written as a matrix
- What happens when the two slots hold in-between numbers such as 0.6 and 0.8
- Reading a qubit: you get a plain 0 or 1, and the square of each number is its chance
- The one rule every state obeys: the squares add up to one
- Why an amplitude can be negative, and what the ket bracket means

## Files

- `simulator.py`: the simulator built by hand in NumPy
- `check_qiskit.py`: the same circuit in Qiskit

## Run it

```
pip install -r ../requirements.txt
python simulator.py
python check_qiskit.py
```

## Expected output

`simulator.py`

```
[0 1]
[0.36 0.64]
[0.8 0.6]
```

`check_qiskit.py`

```
[0.+0.j 1.+0.j]
```
