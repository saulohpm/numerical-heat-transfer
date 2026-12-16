# Numerical Heat Transfer

![Python](https://img.shields.io/badge/Python-3.x-blue)
![License](https://img.shields.io/badge/License-MIT-green)

A numerical implementation of the one-dimensional heat equation using Python and the Finite Difference Method (FDM).

This project explores heat diffusion along a one-dimensional homogeneous bar, solving the governing partial differential equation numerically and visualizing the temperature distribution over time.

The implementation is developed from the underlying mathematical formulation, focusing on spatial and temporal discretization, numerical stability, and graphical representation of the results.

## Simulation

The simulation illustrates heat diffusion along a bar with fixed-temperature boundaries. The temperature distribution evolves over time as heat propagates from the boundaries toward the interior.

![One-dimensional heat equation simulation](assets/example_HE1D.gif)

## Mathematical Model

The one-dimensional heat equation is given by:

$$
\frac{\partial T}{\partial t}
=
\alpha\frac{\partial^2 T}{\partial x^2}
$$

Where:

- $T$: Temperature.
- $t$: Time.
- $x$: Spatial coordinate.
- $\alpha$: Thermal diffusivity.

The equation is discretized using an explicit Finite Difference Scheme (FTCS: Forward Time, Centered Space):

$$
T_i^{n+1}
=
T_i^n+
r\left(
T_{i+1}^n-2T_i^n+T_{i-1}^n
\right)
$$

Where:

$$
r=\frac{\alpha\Delta t}{\Delta x^2}
$$

For numerical stability, the explicit scheme must satisfy:

$$
r\leq\frac{1}{2}
$$

## Installation

Clone the repository:

```bash
git clone https://github.com/saulohpm/numerical-heat-transfer
cd numerical-heat-transfer
```

Install the required dependencies:

```bash
pip install r requirements.txt
```

## Usage

Run the simulation:

```bash
python heatequation1D.py
```

The simulation parameters can be adjusted directly in the Python script:

| Parameter | Description |
|---|---|
| `L` | Bar length |
| `tf` | Total simulation time |
| `Nx` | Number of spatial intervals |
| `Nt` | Number of time intervals |
| `alpha` | Thermal diffusivity |

The numerical solution is calculated at each time step, while Matplotlib displays the evolving temperature distribution.

Simulation snapshots can also be saved as PNG files in the `screenshots/` directory for subsequent visualization or video generation.

## Project Structure

```text
numerical-heat-transfer/
│
├── assets/
│   └── example_HE1D.gif
│
├── .gitignore
├── heatequation1D.py
├── LICENSE
├── README.md
└── requeriments.txt
```

## References

- Herman, R. L. (2014). *Numerical Solution of 1D Heat Equation*. University of North Carolina Wilmington.  
  https://people.uncw.edu/hermanr/pde1/NumHeatEqn.pdf

- Younes Lab. (n.d.). *Solving The 1D & 2D Heat Equation Numerically in Python || FDM Simulation - Python Tutorial #4* [Video]. YouTube. https://www.youtube.com/watch?v=CXOrkQs4WYo

## License

This project is distributed under the MIT License. See the [LICENSE](LICENSE) file for details.