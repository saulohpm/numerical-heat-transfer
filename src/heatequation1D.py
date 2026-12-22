import numpy as np
import matplotlib.pyplot as plt

def calculate(L: float, tf: float, Nx: int, alpha: float):
    """
    Solve the one-dimensional heat equation using the FTCS method.

    The function discretizes the spatial and temporal domains and
    calculates the temperature distribution over time using the
    explicit Forward Time Central Space (FTCS) finite difference method.

    Parameters
    ----------
    L : float
        Length of the domain [m].
    tf : float
        Final simulation time [s].
    Nx : int
        Number of spatial intervals.
    alpha : float
        Thermal diffusivity of the material [m^2/s].

    Returns
    -------
    T : numpy.ndarray
        Temperature distribution matrix with shape (Nx + 1, Nt + 1).
        Rows represent spatial positions and columns represent time steps.
    x : numpy.ndarray
        Spatial discretization array with Nx + 1 points [m].
    t : numpy.ndarray
        Temporal discretization array with Nt + 1 points [s].
    """

    # Calculate Parameters
    Nt = int(np.ceil(alpha * tf * Nx ** 2 / (0.4 * L ** 2)))
    delta_x = L / Nx
    delta_t = tf / Nt
    r = alpha * delta_t / delta_x ** 2

    # Print Calculated Parameters
    print(f"> Calculated Parameters <")
    
    parameters = {"Nt": Nt, "delta_x": delta_x, "delta_t": delta_t, "r": r}
    for parameter, value in parameters.items():
        print(f"{parameter} = {value:.8f}")

    # Spatial Discretization
    x = np.linspace(0, L, Nx + 1)

    # Temporal Discretization
    t = np.linspace(0, tf, Nt + 1)
        
    # Heat Discretization
    T = np.zeros((Nx + 1, Nt + 1))

    # Initial Conditions
    T[:, 0] = np.sin((np.pi * x) / L)

    # Boundary Conditions
    T[0, :] = 0
    T[Nx, :] = 0

    # Loop
    print(f"\n> Initializing Loop <")
    for n in range(Nt):
        for i in range(1, Nx):

            T[i, n + 1] = T[i, n] + r * (T[i + 1, n] - 2 * T[i, n] + T[i - 1, n])
        
        print(f"t: {t[n + 1]:.3f} s; Average temperature: {T[:, n + 1].mean():.2f} °C")

    return T, x, t


def plot_animation(T, t: np.ndarray, L: float, savefig: bool = True):
    """
    Generate an animation of the one-dimensional temperature distribution.

    The function visualizes the temporal evolution of the temperature
    field using a heatmap generated with Matplotlib. Optionally, each
    animation frame can be saved as an individual PNG image.

    Parameters
    ----------
    T : numpy.ndarray
        Temperature distribution matrix with shape (Nx + 1, Nt + 1).
        Rows represent spatial positions and columns represent time steps.
    t : numpy.ndarray
        Temporal discretization array with Nt + 1 points [s].
    L : float
        Length of the domain [m].
    savefig : bool, optional
        If True, saves each animation frame as a PNG image in the
        'screenshots' directory. Default is True.

    Returns
    -------
    None

    Notes
    -----
    The temperature distribution at each time step is displayed
    using Matplotlib's imshow() function.

    The color scale is fixed between 0 and 1 to allow consistent
    comparison between animation frames.

    If savefig is True, the 'screenshots' directory must exist
    before executing the function.
    """

    print(f"\n> Plotting Animation <")

    Nt = len(t) - 1

    plt.figure(figsize=(12, 4))

    for n in range(Nt):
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
        plt.pause(0.05)

        if savefig == True:
            plt.savefig(f"screenshots/frame_{n + 1:05d}.png", dpi = 150)

    # Plots
    plt.show()

    print(f"Animation Finished")


def plot_temperature_profile(T: np.ndarray, x: np.ndarray, tf: float, T_analytical: np.ndarray = None):
    """
    Plots the temperature distribution along the spatial domain at time tf,
    comparing the numerical and analytical solutions, if available.

    Parameters
    ----------
    T : np.ndarray
        Matrix containing the numerical temperature values over time.
    x : np.ndarray
        Array of spatial positions.
    tf : float
        Final time of the analysis, in seconds.
    T_analytical : np.ndarray, optional
        Array containing the analytical temperature solution along x.
    """

    print(f"\n> Plotting Temperature Profile <")

    plt.figure(figsize=(12, 4))

    plt.plot(x, T[:, -1],color='red', label='Numerical Approx.', linestyle='--')
    if T_analytical is not None:
        plt.plot(x, T_analytical,color='black', label='Analytical Solution', linestyle='-')

    plt.title(f"Temperatures in {tf} s")
    plt.xlabel("x")
    plt.ylabel(f"T(x, {tf})")
    plt.grid(True, alpha=0.75)
    plt.legend()

    plt.show()