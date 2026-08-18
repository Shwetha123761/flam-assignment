# flam-assignment
FLAM assignment solution using Python for curve modeling, parameter estimation, and Desmos visualization.

## Project Overview

The objective of this assignment is to use the given `(x, y)` dataset to estimate the parameters of a curve and generate a predicted curve that can be compared with the original data.

## Files

- `assignment.py` – Python implementation of the curve model, parameter estimation, and prediction.
- `xy_data.csv` – Dataset containing the given x and y values.
- `README.md` – Description of the assignment and the approach used.

## Methodology

The solution was developed in the following steps:

1. Loaded the given `x` and `y` data from the CSV file.
2. Defined the curve model using the required mathematical equations.
3. Estimated the required model parameters using the given data.
4. Obtained the final parameter values from the Python implementation.
5. Generated the predicted curve using the estimated parameters.
6. Visualized the predicted curve using Desmos.
7. Compared the predicted curve with the given data to evaluate the fit.

## Curve Model

The parametric curve is represented as:

x(t) = t cos(θ) - A(t) sin(θ) + X

y(t) = 42 + t sin(θ) + A(t) cos(θ)

where:

- `t` is the curve parameter.
- `θ` represents the angle parameter.
- `A(t)` is the amplitude/function used in the curve model.
- `X` represents the x-offset.

## Parameter Estimation

The Python implementation estimates the parameters required for the curve model.

The final estimated parameters obtained during the assignment were:

**-θ = 30°**
**- M = 0.0300**
**- X = 55.00**

The calculated L1 error was approximately:

**27.7482**

## Visualization

The final predicted curve was plotted using the estimated parameters and visualized in Desmos.

The Desmos visualization was used to observe how closely the predicted curve follows the given data.

**Desmos link**
https://www.desmos.com/calculator/dknnvegv8s

