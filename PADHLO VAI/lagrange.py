import numpy as np
import matplotlib.pyplot as plt

def lagrange_interpolation(x, y, xp):
    if len(x)!=len(y):
        return None
    n = len(x)
    yp = 0.0

    for i in range(n):
        prod=y[i]
        for j in range(n):
            if i!=j:
                prod*=(xp-x[j])/(x[i]-x[j])
        yp+=prod
    return yp

x_vals = np.array([0, 1, 2, 4],dtype=float)
y_vals = np.array([0, 1.80, 3.03, 13.63],dtype=float)

x_to_find = 3

interpolated_value_y = lagrange_interpolation(x_vals, y_vals, x_to_find)
print(f"Interpolated value at x = {x_to_find} is {interpolated_value_y}")

x=np.linspace(min(x_vals),max(x_vals),101)
y=lagrange_interpolation(x_vals,y_vals,x)
plt.scatter(x_vals,y_vals,color='red',label='Given Data Points.')
plt.scatter(x_to_find,interpolated_value_y,marker='s',color='green',s=100,label='Interpolated value.') #marker='s' means square
plt.plot(x,y,color='blue',label='Lagranges Polynomial.')
plt.legend()
plt.grid()
plt.show()

