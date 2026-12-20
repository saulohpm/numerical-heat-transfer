from src.heatequation1D import *

def main():
    
    # Parameters
    L = 1
    tf = 0.1
    Nx = 25
    alpha = 1

    # Calling Functions
    T, x, t = calculate_T(L, tf, Nx, alpha)

    # Analytical solution
    t0 = tf
    T_analytical = np.exp(-alpha * (np.pi / L)** 2 * t0) * np.sin(np.pi * x / L)

    #plot_animate_ht(T, t, L, savefig = True)
    plot_graph_ht(T, x, tf, T_analytical)


if __name__ == "__main__":
    main()