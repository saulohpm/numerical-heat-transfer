# Numerical Heat Transfer

![Python](https://img.shields.io/badge/Python-3.x-blue)
![License](https://img.shields.io/badge/License-MIT-green)
[![Tests](https://img.shields.io/github/actions/workflow/status/saulohpm/numerical-heat-transfer/tests.yml?label=Tests)](https://github.com/saulohpm/numerical-heat-transfer/actions/workflows/tests.yml)

A study project that solves one-dimensional and two-dimensional heat equations in Python using the explicit Finite Difference Method (FTCS).

The project was developed to practice numerical methods and understand heat diffusion through numerical simulations.

## 1D Heat Equation

### Simulation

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
T(x,0)=\sin\left(\frac{\pi x}{L}\right)
$$

**Boundary conditions:**

$$
T(0,t)=0,\qquad T(L,t)=0
$$

### Mathematical Model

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

The equation is discretized using the explicit Finite Difference Scheme (FTCS: Forward Time, Centered Space):

$$
T_i^{n+1}=T_i^n+r(T_{i+1}^n-2T_i^n+T_{i-1}^n)
$$

Where:

$$
r=\frac{\alpha\Delta t}{\Delta x^2}
$$

For numerical stability, the explicit scheme must satisfy:

$$
0\leq r\leq\frac{1}{2}
$$

### Numerical vs. Analytical Solution

To evaluate the accuracy of the numerical method, the numerical temperature distribution is compared with the analytical solution of the one-dimensional heat equation.

For the initial and boundary conditions defined above, the analytical solution is:

$$
T(x,t)=
\exp\left(-\alpha\left(\frac{\pi}{L}\right)^2t\right)
\sin\left(\frac{\pi x}{L}\right)
$$

The analytical solution is evaluated at the final simulation time, $t=tf$.

![Numerical and analytical solution comparison](assets/comparison_HE1D.png)

## 2D Heat Equation

### Simulation

The two-dimensional simulation illustrates heat diffusion across a square plate. The temperature distribution evolves over time as heat dissipates toward the boundaries.

![Two-dimensional heat equation simulation](assets/example_HE2D.gif)

### Mathematical Model

The two-dimensional heat equation is given by:

$$
\frac{\partial T}{\partial t}
=
\alpha\left(
\frac{\partial^2 T}{\partial x^2}
+
\frac{\partial^2 T}{\partial y^2}
\right)
$$

Where:

- $T$: Temperature.
- $t$: Time.
- $x,y$: Spatial coordinates.
- $\alpha$: Thermal diffusivity.

### Initial and Boundary Conditions

The initial temperature distribution is:

$$
T(x,y,0)=
\sin\left(\frac{\pi x}{L}\right)
\sin\left(\frac{\pi y}{L}\right)
$$

Homogeneous Dirichlet boundary conditions are applied:

$$
T(0,y,t)=T(L,y,t)=0
$$

$$
T(x,0,t)=T(x,L,t)=0
$$

So, the equation is discretized using the explicit FTCS scheme:

$$
\begin{aligned}
T_{i,j}^{n+1}=T_{i,j}^{n}
&+r_x(T_{i+1,j}^{n}-2T_{i,j}^{n}+T_{i-1,j}^{n})\\
&+r_y(T_{i,j+1}^{n}-2T_{i,j}^{n}+T_{i,j-1}^{n})
\end{aligned}
$$

The Fourier coefficients are:

$$
r_x=\frac{\alpha\Delta t}{\Delta x^2},
\qquad
r_y=\frac{\alpha\Delta t}{\Delta y^2}
$$

For numerical stability, the explicit scheme must satisfy:

$$
r_x+r_y\leq\frac{1}{2}
$$

### Simulation Parameters

**Input parameters:**

| Parameter | Description |
|---|---|
| `L` | Plate length in both directions [m] |
| `tf` | Total simulation time [s] |
| `Nx` | Number of spatial intervals in x |
| `Ny` | Number of spatial intervals in y |
| `alpha` | Thermal diffusivity [m²/s] |

**Calculated parameters:**

The spatial steps are calculated as:

$$
\Delta x=\frac{L}{N_x},
\qquad
\Delta y=\frac{L}{N_y}
$$

The number of time intervals is determined using a stability factor of 0.4:

$$
N_t=
\left\lceil
\frac{\alpha t_f
\left(\frac{1}{\Delta x^2}+\frac{1}{\Delta y^2}\right)}
{0.4}
\right\rceil
$$

The time step is:

$$
\Delta t=\frac{t_f}{N_t}
$$

The Fourier coefficients are then calculated as:

$$
r_x=\frac{\alpha\Delta t}{\Delta x^2},
\qquad
r_y=\frac{\alpha\Delta t}{\Delta y^2}
$$

The stability factor ensures that $r_x+r_y\leq0.4$, satisfying the FTCS stability condition.

### Example

For $L=1$, $t_f=0.1$, $N_x=N_y=25$, and $\alpha=1$:

| Parameter | Value |
|---|---:|
| `L` | 1 m |
| `tf` | 0.1 s |
| `Nx` | 25 |
| `Ny` | 25 |
| `alpha` | 1 m²/s |
| `delta_x` | 0.04 m |
| `delta_y` | 0.04 m |
| `Nt` | 313 |
| `delta_t` | 0.00031949 s |
| `rx` | 0.19968 |
| `ry` | 0.19968 |
| `rx + ry` | 0.39936 |

### Analytical Solution

For the initial and boundary conditions defined above, the analytical solution is:

$$
T(x,y,t)=
\exp\left(-2\alpha\frac{\pi^2}{L^2}t\right)
\sin\left(\frac{\pi x}{L}\right)
\sin\left(\frac{\pi y}{L}\right)
$$

This solution can be used to validate the numerical results.

## Installation

1. Clone the repository:

```bash
git clone https://github.com/saulohpm/numerical-heat-transfer
```
```bash
cd numerical-heat-transfer
```

2. Install the required dependencies:

```bash
python3 -m pip install -r requirements.txt
```

## Usage

Run the simulation:

```bash
python3 main.py
```

To run the tests:

```bash
python3 -m pytest
```

The simulation parameters can be adjusted directly in the Python script.

The numerical solution is calculated at each time step, while Matplotlib displays the evolving temperature distribution. Simulation snapshots can also be saved as PNG files in the `screenshots/` directory for subsequent visualization or video generation.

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
│   ├── example_HE1D.gif
│   └── example_HE2D.gif
│
├── screenshots/
│   └── screenshots.txt
│
├── src/
│   ├── heatequation1D.py
│   └── heatequation2D.py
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

- Younes Lab. (n.d.). *Solving The 1D & 2D Heat Equation Numerically in Python || FDM Simulation - Python Tutorial #4* [Video]. YouTube.  
  https://www.youtube.com/watch?v=CXOrkQs4WYo

## License

This project is distributed under the MIT License. See the [LICENSE](LICENSE) file for details.