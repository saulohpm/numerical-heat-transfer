import numpy as np
import matplotlib.pyplot as plt

# This is an easter egg. I’m trying to figure out the problem XD
# This is vibe coded XD

L = 1
T = 0.1
k = 1
N = 10
M = 50
dx = L / N
dt = T / M

alpha = k * dt / dx ** 2

# Position
x = np.linspace(0, L, N + 1)

# Initial condition
u0 = np.sin(np.pi * x)

# Boundary conditions
u0[0] = 0
u0[N] = 0

# Partial Difference Equation (Numerical Scheme)

for j in range(M):

    u1 = u0.copy()

    for i in range(1, N):
        u1[i] = u0[i] + alpha * (u0[i + 1] - 2 * u0[i] + u0[i - 1])

    u1[0] = 0
    u1[N] = 0
    u0 = u1.copy()

# Analytical solution
u_exact = np.exp(-k * np.pi**2 * T) * np.sin(np.pi * x)

# Plot solutions
plt.plot(x, u0, 'o-', label='Numerical solution')
plt.plot(x, u_exact, '--', label='Analytical solution')

plt.xlabel('Position (x)')
plt.ylabel('Temperature (u)')
plt.title('1D Heat Equation')
plt.legend()
plt.grid()
plt.show()