#19 var
# POISSON'S EQUATION  u''(x) = f(x)
# Mixed BCs: u(0)=1,  u'(1)=0
# THOMAS (SWEEP) ALGORITHM

import numpy as np
import matplotlib.pyplot as plt

pi = np.pi
sin = np.sin
cos = np.cos

def analitical(x: float):
    return sin(pi*x/2.0)*(96.0/pi**4 - 4.0/pi**2*(x**2+3.0*x+2.0))+cos(pi*x/2.0)*(-16.0/pi**3*(2.0*x+3.0))

def f(x:float):
    return (x**2+3.0*x+2.0)*sin(pi*x/2.0)

n=200
dx=1/n
xlist = [i*dx for i in range(n+1)]

A, B, C = 1.0/dx**2, -2.0/dx**2, 1.0/dx**2

alphas = np.zeros(n+1)
betas = np.zeros(n+1)

# CORRECTED: Proper implementation of u(0) = 1 boundary condition
# For i=0: u(0) = 1 is directly applied
# For i=1: the equation is A*u0 + B*u1 + C*u2 = f(x1)
# But u0 = 1, so: B*u1 + C*u2 = f(x1) - A*1
# This gives: u1 = alpha[2]*u2 + beta[2]
# So we start the recurrence from i=1

# Initialize for i=1
alphas[1] = -C / B  # From: B*u1 + C*u2 = f(x1) - A*1
betas[1] = (f(xlist[1]) - A*1) / B

for i in range(1, n):
    alphas[i+1] = -A / (B + C * alphas[i])
    betas[i+1] = (f(xlist[i]) - C * betas[i]) / (B + C * alphas[i])

# CORRECTED: Right boundary u'(1)=0 using ghost node method
# For Neumann BC u'(1)=0, we use: (u_{n+1} - u_{n-1})/(2h) = 0 => u_{n+1} = u_{n-1}
# The equation at i=n: A*u_{n-1} + B*u_n + C*u_{n+1} = f(x_n)
# Substitute u_{n+1} = u_{n-1}: A*u_{n-1} + B*u_n + C*u_{n-1} = f(x_n)
# => (A+C)*u_{n-1} + B*u_n = f(x_n)
# But u_{n-1} = alpha[n]*u_n + beta[n]
# => (A+C)*(alpha[n]*u_n + beta[n]) + B*u_n = f(x_n)
# => u_n = (f(x_n) - (A+C)*beta[n]) / (B + (A+C)*alpha[n])

u = np.zeros(n+1)
# Apply u(0) = 1 boundary condition
u[0] = 1.0

# Right boundary condition u'(1)=0
u[n] = (f(xlist[n]) - (A + C) * betas[n]) / (B + (A + C) * alphas[n])

# Back substitution
for i in range(n-1, 0, -1):
    u[i] = alphas[i] * u[i+1] + betas[i]

u_exact = [analitical(x) for x in xlist]
max_error = np.max(np.abs(u_exact - u))

print(f'Maximal error is {max_error}')
print(f'u(0) = {u[0]} (should be 1.0)')

plt.plot(xlist, u_exact, label='Analytical')
plt.plot(xlist, u, 'o', markersize=2, label='Numerical')
plt.grid(True)
plt.legend()
plt.xlabel('x')
plt.ylabel('u(x)')
plt.title("Poisson: u''=f(x), u(0)=1, u'(1)=0")
plt.show()