import numpy as np
import matplotlib.pyplot as plt

# Define the initial function f(x)
def f_x(x):
    return x ** 2

# Define the Fourier series approximation function
def fourier_series_approx(x, m=10):
    u_approx = np.zeros_like(x)
    for n in range(1, m + 1):
        alpha_n = ((-1)**(n+1) * (64/((2*n-1)*np.pi)) - 512/((2*n-1)*np.pi)**3)
        u_approx += alpha_n * np.cos((2*n-1) * np.pi * x / 8)  # <-- gives the sum
    return u_approx

# Set up the domain for x: 0 < x < L
x_vals = np.linspace(0, 4, 100)

# Calculate the initial function f(x)
f_vals = f_x(x_vals)

# Fourier approximations with different numbers of terms
approx_5_terms = fourier_series_approx(x_vals, m=5)
approx_10_terms = fourier_series_approx(x_vals, m=10)
approx_20_terms = fourier_series_approx(x_vals, m=20)

# Plot the initial function f(x) and its Fourier approximations
plt.figure(figsize=(10, 6))
plt.plot(x_vals, f_vals, label='Initial Function f(x) = x(1 - x)', color='black', linewidth=2)
plt.plot(x_vals, approx_5_terms, label='Fourier Approximation (5 terms)', linestyle='--')
plt.plot(x_vals, approx_10_terms, label='Fourier Approximation (10 terms)', linestyle='-.')
plt.plot(x_vals, approx_20_terms, label='Fourier Approximation (20 terms)', linestyle=':')
plt.title('Fourier Series Approximation of f(x) = x(1 - x)')
plt.xlabel('$x$')
plt.ylabel('$f(x)$')
plt.legend()
plt.grid(True)
plt.show()

# ------------------------------------------------------
# Visualization of the solution u(x,t) over time using Fourier series
def u_xt(x, t, m=10):
    u = np.zeros_like(x)
    for n in range(1, m + 1):
        alpha_n = (4 * (-1)**(n+1)) / (np.pi**3 * (2*n-1)**3)
        u += alpha_n * np.cos((2*n-1) * np.pi * x / 8) * np.exp(-((2*n-1) * np.pi / 8)**2 * np.pi**2 * t + 9*np.pi*t/64)
    return u

# Define time points for visualization
time_points = [0, 0.01, 0.05, 0.1]

# Plot u(x,t)
plt.figure(figsize=(10, 6))
for t in time_points:
    u_vals = u_xt(x_vals, t, m=10)
    plt.plot(x_vals, u_vals, label=f't={t}')
plt.title('Solution to the Heat Equation $u(x,t)$ with Fourier Series Approximation')
plt.xlabel('$x$')
plt.ylabel('$u(x,t)$')
plt.legend()
plt.grid(True)
plt.show()