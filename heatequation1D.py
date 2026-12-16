import numpy as np
import matplotlib.pyplot as plt

# Parameters

L = 1
T = 0.1
k = 1
N = 10
M = 50
dx = L / N
dt = T / M

alpha = k * dt / dx ** 2

# Position

x = []

for i in range(N + 1):
    x[i] = (i - 1) * dx

# Initial Condition

u0 = []
u1 = []

for i in range(N + 1):
    u0[i] = np.sin(np.pi * x[i])

# Partial Difference Equation (Numerical Scheme)

for j in range(M):
    for i in range(2, N):
        u1[i] = u0[i] + alpha * (u0[i + 1] - 2 * u0[i] + u0[i - 1])

    u1[1] = 0
    u1[N + 1] = 0
    u0 = u1

# Plot Solution

plt.plot(x, u1)