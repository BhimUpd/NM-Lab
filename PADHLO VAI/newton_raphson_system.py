import numpy as np
import matplotlib.pyplot as plt

def f(x, y):
    return np.array([[x**2 + y**2 - 1], [x - y]])

def J(x, y):
    return np.array([[2*x, 2*y], [1, -1]])

def newton_raphson_system(f,J,a,b,p):
  e=10**(-p)
  Xo=np.array([a,b])
  n=100
  for _ in range(n):
    if np.linalg.det(J(a,b))==0:
       raise ValueError("Jacobian is Singular i.e. no solution or infinitely many solutions.")
    Xo=Xo+np.linalg.solve(J(a,b), -f(a,b).flatten())
    a=Xo[0]
    b=Xo[1]
    if max(abs(f(a,b)))<e:
       return Xo
  print("Newton Raphson Method failed to converve for System of non linear eqn")
  return None

a=1
b=1
p=5
try:
  root=newton_raphson_system(f,J,a,b,p)
except ValueError as ve:
   root=None
if root is not None:
  print("Solution of system of non linear eqn : ",root[0],root[1])
  x_vals = np.linspace(-1.5, 1.5, 400)
  y_vals = np.linspace(-1.5, 1.5, 400)
  X, Y = np.meshgrid(x_vals, y_vals)
  F1 = X**2 + Y**2 - 1       # Circle: x^2 + y^2 = 1
  F2 = X - Y                 # Line: x = y
  plt.contour(X,Y,F1,levels=[0])
  plt.contour(X,Y,F2,levels=[0])
  plt.scatter(root[0],root[1],color='green',label=f'Solution : ({round(root[0],4)} , {round(root[1],4)})')
  plt.xlabel("x")
  plt.ylabel("y")
  plt.title("Newton-Raphson Method on Nonlinear System")
  plt.legend()
  plt.grid()
  plt.show()

