from src.heatequation1D import calculate
import numpy as np

def test_calculate1D():

    # Parameters
    L = 1
    tf = 0.1
    Nx = 25
    alpha = 1

    # Calculate
    T, x, _ = calculate(L, tf, Nx, alpha)
    T_analytical = np.exp(-alpha * (np.pi / L) ** 2 * tf) * np.sin(np.pi * x / L)

    # Test
    assert np.max(np.abs(T[:, -1] - T_analytical)) < 1e-3