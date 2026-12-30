import src.heatequation2D as twoD
import numpy as np

def main():
    
    # Parameters
    L = 1
    tf = 0.1
    Nx = 25
    Ny = 25
    alpha = 1

    # Calling Function
    T, x, y, t = twoD.calculate(L, tf, Nx, Ny, alpha)

    # Plot
    twoD.plot_animation(T, t, L, savefig = True)


if __name__ == "__main__":
    main()