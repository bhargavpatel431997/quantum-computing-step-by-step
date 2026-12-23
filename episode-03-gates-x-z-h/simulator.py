"""Episode 3: Gates X, Z and H. Three gates for our NumPy simulator."""
import numpy as np

r = 1 / np.sqrt(2)                    # about 0.71

X = np.array([[0, 1], [1, 0]])        # swaps the two amplitudes
Z = np.array([[1, 0], [0, -1]])       # flips the sign of the second amplitude
H = np.array([[r, r], [r, -r]])       # mixes the two amplitudes (Hadamard)

ket0, ket1 = np.array([1, 0]), np.array([0, 1])


def show(state):
    """Print a state rounded to two decimals (the + 0 turns -0. into 0.)."""
    print(np.round(state, 2) + 0)


# H turns a certain 0 into a 50/50 state (ket plus).
show(H @ ket0)                 # [0.71 0.71]

# H on a 1 gives the same chances with a minus sign (ket minus).
show(H @ ket1)                 # [ 0.71 -0.71]

# H twice: the pieces interfere and we are back at ket zero.
# In a matrix product the gate written on the right acts first.
show(H @ H @ ket0)             # [1. 0.]

# H, Z, H: the sign that Z adds flips the final answer to ket one.
show(H @ Z @ H @ ket0)         # [0. 1.]

# X and Z on the state from Episode 1.
state = np.array([0.6, 0.8])
show(X @ state)                # [0.8 0.6]
show(Z @ state)                # [ 0.6 -0.8]
