import numpy as np
import matplotlib.pyplot as plt

def linear_fit(x,y):
  if len(x)!=len(y):
    return None
  sumXX=np.sum(x*x)
  sumXY=np.sum(x*y)
  sumX=np.sum(x)
  sumY=np.sum(y)
  n=len(x)
  #AX=B we need to find X
  A=np.array([[sumX,n],
             [sumXX,sumX]])
  B=np.array([[sumY],[sumXY]])
  X=np.linalg.solve(A,B)
  return X

x=np.array([2, 4, 6, 8, 10, 12])
y=np.array([5, 8, 15, 32, 50, 120])
# ans = 2.408, 0.316
soln=linear_fit(x,np.log(y))
b,A=round(soln[0][0],2),soln[1][0]
a=round(np.exp(A),2)

plt.scatter(x,y,color='red',label="Given Data Points.")
x_new=np.linspace(min(x),max(x),101)
y_new=a*np.exp(b*x_new)
plt.plot(x_new,y_new,color='green',label="Best Exponential Curve Fit")
plt.grid()
plt.legend()
plt.title('Exponential fit')
eqn=f"Best Exponential Curve Fit : y={a}e^{b}x"
plt.text(x_new.min(),y_new.max(),eqn,color='blue')
plt.show()
