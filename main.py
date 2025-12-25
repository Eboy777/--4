import sys
import time
import logging
import functools

sys.setrecursionlimit(100000)

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

def fib_iter(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a

@functools.lru_cache(maxsize=None)
def fib_rec(n):
    return n if n < 2 else fib_rec(n-1) + fib_rec(n-2)

def sum_nested(lst):
    total = 0
    for item in lst:
        if isinstance(item, list):
            total += sum_nested(item)
        else:
            total += item
    return total

# Вычисление 50-го числа Фибоначчи
start = time.time()
result_iter = fib_iter(50)
end = time.time()
logger.info(f"Итеративная Фибоначчи: {result_iter}, время: {end - start:.6f} сек")

start = time.time()
result_rec = fib_rec(50)
end = time.time()
logger.info(f"Рекурсивная Фибоначчи: {result_rec}, время: {end - start:.6f} сек")

# Сумма вложенного списка
example_list = [1, [2,3], [4, [5,6]], [-1, -5], 0]
result_sum = sum_nested(example_list)
print(f"Сумма вложенного списка: {result_sum}")