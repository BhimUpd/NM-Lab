import matplotlib.pyplot as plt
import numpy as np

def f(x):
    return x*np.sin(x)+np.cos(x)

def bisection(f,a,b,p):
    if f(a)*f(b)>0:
        print("Initial Guessing is wrong")
        return None
    e=10**(-p)
    n=int(np.ceil(np.log2(abs(a-b)/e)))
    for _ in range(n):
        c=(a+b)/2
        if(abs(f(c))<e):
            return c
        if(f(a)*f(c)>0):
            a=c
        else:
            b=c

a=2
b=4
p=5
c=bisection(f,a,b,p)
if(c!=None):
    print("Root is:", c)
    x = np.linspace(a - 1, b + 1, 101)
    y = f(x)
    plt.plot(x, y,label="f(x) = xsinx+cosx")
    plt.axhline(0, color='blue', label='x-axis') 
    plt.scatter(c, f(c),color='green', label=f'Root = {c:.6f}')
    plt.title("Bisection Method")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid()
    plt.show()
