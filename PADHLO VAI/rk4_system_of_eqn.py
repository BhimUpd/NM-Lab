import numpy as np
import matplotlib.pyplot as plt

def f1(x, y, z):     #y(x)=cos(x)   z(x)=−sin(x)
    return z

def f2(x, y, z):
    return -y

def rk4_system(f1,f2,x0, y0, z0, n, xn):
    if n<1:
        return None
    h=(xn-x0)/n
    X=np.zeros(n+1,dtype=float)
    Y=np.zeros(n+1,dtype=float)
    Z=np.zeros(n+1,dtype=float)
    X[0]=x0
    Y[0]=y0
    Z[0]=z0
    for i in range(n):
        k1 = h * f1(X[i], Y[i], Z[i])
        l1 = h * f2(X[i], Y[i], Z[i])
        k2 = h * f1(X[i] + h/2, Y[i] + k1/2, Z[i] + l1/2)
        l2 = h * f2(X[i] + h/2, Y[i] + k1/2, Z[i] + l1/2)
        k3 = h * f1(X[i] + h/2, Y[i] + k2/2, Z[i] + l2/2)
        l3 = h * f2(X[i] + h/2, Y[i] + k2/2, Z[i] + l2/2)
        k4 = h * f1(X[i] + h,   Y[i] + k3,   Z[i] + l3)
        l4 = h * f2(X[i] + h,   Y[i] + k3,   Z[i] + l3)
        k=(k1 + 2*k2 + 2*k3 + k4) / 6
        l=(l1 + 2*l2 + 2*l3 + l4) / 6
        X[i+1]=X[i]+h
        Y[i+1]=Y[i]+k
        Z[i+1]=Z[i]+l
    return X,Y,Z

x0 = 0
y0 = 1  # y(0)
z0 = 0  # z(0)
n = 100
xn = 4*3.1415  # final value of x

X,Y,Z=rk4_system(f1,f2,x0, y0, z0, n, xn)
plt.plot(X,Y,'bo-',label='f(x,y)')
plt.plot(X,Z,'ro-',label='g(x,z)')
plt.xlabel("x")
plt.grid()
plt.legend()
plt.show()
