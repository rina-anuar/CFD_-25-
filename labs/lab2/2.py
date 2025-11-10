import re, numpy as np
def need_var(exp, var):
    if not isinstance(exp, str):
        return False
    return re.search(rf'\b{var}\b', exp) is not None

def pde_with_2v(A, B, C,x=None, y=None):
    A=A(x,y) if callable(A) else A
    B=B(x,y) if callable(B) else B
    C=C(x,y) if callable(C) else C

    ans = B**2-4*A*C
    if ans>0: return 'Hyperbolic'
    if ans<0: return 'Elliptic'
    return 'Parabolic'
def pde_with_2v_output():
    print('PDE form: A(x,y) u_xx + B(x,y) u_xy + C(x,y) u_yy = 0')
    print('Pls choose one of this types: 1.With constant variables, 2.Form f(x,y)u_xx+g(x,y)+h(x,y)yu_yy=0, ' \
    '3.with M number,4.Heat equation ,5.Wave equation , 6. 1-2-3 mixed: ')
    t = int(input('pls choose: '))

    if t==1:
        A=float(input('A: '))
        B=float(input('B: '))
        C=float(input('C: '))
        print("Equation type:", pde_with_2v(A,B,C))
    elif t==2:
        print('u need to input f(x,y), g(x,y), h(x,y) '
        'NOTE: if there any degree write it like y**2 and if coeff 2*y etc use only x,y as var')

        f=input('pls input A(x,y) : ').strip()
        g=input('pls input B(x,y) : ').strip()
        h=input('pls input C(x,y) : ').strip()
        A = lambda x,y: eval(f, {'x':x, 'y':y})
        B = lambda x,y: eval(g, {'x':x, 'y':y})
        C = lambda x,y: eval(h, {'x':x, 'y':y})

        ask_x = need_var(f, 'x') or need_var(g, 'x') or need_var(h, 'x')
        ask_y = need_var(f, 'y') or need_var(g, 'y') or need_var(h, 'y')

        x = float(input("x = ")) if ask_x else 'x'
        y = float(input("y = "))if ask_y else 'y'

        print(f"Equation type: at point ({x},{y})", pde_with_2v(A,B,C,x,y))

    elif t==3:
        print('u need to input expression for M' 
            'pls use M**2 or M**(1/2) and 2*M and etc')
        
        A_with_M = input('input expression with M for u_(xx) or constant: ').strip()
        B_with_M = input('input expression with M for u_(xy) or constant: ').strip()
        C_with_M = input('input expression with M for u_(yy) or constant: ').strip()
        M = float(input('M :'))
        
        A = eval(A_with_M, {'M': M})
        B = eval(B_with_M, {'M': M})
        C = eval(C_with_M, {'M': M})

        print("Equation type:", pde_with_2v(A,B,C))

    elif t == 4:
        Alpha_expr = input("Expression for a (can include a): ")
        a = float(input("a: "))
        Alpha = eval(Alpha_expr, {"a": a})
        print(f"Heat equation with a={a}, equation type: parabolic")

    elif t == 5:
        C_expr = input("Expression for C (can include c): ")
        c = float(input("c: "))
        C_c = eval(C_expr, {"c": c})
        print(f"Wave equation with c={c}, equation type: Hyperbolic")
        

        
    elif t==6:
        A = None; B = None; C = None
        x = 0.0; y = 0.0
        need_x = False; need_y = False

        print('Pls choose which one is const: A, B, C pls ans yes or no')
        A_const = input('A: ').strip().lower()
        B_const = input('B: ').strip().lower()
        C_const = input('C: ').strip().lower()
        if A_const=='yes':
            A=float(input('A const: '))
        if B_const=='yes':
            B=float(input('B const: '))
        if C_const=='yes':
            C=float(input('C const: '))

        print('Pls choose which one is function depen on x,y: A, B, C pls ans yes or no')
        A_fun = input('A: ').strip().lower()
        B_fun = input('B: ').strip().lower()
        C_fun = input('C: ').strip().lower()
        if A_fun=='yes':
            f=input('pls input A(x,y) : ').strip()
            A = (lambda s: (lambda X,Y: eval(s, {'x':X,'y':Y})))(f)
            if 'x' in f: need_x = True
            if 'y' in f: need_y = True

        if B_fun=='yes':
            g=input('pls input B(x,y) : ').strip()
            B = (lambda s: (lambda X,Y: eval(s, {'x':X,'y':Y})))(g)
            if 'x' in g: need_x = True
            if 'y' in g: need_y = True
        if C_fun=='yes':
            h=input('pls input C(x,y): ').strip()
            C = (lambda s: (lambda X,Y: eval(s, {'x':X,'y':Y})))(h)
            if 'x' in h: need_x = True
            if 'y' in h: need_y = True

        print('Pls choose which one is depend on M: A, B, C pls ans yes or no')
        A_m = input('A: ').strip().lower()
        B_m = input('B: ').strip().lower()
        C_m = input('C: ').strip().lower()

        if A_m=='yes':
            A_with_M = input('input expression with M for A or constant: ').strip()
            M = float(input('M :'))
            A = eval(A_with_M, {'M': M})
        if B_m=='yes':
            B_with_M = input('input expression with M for B or constant: ').strip()
            M = float(input('M :'))
            B = eval(B_with_M, {'M': M})
        if C_m=='yes':
            C_with_M = input('input expression with M for C or constant: ').strip()
            M = float(input('M :'))
            C = eval(C_with_M, {'M': M})

        if need_x:
            x = float(input('x = '))
        if need_y:
            y = float(input('y = '))
        if A is None or B is None or C is None: print("Error: A, B, C must each be specified (const, function, or M).")
        else: print("Equation type:", pde_with_2v(A,B,C, x, y))


    else:
        print('Invalid choice')

#∑i a_ii * u_xixi + ∑i<j b_ij*u_xixj=0

def build_A(n):
    print('PDE form: ∑i a_ii * u_xixi + ∑i<j b_ij*u_xixj=0')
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





n = int(input('pls choose the dim of space: '))

if n==2:
    pde_with_2v_output()
elif n>2:
    print(pde_with_more_than_2d(build_A(n)))