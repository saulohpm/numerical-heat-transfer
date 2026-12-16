import numpy as np
import matplotlib.pyplot as plt

# Parameters
L = 20
tf = 10
Nx = 10
Nt = 10
alpha = 1

delta_x = L / Nx
delta_t = tf / Nt
r = alpha * delta_t / delta_x ** 2

# Spacial Discretization
x = np.zeros(Nx + 1)
for i in range(Nx + 1):
    x[i] = i * delta_x

# Temporal Discretization
t = np.zeros(Nt + 1)
for n in range(Nt + 1):
    t[n] = n * delta_t
    
# Heat Discretization

T = np.zeros((Nx + 1, Nt + 1))

# Initial Conditions
T[0, 0] = 100
T[Nx, 0] = 100

# Loop

for n in range(Nt):
    for i in range(1, Nx):

        T[i, n + 1] = T[i, n] + r * (T[i + 1, n] - 2 * T[i, n] + T[i - 1, n])
    
    # Bondary Conditions
    T[0, n + 1] = 100
    T[Nx, n + 1] = 100

    print("t: {:.3f} [s], Avarage temperature: {:2f} Celcius".format(n, np.average(T[:, n + 1])))