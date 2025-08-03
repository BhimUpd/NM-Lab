import numpy as np
import matplotlib.pyplot as plt

f = lambda x, y: x*x - y

def rk4(f,x0, y0, xn, n):
    if n<1:
        return None
    h = (xn - x0) / n
    X=np.zeros(n+1,dtype=float)
    Y=np.zeros(n+1,dtype=float)
    X[0] = x0
    Y[0] = y0
    for i in range(n):
        k1 = h * f(X[i], Y[i])
        k2 = h * f(X[i] + h / 2, Y[i] + k1 / 2)
        k3 = h * f(X[i] + h / 2, Y[i] + k2 / 2)
        k4 = h * f(X[i] + h, Y[i] + k3)
        k = (k1 + 2*k2 + 2*k3 + k4) / 6
        X[i+1]=X[i]+h
        Y[i+1]=Y[i]+k
    return X,Y

def euler(f,x0, y0, xn, n):
    if n<1:
        return None
    h = (xn - x0) / n
    X=np.zeros(n+1,dtype=float)
    Y=np.zeros(n+1,dtype=float)
    X[0] = x0
    Y[0] = y0
    for i in range(n):
        Y[i+1]=Y[i]+h*f(X[i],Y[i])
        X[i+1] = X[i] + h
    return X,Y

print('Enter initial conditions:')
x0 = float(input('x0 = '))  #0
y0 = float(input('y0 = '))  #2

print('Enter calculation point:')
xn = float(input('xn = ')) #2

print('Enter number of steps:')
n = int(input('Number of steps = '))  #10   ans = 2

x_rk4, y_rk4 = rk4(f,x0, y0, xn, n)
x_euler, y_euler = euler(f,x0, y0, xn, n)

plt.plot(x_rk4, y_rk4, 'bo-', label='RK4 Method')  # bo-  here - to join dots
plt.plot(x_euler, y_euler, 'r.-', label="Euler's Method")
plt.title("RK4 vs Euler's Method")
plt.xlabel("x")
plt.ylabel("y")
plt.grid()
plt.legend()
plt.show()
