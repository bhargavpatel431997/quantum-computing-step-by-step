# Episode 6: Tensor Products

Code for the sixth episode of *Quantum Computing, Step by Step*.

## What the episode covers

- Why the tensor product is needed: every algorithm uses more than one qubit, and a program works on one state, so two qubits must be joined into one list
- Why two lists side by side are not enough: measuring a pair gives one of four readings, and we need the chance of each
- Two ordinary bits have four possible readings, so the pair gets a list with four slots
- Two qubits: an amplitude in every slot, one each for the readings 00, 01, 10 and 11
- For two separate qubits, chances multiply, so amplitudes multiply
- Filling the four slots row by row: 0.8, 0.6 with 0.71, 0.71 gives 0.57, 0.57, 0.42, 0.42
- The recipe has a name, the tensor product: each amplitude of the first qubit, times a full copy of the second
- Measuring a pair: each shot reads two bits
- Every new qubit doubles the list: 30 qubits already need 16 GB to simulate
- A list of four amplitudes that no two separate qubits can make (the subject of Episode 7)

## Files

- `simulator.py`: our own `tensor(a, b)`, the chances of the pair, 1000 measurements, and how the list grows
- `check_qiskit.py`: the same tensor product with Qiskit's `Statevector.tensor`

## Run it

```
pip install -r ../requirements.txt
python simulator.py
python check_qiskit.py
```

## Expected output

`simulator.py`

```
[0.57 0.57 0.42 0.42]
[0.32 0.32 0.18 0.18]
True
[327 310 172 191]
[0 1 0 0]
[0.5 0.5 0.5 0.5]
2 4 8
10 1024 1.52587890625e-05 GB
30 1073741824 16.0 GB
50 1125899906842624 16777216.0 GB
[0.5 0.  0.  0.5] 1.0
```

`check_qiskit.py`

```
[0.57+0.j 0.57+0.j 0.42+0.j 0.42+0.j]
[0.32 0.32 0.18 0.18]
```

The four slots are always in the order 00, 01, 10, 11, and the first qubit is the bit written on the left.
