from src.heatequation1D import calculate, plot_animation, plot_temperature_profile
import numpy as np

def main():
    
    # Parameters
    L = 1
    tf = 0.1
    Nx = 25
    alpha = 1

    # Calling Function
    T, x, t = calculate(L, tf, Nx, alpha)

    # Analytical solution
    t0 = tf
    T_analytical = np.exp(-alpha * (np.pi / L) ** 2 * t0) * np.sin(np.pi * x / L)

    #plot_animation(T, t, L, savefig = True)
    plot_temperature_profile(T, x, tf, T_analytical)


if __name__ == "__main__":
    main()