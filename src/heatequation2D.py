import numpy as np
import matplotlib.pyplot as plt

def calculate(L: float, tf: float, Nx: int, Ny: int, alpha: float):
    """
    Solve the two-dimensional heat equation using the FTCS method.

    The function discretizes the spatial and temporal domains and
    calculates the temperature distribution over time using the
    explicit Forward Time Central Space (FTCS) finite difference method.

    Parameters
    ----------
    L : float
        Length of the square domain in both directions [m].
    tf : float
        Final simulation time [s].
    Nx : int
        Number of spatial intervals in the x direction.
    Ny : int
        Number of spatial intervals in the y direction.
    alpha : float
        Thermal diffusivity of the material [m^2/s].

    Returns
    -------
    T : numpy.ndarray
        Temperature distribution tensor with shape
        (Nx + 1, Ny + 1, Nt + 1).

    x : numpy.ndarray
        Spatial discretization array in the x direction [m].

    y : numpy.ndarray
        Spatial discretization array in the y direction [m].

    t : numpy.ndarray
        Temporal discretization array with Nt + 1 points [s].
    """

    # Calculate Parameters
    delta_x = L / Nx
    delta_y = L / Ny
    Nt = int(np.ceil(alpha * tf * (1 / delta_x ** 2 + 1 / delta_y ** 2) / 0.4))
    delta_t = tf / Nt
    rx = alpha * delta_t / delta_x ** 2
    ry = alpha * delta_t / delta_y ** 2

    # Print Calculated Parameters
    print(f"> Calculated Parameters <")
    parameters = {"Nt": Nt, "delta_x": delta_x, "delta_y": delta_y, "delta_t": delta_t, "rx": rx, "ry": ry}
    for parameter, value in parameters.items():
        print(f"{parameter} = {value:.8f}")

    # Axes x Discretization
    x = np.linspace(0, L, Nx + 1)

    # Axes y Discretization
    y = np.linspace(0, L, Ny + 1)

    # Temporal Discretization
    t = np.linspace(0, tf, Nt + 1)
        
    # Heat Discretization
    T = np.zeros((Nx + 1, Ny + 1, Nt + 1))

    # Initial Conditions
    T[:, :, 0] = np.sin((np.pi * x) / L) * np.sin((np.pi * y) / L)

    # Boundary Conditions
    T[0, :, :]  = 0  # Left boundary (x = 0)
    T[-1, :, :] = 0  # Right boundary (x = Lx)

    T[:, 0, :]  = 0  # Bottom boundary (y = 0)
    T[:, -1, :] = 0  # Top boundary (y = Ly)

    # Loop
    print(f"\n> Initializing Loop <")
    for n in range(Nt):
        for j in range(1, Ny):
            for i in range(1, Nx):

                T[i, j, n + 1] = (
                T[i, j, n] 
                + rx * (T[i + 1, j, n] - 2 * T[i, j, n] + T[i - 1, j, n])
                + ry * (T[i, j + 1, n] - 2 * T[i, j, n] + T[i, j - 1, n])
                )
        
        print(f"t: {t[n + 1]:.3f} s; Average temperature: {T[:, :, n + 1].mean():.2f} °C")

    return T, x, y, t


def plot_animation(T, t: np.ndarray, L: float, savefig: bool = True):
    """
    Generate an animation of the two-dimensional temperature distribution.
    """

    print(f"\n> Plotting Animation <")

    Nt = len(t) - 1

    plt.figure(figsize=(8, 8))

    for n in range(Nt):

        # Plot Config
        plt.clf()                       # Clears the current figure, removing the plot from the previous iteration.

        plt.imshow(
            T[:, :, n + 1].T,           # Selects the transposed matrix T to align the x and y axes.
            extent = [0, L, 0, L],      # Sets the axis limits: x from 0 to L and y from 0 to L.
            origin = 'lower',           # Positions the origin (0,0) at the bottom-left corner
            aspect = 'equal',           # Maintains the same visual scale on the x and y axes.
            cmap = 'jet',
            vmin = 0,
            vmax = np.max(T),
            interpolation = 'bicubic'   # Visually smooths the image using bicubic interpolation.
        )

        plt.colorbar(label='Temperature [°C]')
        plt.xlabel('x')
        plt.ylabel('y')
        plt.title(f'Distribution at t: {t[n + 1]:.2f} [s]')

        plt.pause(0.05)

        if savefig:
            plt.savefig(f"screenshots/frame_{n + 1:05d}.png", dpi=150)

    # Plots
    plt.show()

    print("Animation Finished")