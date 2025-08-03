import matplotlib.pylab as plt
import numpy as np

def g(x):
  return x*np.cos(x)

def f(x):
  return x*np.sin(x)+np.cos(x)

def newton_raphson(f,g,x0,p):
  e=10**(-p)
  n=100
  for _ in range (n):
    if g(x0)==0:
      raise ZeroDivisionError("Divide By Zero Error in Newton Raphson Method")
    x0=x0-f(x0)/g(x0)
    if abs(f(x0))<e:
      return x0
  print("Newton Raphson Method Failed to converge")
  return None

x0=3
p=5
try:
  root=newton_raphson(f,g,x0,p)
except ZeroDivisionError as ze:
  root=None
if root!=None:
  print("Root : ",root)
  x = np.linspace(x0 - 2, x0 + 2, 101)
  y = f(x)
  plt.plot(x, y, label="f(x) = xsinx+cosx")
  plt.axhline(0, color='black',label='X-axis') 
  plt.scatter(root, f(root), color='green', label=f'Root = {root}')
  plt.title("Newton Raphson Method")
  plt.xlabel("x")
  plt.ylabel("f(x)")
  plt.legend()
  plt.grid()
  plt.show()