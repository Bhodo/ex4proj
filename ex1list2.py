import time
timer = time.time()
import numpy as np
import matplotlib.pyplot as plt
def chord_method(f,a,b, epsilon=1e-6, max_iter=1000):
    if f(a) * f(b) > 0:
        raise ValueError("Функция должна иметь разные знаки на концах интервала")
    for i in  range(max_iter):
        x=a-f(a) * (b-a) / (f(b) - f(a))

        if abs(f(x)) < epsilon:
            return x, i + 1
        
        if f(a) * f(x)<0:
            b=x
        else:
            a=x
    return x, max_iter

def newton_method(f, df, x0, epsilon=1e-6, max_iter=1000):
    x=x0
    for i in range(max_iter):
        fx = f(x)
#yb;t djpvj;ty ,fu
        if abs(fx)< epsilon:
            return x, i+1
        
        dfx = df(x)
        if abs(dfx) < 1e-12:
            raise ValueError("Производная блиска к нулю")
        
        x = x - fx / dfx
    return x, max_iter

f = lambda x: x**3 - 2*x - 5
df = lambda x : 3*x**2 - 2

exact_root = 2.0945514815


root_chord , iter_chord = chord_method(f, 2, 3)
eror_chord = abs(root_chord - exact_root)


root_newton, iter_newton = newton_method(f, df, 2.5)
error_newton = abs(root_newton - exact_root)


print (f" Метод хорд : корени = {root_chord:.8f}, итераций = {iter_chord}, ошибка = {eror_chord:.2e}")

print (f" Метод Ньютона : корени = {root_newton:.8f}, итераций = {iter_newton}, ошибка = {error_newton:.2e}")          

timer1= time.time()-timer
print(timer1)