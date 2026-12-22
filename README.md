# Numerical Heat Transfer

![Python](https://img.shields.io/badge/Python-3.x-blue)
![License](https://img.shields.io/badge/License-MIT-green)
[![Tests](https://img.shields.io/github/actions/workflow/status/saulohpm/numerical-heat-transfer/tests.yml?label=Tests)](https://github.com/saulohpm/numerical-heat-transfer/actions/workflows/tests.yml)

A simple study project that solves the one-dimensional heat equation in Python using the explicit Finite Difference Method (FTCS).

I built it to practice numerical methods and to better understand how heat diffuses along a bar. It is a basic implementation, and suggestions are welcome.

## Simulation

The simulation illustrates one-dimensional heat diffusion along a bar. Heat gradually propagates from the warmer interior toward the colder boundaries.

![One-dimensional heat equation simulation](assets/example_HE1D.gif)

### Simulation Parameters

| Parameter | Value | Description |
|---|---:|---|
| `L` | 1 | Bar length |
| `tf` | 0.1 | Total simulation time |
| `Nx` | 25 | Number of spatial intervals |
| `Nt` | 157 | Number of time steps |
| `alpha` | 1 | Thermal diffusivity |
| `delta_x` | 0.04 | Spatial step size |
| `delta_t` | 0.000637 | Time step size |
| `r` | 0.3981 | Fourier number |

### Initial and Boundary Conditions

**Initial temperature distribution:**

$$
T(x,0) = \sin\left(\frac{\pi x}{L}\right)
$$

**Boundary conditions:**

$$
T(0,t)=0, \qquad T(L,t)=0
$$

### Numerical vs. Analytical Solution

To evaluate the accuracy of the numerical method, the numerical temperature distribution is compared with the analytical solution of the one-dimensional heat equation.

For the initial and boundary conditions defined above, the analytical solution is:

$$
T(x,t) =
\exp\left(-\alpha\left(\frac{\pi}{L}\right)^2t\right)
\sin\left(\frac{\pi x}{L}\right)
$$

The analytical solution is evaluated at the final simulation time, $t=tf$.

The following plot compares the numerical and analytical temperature distributions at the final simulation time.

![Numerical and analytical solution comparison](assets/comparison_HE1D.png)

## Mathematical Model

The one-dimensional heat equation is given by:

$$
\frac{\partial T}{\partial t} = \alpha\frac{\partial^2 T}{\partial x^2}
$$

Where:

- $T$: Temperature.
- $t$: Time.
- $x$: Spatial coordinate.
- $\alpha$: Thermal diffusivity.

The equation is discretized using an explicit Finite Difference Scheme (FTCS: Forward Time, Centered Space):

$$
T_i^{n+1} = T_i^n + r\left(T_{i+1}^n - 2T_i^n + T_{i-1}^n\right)
$$

Where:

$$
r = \frac{\alpha\Delta t}{\Delta x^2}
$$

For numerical stability, we require all $r$ coefficients to be non-negative. So the explicit scheme must satisfy: 

$$
r \geq 0 \quad \text{and} \quad 1-2r \geq 0
\Rightarrow
$$
$$
0 \leq r \leq \frac{1}{2}
$$

## Installation

1) Clone the repository:

```bash
git clone https://github.com/saulohpm/numerical-heat-transfer
```
```bash
cd numerical-heat-transfer
```

2) Install the required dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Usage

Run the simulation:

```bash
python3 main.py
```

or you can try run tests:

```bash
python3 -m pytest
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
├── .github/
│   └── workflows/
│       └── tests.yml
│
├── assets/
│   ├── comparison_HE1D.png
│   └── example_HE1D.gif
│
├── screenshots/
│   └── screenshots.txt
│
├── src/
│   └── heatequation1D.
│
├── tests/
│   └── test_heatequation1D.py
│
├── .gitignore
├── LICENSE
├── main.py
├── README.md
└── requirements.txt
```

## References

- Herman, R. L. (2014). *Numerical Solution of 1D Heat Equation*. University of North Carolina Wilmington.  
  https://people.uncw.edu/hermanr/pde1/NumHeatEqn.pdf

- Younes Lab. (n.d.). *Solving The 1D & 2D Heat Equation Numerically in Python || FDM Simulation - Python Tutorial #4* [Video]. YouTube. https://www.youtube.com/watch?v=CXOrkQs4WYo

## License

This project is distributed under the MIT License. See the [LICENSE](LICENSE) file for details.
