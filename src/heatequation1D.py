import numpy as np
import matplotlib.pyplot as plt

def animate_heat_transfer(L: float, tf: float, Nx: int, alpha: float, savefig: bool = True):

    # Calculate Parameters
    Nt = int(np.ceil(alpha * tf * Nx ** 2 / (0.4 * L ** 2)))
    delta_x = L / Nx
    delta_t = tf / Nt
    r = alpha * delta_t / delta_x ** 2

    parameters = {"Nt": Nt, "delta_x": delta_x, "delta_t": delta_t, "r": r}

    print(f"> Calculed Parameters <")
    for parameter, value in parameters.items():
        print(f"{parameter} = {value:.2f}")

    # Spatial Discretization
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
    for i in range(Nx):
        T[i, 0] = np.sin((np.pi * x[i]) / L)

    # Boundary Conditions
    T[0, :] = 0
    T[Nx, :] = 0

    # Plot Figure
    plt.figure(figsize=(12, 4))

    # Loop
    print(f"\n> Initializing Loop <")
    for n in range(Nt):
        for i in range(1, Nx):

            T[i, n + 1] = T[i, n] + r * (T[i + 1, n] - 2 * T[i, n] + T[i - 1, n])
        
        print(f"t: {t[n + 1]:.3f} s; Average temperature: {T[:, n + 1].mean():.2f} °C")

        # Plot Config
        plt.clf()

        plt.imshow(
            np.tile(T[:, n + 1], (10, 1)),
            extent = [0, L, 0, 1],
            aspect = 'auto',
            cmap = 'jet',
            vmin = 0, # Min Temperature
            vmax = 1, # Max Temperature
            interpolation = 'bicubic'
        )

        plt.colorbar(label = 'Temperature [°C]')
        plt.title(f'Temperature Distribution at t = {t[n + 1]:.2f} s')
        plt.pause(0.005)

        if savefig == True:
            plt.savefig(f"screenshots/frame_{n + 1:05d}.png", dpi = 150)

    # Plot
    plt.show()