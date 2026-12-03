def tri_recursion(k):
    if (k > 0):
        result = k + tri_recursion(k - 1)
        print(result)
    else:
        result = 0
    return result


tri_recursion(6)
print("\nRecursion Example Results")
print('-----------------------计算阶乘-----------------------------')


def factorial(n):
    # 基线条件
    if n == 1 or n == 0:
        return 1
    # 递归
    return n * factorial(n - 1)


print(factorial(5))  # 5*4*3*2*1 = 120

print('------------------------斐波那契额数列-----------------------------')


def fib(n):
    if n <= 2:
        return 1
    return fib(n - 1) + fib(n - 2)


print(fib(6))  # 1,1,2,3,5,8 → 输出8

import copy

origin = [10, [20, 30]]

s_copy = copy.copy(origin)
d_copy = copy.deepcopy(origin)

s_copy[1].append(99)
s_copy.append(100)
print("origin:", origin)
print("浅拷贝：", s_copy)
print("深拷贝：", d_copy)
