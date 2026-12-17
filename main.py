from src.heatequation1D import animate_heat_transfer

def main():
    
    # Parameters
    L = 1
    tf = 0.1
    Nx = 25
    alpha = 1

    animate_heat_transfer(L, tf, Nx, alpha)


if __name__ == "__main__":
    main()