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
    s = sin(pi*x/2.0)
    c = cos(pi*x/2.0)
    const_s = (96 - 8*pi**2 - 12*pi**2*x - 4*pi**2*x**2)/pi**4 * s
    const_c = - (32*x + 48)/pi**3 * c
    return const_s + const_c - (20/pi**2)*x + 1 + 48/pi**3

def f(x:float):
    return (x**2+3.0*x+2.0)*sin(pi*x/2.0)

n=1000
dx=1.0/n
xlist = [i*dx for i in range (n+1)]

A, B, C = 1.0/dx**2, -2.0/dx**2, 1.0/dx**2

alphas = np.zeros(n+1)
betas = np.zeros(n+1)

alphas[1] = 0
betas[1] = 1

for i in range(1,n):
    alphas[i+1]=-A/(B+C*alphas[i])
    betas[i+1] = (f(xlist[i]) - C * betas[i]) / (B + C * alphas[i])

u=np.zeros(n+1)
u[n] = betas[n] / (1 - alphas[n])

for i in range(n-1, -1, -1):
    u[i]=u[i+1]*alphas[i+1]+betas[i+1]

u_exact = [analitical(x) for x in xlist]
max_error = np.max(np.abs(u_exact-u))

print(f'Maximal error is {max_error}')

plt.plot(xlist, u_exact, label='Analytical')
plt.plot(xlist, u, label='Numerical')
plt.grid(True)
plt.legend()
plt.xlabel('x')
plt.ylabel('u(x)')
plt.title("Poisson: u''=f(x), u(0)=1, u'(1)=0")
plt.show()