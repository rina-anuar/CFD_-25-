import numpy as np
import matplotlib.pyplot as plt

def f(x):
    return np.pi**2 - x**2

def fourier_s_aprox(x, m):
    u_aprox = np.zeros_like(x, dtype=float)
    for n in range(1,m+1):
        a_n = (32/np.pi)*((-1)**(n-1))/(2*n-1)**3
        u_aprox += a_n * np.cos((2*n - 1)*x/2) 
    return u_aprox

x_v = np.linspace(0, np.pi, 100)

f_v = f(x_v)

fs_5 = fourier_s_aprox(x_v, 5)
fs_10 = fourier_s_aprox(x_v, 10)
fs_20 = fourier_s_aprox(x_v, 20)

plt.figure(figsize=(10, 6))
plt.plot(x_v, f_v, label = r'Initial function $\pi^2 - x^2 $', color='blue')
plt.plot(x_v, fs_5, label = 'Fourier approximation m=5', color = 'red', linestyle='--')
plt.plot(x_v,fs_10, label='Fourier approximation m=10', color='green',linestyle=':')
plt.plot(x_v,fs_20, label='Fourier approximation m=20', color='brown', linestyle='-.')
plt.grid(True)
plt.legend()
plt.xlabel('x')
plt.ylabel('y')
plt.show()


def u_xt(x,t,m=10):
    u = np.zeros_like(x, dtype=float)
    for n in range(1,m+1):
        a_n = (32/np.pi)*((-1)**(n-1))/(2*n-1)**3
        u += a_n * np.cos((2*n - 1)*x/2)*np.exp(-(2*n-1)**2*7*t/4)
    return u

time_points = [0, 0.01, 0.05, 0.1]
plt.figure(figsize=(10,6))
for t in time_points:
    u_val=u_xt(x_v,t,m=10)
    plt.plot(x_v,u_val,label=f't={t}')
plt.title('Solution to the Heat Equation $u(x,t)$ with Fourier Series Approximation')
plt.xlabel('x')
plt.ylabel('u(x,t)')
plt.legend()
plt.grid(True)
plt.show()

'''Conclusion: The Fourier series '''