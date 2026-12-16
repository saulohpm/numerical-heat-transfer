import numpy as np
import matplotlib.pyplot as plt

# Parameters

L = 1 # Bar length
Nx = 51 # Point numbers
alpha = 1 # Thermal diffusivity
Fo = 0.4 # Forier Number
t_end = 0.1

delta_x = L / (Nx - 1)
delta_t = (Fo * delta_x ** 2) / alpha

# Spatial and temporal discretization

x = np.linspace(0, L, Nx)

n = int(round(t_end / delta_t))
t = np.arange(n + 1) * delta_t

# Initial condition

theta = np.sin(np.pi * x / L)

# Boundary Conditions

theta[0] = 0
theta[-1] = 0