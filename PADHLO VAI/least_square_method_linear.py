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

#y=ax+b solving a,b
x=np.array([0, 1,   2,   3,   4])
y=np.array([1, 1.8, 3.3, 4.5, 6.3])
# ans = 1.33, 0.72
soln=linear_fit(x,y)
a,b=round(soln[0][0],2),round(soln[1][0],3)

plt.scatter(x,y,color='red',label="Given Data Points.")
x_new=np.linspace(min(x),max(x),101)
y_new=a*x_new + b
plt.plot(x_new,y_new,color='green',label="Best Fit Line")
plt.grid()
plt.legend()
plt.title('Linear fit')
eqn=f"Best fit line : y={a}x+{b}"
plt.text(x_new.min(),y_new.max(),eqn,color='blue')
plt.show()
