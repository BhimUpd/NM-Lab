import numpy as np

def simpsons_oneThird(fun, a, b, n):
    if n % 2 != 0:
        print("Error: n must be even for Simpson's One Third rule.")
        return None
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = fun(x)
    result = 0
    for i in range(0, n, 2):
        result += (h / 3) * (y[i] + 4 * y[i + 1] + y[i + 2])
    return result



def simpsons_threeEight(fun, a, b, n):
    if n % 3 != 0:
        print("Error: n must be a multiple of 3 for Simpson's Three-Eighth rule.")
        return None
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = fun(x)
    result = 0
    for i in range(0, n, 3):
        result += (3*h/8) * (y[i] + 3*y[i+1] + 3*y[i+2] + y[i+3])
    return result


def booles(fun, a, b, n):
    if n % 4 != 0:
        print("Error: n must be multiple of 4 for Boole's rule.")
        return None
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = fun(x)
    result = 0
    for i in range(0, n, 4):
        result += (2*h/45) * (
            7*y[i] + 32*y[i+1] + 12*y[i+2] + 32*y[i+3] + 7*y[i+4]
        )
    return result


def weedles(fun, a, b, n):
    if n % 6 != 0:
        print("Error: n must be multiple of 6 for Weddle's rule.")
        return None
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = fun(x)
    result = 0
    for i in range(0, n, 6):
        result += (3*h/10) * (
            y[i] + 5*y[i+1] + y[i+2] + 6*y[i+3] + y[i+4] + 5*y[i+5] + y[i+6]
        )
    return result


def trapezoidal(fun, a, b, n):
    h = (b - a) / n
    x = np.linspace(a, b, n + 1)
    y = fun(x)
    result = 0
    for i in range(0, n):
        result += (h/2 * (y[i]+y[i+1]))
    return result



def fun(x):
    return 1 / (1 + x**2)

print(trapezoidal(fun, 0, 1, 1))  #0.78539816339744830961566084581988 real ans
print(trapezoidal(fun, 0, 1, 100))

print(simpsons_oneThird(fun, 0, 1, 2))
print(simpsons_oneThird(fun, 0, 1, 10))

print(simpsons_threeEight(fun, 0, 1, 3))
print(simpsons_threeEight(fun, 0, 1, 9))

print(booles(fun, 0, 1, 4))
print(booles(fun, 0, 1, 44))

print(weedles(fun, 0, 1, 6))
print(weedles(fun, 0, 1, 36))