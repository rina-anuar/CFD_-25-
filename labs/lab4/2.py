# POISSON'S EQUATION  u''(x) = f(x),  x in (0,1)
# Mixed BCs: u(0)=1,  u'(1)=0
# THOMAS (sweep) ALGORITHM – simplified coefficients A=1, B=-2, C=1

import numpy as np
import matplotlib.pyplot as plt

pi = np.pi

# --- Analytical solution -----------------------------------------------------
# u(x) = [ (96-8π^2 - 12π^2 x - 4π^2 x^2)/π^4 ] sin(πx/2)
#        - (32x+48)/π^3 * cos(πx/2)  - (20/π^2)x  + 1 + 48/π^3
def analytical(x: float):
    s = np.sin(pi*x/2.0)
    c = np.cos(pi*x/2.0)
    term_s = (96 - 8*pi**2 - 12*pi**2*x - 4*pi**2*x**2)/pi**4 * s
    term_c = - (32*x + 48)/pi**3 * c
    return term_s + term_c - (20/pi**2)*x + 1 + 48/pi**3

# --- Source term f(x) --------------------------------------------------------
def f(x: float):
    return (x**2 + 3*x + 2) * np.sin(pi*x/2.0)

# --- Grid setup --------------------------------------------------------------
n  = 200                   # number of subintervals (you can change)
h  = 1.0 / n               # step size
x  = np.linspace(0.0, 1.0, n+1)

# Coefficients (simplified)
A, B, C = 1.0/h**2, -2.0/h**2, 1.0/h**2

# --- Forward sweep for alphas/betas -----------------------------------------
alpha = np.zeros(n+1)
beta  = np.zeros(n+1)

# Left boundary u(0)=1 -> α1 = 0, β1 = 1
alpha[1] = 0.0
beta[1]  = 1.0

for i in range(1, n):  # interior nodes i = 1..n-1
    denom = (B + C*alpha[i])  # here B=-2, C=1
    alpha[i+1] = -A / denom                 # = 1 / (2 - α_i)
    beta[i+1]  = ( f(x[i]) - C*beta[i] ) / denom  # = (h^2 f(x_i) + β_i)/(2 - α_i)

# --- Right boundary u'(1)=0 -> u_N = β_N / (1 - α_N) ------------------------
u = np.zeros(n+1)
u[n] = beta[n] / (1.0 - alpha[n])

# --- Back substitution -------------------------------------------------------
for i in range(n-1, -1, -1):
    u[i] = alpha[i] * u[i+1] + beta[i]

# --- Compare with analytical solution ---------------------------------------
u_exact = analytical(x)
max_error = np.max(np.abs(u_exact - u))
print("Maximal error is", max_error)

# --- Plot --------------------------------------------------------------------
plt.plot(x, u_exact, label="Analytical")
plt.plot(x, u, label="Numerical")
plt.grid(True)
plt.legend()
plt.xlabel("x")
plt.ylabel("u(x)")
plt.title("Poisson 1D: u''=f(x),  u(0)=1,  u'(1)=0")
plt.show()
