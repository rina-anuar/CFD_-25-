import numpy as np
import matplotlib.pyplot as plt

# ---------- Shared problem setup ----------
def f0(x):                      # initial condition
    return x * (np.pi - x)

alpha = 3.0                     # PDE: u_t = 3 u_xx

# choose grid and times
n  = 300
dx = np.pi / n
x  = np.linspace(0.0, np.pi, n+1)

# choose dt (explicit must satisfy 3*dt/dx^2 <= 0.5  ->  dt/dx^2 <= 1/6)
dt = 1e-5
r  = alpha * dt / (dx*dx)
print(f"Explicit CFL r = {r:.6f}  (OK? {r<=0.5})")

time_points  = [0.0, 0.01, 0.05, 0.1]
target_steps = {int(round(t/dt)): t for t in time_points}
Tmax         = max(time_points)
nsteps       = int(round(Tmax/dt))

# ---------- Method 1: SIM (explicit FTCS) ----------
def run_sim_explicit(n, dx, dt, nsteps, target_steps):
    x = np.linspace(0.0, np.pi, n+1)
    u = f0(x).astype(float)
    u_new = np.zeros_like(u)

    snaps = {0.0: u.copy()}
    r = alpha * dt / (dx*dx)

    for step in range(1, nsteps+1):
        # interior update
        for i in range(1, n):
            u_new[i] = u[i] + r * (u[i+1] - 2.0*u[i] + u[i-1])
        # BCs
        u_new[0] = 0.0
        u_new[n] = u_new[n-1]   # Neumann ux=0
        # advance
        u[:] = u_new
        if step in target_steps:
            snaps[target_steps[step]] = u.copy()
    return snaps

# ---------- Method 2: Implicit (Thomas / αβ sweep) ----------
def run_implicit_thomas(n, dx, dt, nsteps, target_steps):
    x = np.linspace(0.0, np.pi, n+1)
    u = f0(x).astype(float)

    m  = n - 1                 # interior unknowns: u[1]..u[n-1]
    A0 = alpha / dx**2

    # build diagonals for interior system
    A = np.full(m, -A0)                # super
    B = np.full(m, 1.0/dt + 2.0*A0)    # main
    C = np.full(m, -A0)                # sub

    # BC structure
    C[0]  = 0.0                        # first row: no sub
    A[-1] = 0.0                        # last row: no super
    B[-1] = 1.0/dt + A0                # last main reduced by A0 (Neumann)

    def sweep_alpha_beta(A,B,C,D):
        m = len(B)
        alpha_ab = np.zeros(m+1)
        beta_ab  = np.zeros(m+1)
        for i in range(m):
            den = B[i] + C[i]*alpha_ab[i]
            alpha_ab[i+1] = -A[i] / den
            beta_ab[i+1]  = (D[i] - C[i]*beta_ab[i]) / den
        # right value and back substitution
        uN = beta_ab[m] / (1.0 - alpha_ab[m])
        u_int = np.empty(m)
        u_next = uN
        for i in range(m-1, -1, -1):
            u_next = u_next*alpha_ab[i+1] + beta_ab[i+1]
            u_int[i] = u_next
        return u_int

    snaps = {0.0: u.copy()}
    for step in range(1, nsteps+1):
        D = u[1:n] / dt
        u_int = sweep_alpha_beta(A,B,C,D)
        u[0]   = 0.0
        u[1:n] = u_int
        u[n]   = u[n-1]             # Neumann
        if step in target_steps:
            snaps[target_steps[step]] = u.copy()
    return snaps

# ---------- Run both and compare ----------
snaps_sim  = run_sim_explicit(n, dx, dt, nsteps, target_steps)
snaps_imp  = run_implicit_thomas(n, dx, dt, nsteps, target_steps)

# Print norms of the difference at each snapshot
print("\nComparison (Implicit − Explicit):")
for t in time_points:
    diff = snaps_imp[t] - snaps_sim[t]
    linf = float(np.max(np.abs(diff)))
    l2   = float(np.sqrt(np.sum(diff**2) * dx))   # discrete L2 with spacing
    print(f"t={t:>6}:  ||·||_inf = {linf:.6e}   ||·||_2 ≈ {l2:.6e}")

# ---------- Plots ----------
plt.figure(figsize=(9,5))
for t in time_points:
    plt.plot(x, snaps_sim[t],  '-',  label=f"SIM t={t:g}")
    plt.plot(x, snaps_imp[t],  '--', label=f"Thomas t={t:g}")
plt.xlabel("x"); plt.ylabel("u(x,t)")
plt.title("Explicit SIM vs Implicit (Thomas)")
plt.legend(ncol=2, fontsize=9)
plt.grid(True, linewidth=0.5)
plt.tight_layout()
plt.show()

plt.figure(figsize=(9,5))
for t in time_points:
    plt.plot(x, snaps_imp[t]-snaps_sim[t], label=f"t={t:g}")
plt.xlabel("x"); plt.ylabel("Implicit − Explicit")
plt.title("Pointwise Difference (Thomas − SIM)")
plt.legend()
plt.grid(True, linewidth=0.5)
plt.tight_layout()
plt.show()


for st in range(1, nsteps+1):
        # interior update
        for i in range(1, n):
            u_n1[i] = u[i] + r*(u[i+1] - 2.0*u[i] + u[i-1])

        # boundary conditions
        u_n1[0] = 0.0       
        u_n1[n] = u_n1[n-1]    

        u[:] = u_n1

        if st in sts:
            s[sts[st]] = u.copy()
    print(sts)

    plt.figure(figsize=(10,6))
    for t in time_points:
        plt.plot(x, s[t], label=f"t = {t:g}")
    plt.xlabel("x"); plt.ylabel("u(x,t)")
    plt.title("Simple iteration methiod")
    plt.legend(); plt.grid(True)
    plt.show()
