# Episode 5: The Bloch Sphere

Code for the fifth episode of *Quantum Computing, Step by Step*.

## What the episode covers

- Two questions describe a qubit: how often does it read 0 (the chance), and how far is the bottom arrow turned compared with the top one (the dial)
- Two answers make a place on a globe: the chance says how high, the dial says how far round
- 0 sits at the north pole, 1 at the south pole, and every 50/50 state on the equator
- Height = chance of 0 minus chance of 1
- Two lists of amplitudes that differ only by turning both arrows together are the same point, and the same state
- Gates turn the globe: X, Z and H are half turns, S is a quarter turn
- Last episode's three programs (H H, H Z H, H S H) as journeys on the globe

## Files

- `simulator.py`: `bloch(state)`, which returns the point on the globe as three numbers `[x, y, z]` = `[front, side, up]`
- `check_qiskit.py`: asks Qiskit to draw the sphere and saves it as `bloch.png`

## Run it

```
pip install -r ../requirements.txt
python simulator.py
python check_qiskit.py
```

`check_qiskit.py` uses matplotlib (already in the requirements file), because Qiskit needs it to draw the picture.

## Expected output

`simulator.py`

```
[0. 0. 1.]
[1. 0. 0.]
[0. 1. 0.]
[0. 1. 0.]
[-1.  0.  0.]
[ 0. -1.  0.]
[ 0.  0. -1.]
[0.96 0.   0.28]
[0. 0. 1.]
[ 0.  0. -1.]
[ 0. -1.  0.]
```

`check_qiskit.py` prints nothing. It writes `bloch.png`, with the arrow pointing along y.
