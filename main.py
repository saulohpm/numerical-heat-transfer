from src.heatequation1D import *

def main():
    
    # Parameters
    L = 1
    tf = 0.1
    Nx = 25
    alpha = 1

    # Calling Functions
    T, x, t = calculate_T(L, tf, Nx, alpha)

    #plot_animate_ht(T, t, L, savefig = True)
    plot_graph_ht(T, x, tf)


if __name__ == "__main__":
    main()