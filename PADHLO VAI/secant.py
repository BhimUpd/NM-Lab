import matplotlib.pyplot as plt
import numpy as np

def f(x):
    return x * np.sin(x) + np.cos(x)

def secant(f, a, b, p):
    e = 10 ** (-p)
    n = 100
    for _ in range(n):
        if abs(f(a) - f(b)) < e:
            raise ZeroDivisionError("Divide by zero error in Secant method.")
        c = (a * f(b) - b * f(a)) / (f(b) - f(a))
        if abs(f(c)) < e:
            return c
        a, b = b, c
    raise ValueError("Secant method did not converge within max iterations.")

a = 2
b = 3
p = 7

try:
    c=secant(f,a,b,p)
except ZeroDivisionError as zde:
    print("Error : ",zde)
    c=None
except ValueError as ve:
    print("Error : ",ve)
    c=None

if c!=None:
    x = np.linspace(a - 1, b + 1, 1000)
    y = f(x)
    plt.plot(x, y, label="f(x) = xsinx+cosx")
    plt.axhline(0, color='purple', label='X-axis')
    plt.scatter(c, f(c), color='green', label=f'Root ≈ {c:.4f}')
    plt.title("Secant Method")
    plt.xlabel("x")
    plt.ylabel("f(x)")
    plt.legend()
    plt.grid()
    plt.show()