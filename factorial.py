import time

def factorial(n):
    if n < 0:
        return "Факториал отрицательного числа не определен"
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return result

num = 50000

start_time = time.time()
result = factorial(num)
end_time = time.time()

print(f"Факториал числа {num} вычислен за {end_time - start_time:.4f} секунд")