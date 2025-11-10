def pde_with_2v(coef_u_xx,coef_u_xy,coef_u_yy):
        if coef_u_xy**2 - 4*coef_u_xx*coef_u_yy==0:
                return 'Parabolic'
        elif coef_u_xy**2 - 4*coef_u_xx*coef_u_yy<0:
                return 'Elliptic'
        elif coef_u_xy**2 - 4*coef_u_xx*coef_u_yy>0:
                return 'Hyperbolic'
        
n =int(input('Please enter yor dimension: ').strip())
if n==2:
        coef_u_xx = int(input('Pls input your u_xx coefficient: '))
        coef_u_xy = int(input('Pls input your u_xy coefficient: '))
        coef_u_yy = int(input('Pls input your u_yy coefficient: '))
        ans = pde_with_2v(coef_u_xx,coef_u_xy,coef_u_yy)
        print(ans)
