# Episode 4: Complex Amplitudes

Code for the fourth episode of *Quantum Computing, Step by Step*.

## What the episode covers

- Why a sign is only a switch (always 0 or always 1), and why a program needs a dial
- Flipping a sign is the same as multiplying by -1, and a multiplication can be done in two smaller steps
- The request: a gate that is half of Z, which needs a number whose square is -1
- Multiplying by -1 is a half turn, so the number we need is a quarter turn: i
- An amplitude as an arrow with a length and a direction, written like 0.5 + 0.5i
- The chance of an outcome is the length of its amplitude, squared
- The S gate: two S gates make one Z
- H, S, H gives 50/50: the half step gives the halfway answer
- Phase: the direction of an amplitude, a dial that interference turns into chances

## Files

- `simulator.py`: the S gate, the squared-length rule, a general phase gate, and `measure()` updated for complex amplitudes
- `check_qiskit.py`: the H, S, H circuit in Qiskit

## Run it

```
pip install -r ../requirements.txt
python simulator.py
python check_qiskit.py
```

## Expected output

`simulator.py`

```
True
[0.5+0.5j 0.5-0.5j]
[0.5 0.5]
0 [1. 0.]
0.125 [0.85 0.15]
0.25 [0.5 0.5]
0.375 [0.15 0.85]
0.5 [0. 1.]
507 493
```

`check_qiskit.py`

```
[0.5+0.5j 0.5-0.5j]
[0.5 0.5]
```

Note: Python writes i as `j`, so `1j` is i and `0.5+0.5j` means 0.5 right and 0.5 up.
