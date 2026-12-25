# Quantum Computing, Step by Step

Code for the video course *Quantum Computing, Step by Step*, a 24-episode series for computer science students.
(Any questions please reach out to b.patel.physics@gmail.com)

If you can write Python, know your logic gates, and can multiply a matrix by a vector, you have everything you need. No physics required.

Every episode works the same way: one idea, one small worked example, then code. We grow our own simulator from scratch in NumPy and check every result in Qiskit.

Start here: [Course overview video](https://youtu.be/L3V7xtggQFA)

## Setup

```
pip install -r requirements.txt
```

## Episodes

Each episode has its own folder. Folders are added as episodes are released.

### Part 1: One qubit

- 1. From bit to qubit: [video](https://youtu.be/bIXgo4jPFwI), [code](episode-01-from-bit-to-qubit)
- 2. Measurement: [code](episode-02-measurement)
- 3. Gates: X, Z and H: [code](episode-03-gates-x-z-h)
- 4. Complex amplitudes: [code](episode-04-complex-amplitudes)
- 5. The Bloch sphere: [code](episode-05-the-bloch-sphere)

### Part 2: Many qubits

- 6. Tensor products: [code](episode-06-tensor-products)
- 7. CNOT and entanglement: [code](episode-07-cnot-and-entanglement)
- 8. A simulator for n qubits
- 9. Reversible logic
- 10. Teleportation

### Part 3: First algorithms

- 11. Phase kickback
- 12. Deutsch-Jozsa
- 13. Bernstein-Vazirani
- 14. Grover's search: the idea
- 15. Grover's search: build it

### Part 4: Fourier and Shor

- 16. The quantum Fourier transform
- 17. Phase estimation
- 18. Period finding
- 19. Shor's algorithm

### Part 5: Real machines

- 20. Noise
- 21. Error correction
- 22. The surface code
- 23. Gate cost and compilation
- 24. Where the field is now
