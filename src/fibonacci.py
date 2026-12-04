def Fibonacci_iter(num: int) -> int:
    """Вычисление Фибоначи через итерацию"""
    a, b = 0, 1
    for i in range(2, num+1):
        c = b+a
        a = b
        b = c
    return c


def Fibonacci_recur(num : int) -> int:
    """Вычисление Фибоначи через рекурсию"""
    if type(num) is not int:
        raise TypeError("Неверный тип для рекурсии")
    if num < 0:
        raise ValueError("Неверное значеине для рекурсии")
    if num == 0: return 0
    elif num == 1: return 1 
    return Fibonacci_recur(num-1)+Fibonacci_recur(num-2)
    