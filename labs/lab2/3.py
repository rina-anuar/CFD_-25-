import numpy as np

#∑i a_ii * u_xixi + ∑i<j b_ij*u_xixj=0

def build_A(n):
    A = np.zeros((n,n))

    for i in range(n):
        A[i,i] = float(input(f'coef of u_x{i}x{i}: '))
        for j in range(i+1, n):
            b = float(input(f'coef of u_x{i}x{j}: '))
            A[i,j]=b/2
            A[j,i]=b/2
    return A

def pde_with_more_than_2d(A):
    eigen_values = np.linalg.eigvalsh(A)
    pos_e_v=np.sum(eigen_values>0)
    neg_e_v=np.sum(eigen_values<0)
    zero_e_v=len(eigen_values)-(pos_e_v+neg_e_v)

    if len(eigen_values)==pos_e_v or len(eigen_values)==neg_e_v: return 'Equation type: elliptic'
    elif len(eigen_values)==zero_e_v: return 'Equation type: parabolic'
    else: return 'Equation type: hyperbolic'

n = int(input('dim: '))
print(pde_with_more_than_2d(build_A(n)))