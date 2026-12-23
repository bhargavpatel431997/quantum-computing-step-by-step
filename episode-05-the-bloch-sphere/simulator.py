"""Episode 5: The Bloch sphere.

Two questions describe a qubit:
  the chance  (how often does it read 0?)
  the dial    (how far is the bottom arrow turned, compared with the top?)
Two answers make a place on a globe. bloch() finds that place.
"""
import numpy as np

r = 1 / np.sqrt(2)
X = np.array([[0, 1], [1, 0]])
Z = np.array([[1, 0], [0, -1]])
H = np.array([[r, r], [r, -r]])
S = np.array([[1, 0], [0, 1j]])
ket0 = np.array([1, 0])


def bloch(state):
    a, b = state
    height = abs(a) ** 2 - abs(b) ** 2          # chance of 0 minus chance of 1
    turn = np.angle(b) - np.angle(a)            # the dial: bottom arrow compared with the top
    wide = np.sqrt(1 - height ** 2)             # how wide the globe is at that height
    return np.round([wide * np.cos(turn),
                     wide * np.sin(turn),
                     height], 2) + 0


# where the states we know sit: [x, y, z] = [front, side, up]
print(bloch(ket0))                    # [0. 0. 1.]   north pole
print(bloch(H @ ket0))                # [1. 0. 0.]   front of the equator
print(bloch(S @ H @ ket0))            # [0. 1. 0.]   a quarter of the way round
print(bloch(1j * S @ H @ ket0))       # [0. 1. 0.]   turning both arrows together changes nothing

# the rest of the equator, and the south pole
print(bloch(Z @ H @ ket0))            # [-1. 0. 0.]  back
print(bloch(S @ Z @ H @ ket0))        # [0. -1. 0.]  three quarters round
print(bloch(X @ ket0))                # [0. 0. -1.]  south pole

# the state 0.8, 0.6 from Episode 1: a little above the equator
print(bloch(np.array([0.8, 0.6])))    # [0.96 0.   0.28]

# last episode's programs, as journeys on the globe
print(bloch(H @ H @ ket0))            # [0. 0. 1.]   back at the north pole: reads 0
print(bloch(H @ Z @ H @ ket0))        # [0. 0. -1.]  south pole: reads 1
print(bloch(H @ S @ H @ ket0))        # [0. -1. 0.]  still on the equator: 50 / 50
