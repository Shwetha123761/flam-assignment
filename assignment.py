import numpy as np
import pandas as pd
import matplotlib.pyplot as plt


# ============================================================
# 1. LOAD THE CSV FILE
# ============================================================

df = pd.read_csv("xy_data.csv")

print("Shape:", df.shape)

print("\nColumns:")
print(df.columns)

print("\nFirst 5 rows:")
print(df.head())

print("\nMissing values:")
print(df.isnull().sum())


# ============================================================
# 2. EXTRACT x AND y DATA
# ============================================================

x_data = df["x"].to_numpy()
y_data = df["y"].to_numpy()


# ============================================================
# 3. PLOT THE ORIGINAL CSV DATA
# ============================================================

plt.figure(figsize=(9, 5))

plt.scatter(
    x_data,
    y_data,
    s=5
)

plt.xlabel("x")
plt.ylabel("y")
plt.title("Observed Points from xy_data.csv")
plt.grid(True)

plt.show()


# ============================================================
# 4. SORT CSV POINTS
# ============================================================

# The CSV rows are not in curve order.
# Sort by x so that the points follow the visible curve.

df_sorted = df.sort_values("x")

x_expected = df_sorted["x"].to_numpy()
y_expected = df_sorted["y"].to_numpy()


# ============================================================
# 5. DEFINE THE PARAMETRIC CURVE
# ============================================================

def curve(t, theta, M, X):

    # theta is given in degrees in the assignment.
    # NumPy requires radians for sin() and cos().
    theta_rad = np.radians(theta)

    # A(t) = exp(M|t|) * sin(0.3t)
    A = (
        np.exp(M * np.abs(t))
        * np.sin(0.3 * t)
    )

    # Given x equation
    x = (
        t * np.cos(theta_rad)
        - A * np.sin(theta_rad)
        + X
    )

    # Given y equation
    y = (
        42
        + t * np.sin(theta_rad)
        + A * np.cos(theta_rad)
    )

    return x, y


# ============================================================
# 6. UNIFORM ARC-LENGTH RESAMPLING
# ============================================================

def uniform_arc_length(x, y, n_samples=1000):

    # Difference between consecutive points
    dx = np.diff(x)
    dy = np.diff(y)

    # Euclidean distance between consecutive points
    distances = np.sqrt(
        dx**2 + dy**2
    )

    # Cumulative distance along the curve
    cumulative_distance = np.concatenate(
        ([0], np.cumsum(distances))
    )

    # Uniform positions along the curve
    uniform_distance = np.linspace(
        0,
        cumulative_distance[-1],
        n_samples
    )

    # Interpolate x and y
    x_uniform = np.interp(
        uniform_distance,
        cumulative_distance,
        x
    )

    y_uniform = np.interp(
        uniform_distance,
        cumulative_distance,
        y
    )

    return x_uniform, y_uniform


# ============================================================
# 7. UNIFORMLY SAMPLE THE EXPECTED CSV CURVE
# ============================================================

x_expected_uniform, y_expected_uniform = uniform_arc_length(
    x_expected,
    y_expected,
    n_samples=1000
)


# ============================================================
# 8. GENERATE t VALUES
# ============================================================

# Assignment:
# 6 < t < 60
#
# We use many evenly spaced values for the model curve.

t = np.linspace(
    6,
    60,
    1500
)


# ============================================================
# 9. FINAL PARAMETERS
# ============================================================

theta_final = 30.0
M_final = 0.030
X_final = 55.00


# ============================================================
# 10. GENERATE FINAL PREDICTED CURVE
# ============================================================

x_pred, y_pred = curve(
    t,
    theta_final,
    M_final,
    X_final
)


# ============================================================
# 11. UNIFORMLY SAMPLE FINAL PREDICTED CURVE
# ============================================================

x_pred_uniform, y_pred_uniform = uniform_arc_length(
    x_pred,
    y_pred,
    n_samples=1000
)


# ============================================================
# 12. CALCULATE FINAL L1 ERROR
# ============================================================

x_error = np.abs(
    x_expected_uniform - x_pred_uniform
)

y_error = np.abs(
    y_expected_uniform - y_pred_uniform
)

l1_error = np.sum(
    x_error + y_error
)


print("\n================================")
print("FINAL PARAMETERS")
print("================================")

print(f"Theta = {theta_final:.2f} degrees")
print(f"M     = {M_final:.4f}")
print(f"X     = {X_final:.2f}")
print(f"L1 Error = {l1_error:.4f}")


# ============================================================
# 13. EXPECTED VS FINAL PREDICTED CURVE
# ============================================================

plt.figure(figsize=(9, 5))

plt.plot(
    x_expected_uniform,
    y_expected_uniform,
    label="Expected CSV curve"
)

plt.plot(
    x_pred_uniform,
    y_pred_uniform,
    label="Final predicted curve"
)

plt.xlabel("x")
plt.ylabel("y")
plt.title("Expected Curve vs Final Predicted Curve")

plt.legend()
plt.grid(True)

plt.show()


# ============================================================
# 14. POINT-WISE L1 ERROR
# ============================================================

point_error = x_error + y_error

plt.figure(figsize=(9, 5))

plt.plot(point_error)

plt.xlabel("Sample number")
plt.ylabel("L1 point error")
plt.title("Point-wise L1 Error")

plt.grid(True)

plt.show()