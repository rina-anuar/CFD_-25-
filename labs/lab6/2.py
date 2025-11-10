import numpy as np
import matplotlib.pyplot as plt

# --- grid / params ---
L = np.pi
N = 300
dx = L / N
x  = np.linspace(0.0, L, N+1)

dt = 5e-4
T  = 0.1
nsteps = int(T/dt)
alpha_phys = 3.0

# initial condition
u = (np.arange(N+1)*dx)*(L - np.arange(N+1)*dx)

# --- build tridiagonal for interior (i=1..N-1) ---
m   = N - 1
A0  = alpha_phys / dx**2

A = np.full(m, -A0)                # super-diagonal (length m)
B = np.full(m, 1.0/dt + 2.0*A0)    # main (length m)
C = np.full(m, -A0)                # sub-diagonal (length m)

C[0]   = 0.0                       # no sub-diagonal in first row
A[-1]  = 0.0                       # no super-diagonal in last row (Neumann)
B[-1]  = 1.0/dt + A0               # last main diag modified by Neumann

def sweep_ab(A, B, C, D):
    """α/β sweep (forward) + back substitution. A,B,C,D are length m."""
    m = len(B)
    alpha = np.zeros(m+1)  # α_1=0 at left Dirichlet -> alpha[0]=0
    beta  = np.zeros(m+1)  # β_1=0 -> beta[0]=0
    # forward
    for i in range(m):
        den = B[i] + C[i]*alpha[i]
        alpha[i+1] = -A[i] / den
        beta[i+1]  = (D[i] - C[i]*beta[i]) / den
    # right boundary value and backward
    uN = beta[m] / (1.0 - alpha[m])
    u_int = np.empty(m)
    u_next = uN
    for i in range(m-1, -1, -1):
        u_next = u_next*alpha[i+1] + beta[i+1]
        u_int[i] = u_next
    return u_int

# --- time loop ---
snap_times = [0.0, 0.01, 0.05, 0.1]
snaps = {0.0: u.copy()}

for step in range(1, nsteps+1):
    D = u[1:N] / dt           # length m (RHS)
    u_int = sweep_ab(A, B, C, D)
    u[0]   = 0.0              # Dirichlet at x=0
    u[1:N] = u_int            # interior
    u[N]   = u[N-1]           # Neumann at x=π

    t = step*dt
    snaps[round(t,12)] = u.copy()

# --- plot ---
plt.figure(figsize=(8,5))
for st in snap_times:
    plt.plot(x, snaps[st], label=f"t = {st:g}")
plt.xlabel("x"); plt.ylabel("u(x,t)")
plt.title("Sweep (α/β): u_t = 3 u_xx,  u(0,t)=0,  u_x(π,t)=0")
plt.legend(); plt.grid(True, which="both", linewidth=0.5)
plt.show()
