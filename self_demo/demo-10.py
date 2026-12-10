# 定义装饰器
def my_decorator(func):
    def wrapper():
        # 前置增强逻辑
        print("=== 函数执行前 ===")
        func()  # 执行原函数
        # 后置增强逻辑
        print("=== 函数执行后 ===")

    return wrapper


print('# ---------- 原始用法（无语法糖） --------------------')


def say_hello():
    print("Hello World!")


say_hello = my_decorator(say_hello)  # 手动替换原函数
say_hello()

print('# ----------------- 语法糖 `@` -------------------')


@my_decorator
def say_hello():
    print("Hello World!")


say_hello()  # 调用方式完全不变

print('----------------- 兼容任意参数的装饰器 -------------------')

import functools


# 最外层：接收装饰器的自定义参数
def log(prefix="INFO"):
    # 中间层：接收原函数，是真正地装饰器
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            print(f"[{prefix}] 函数 {func.__name__} 开始执行")
            result = func(*args, **kwargs)
            print(f"[{prefix}] 函数 {func.__name__} 执行结束")
            return result

        return wrapper

    return decorator


# 使用时传入参数
@log(prefix="DEBUG")
def test():
    print("测试函数运行")


test()

print('----------------- 类装饰器 -------------------')

import functools


class CountCall:
    def __init__(self, func):
        functools.update_wrapper(self, func)  # 保留原函数元信息
        self.func = func
        self.count = 0  # 维护状态：统计调用次数

    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f"函数已调用 {self.count} 次")
        return self.func(*args, **kwargs)


@CountCall
def test():
    """这是 test 的文档：用来演示类装饰器"""
    print("test")


test()  # 函数已调用 1 次
test()  # 函数已调用 2 次

print('----------------- 多个装饰器的执行顺序器 -------------------')

import functools


def decorator_a(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("A 前置逻辑")
        result = func(*args, **kwargs)
        print("A 后置逻辑")
        return result

    return wrapper


def decorator_b(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        print("B 前置逻辑")
        result = func(*args, **kwargs)
        print("B 后置逻辑")
        return result

    return wrapper


# 等价于 func = decorator_a(decorator_b(func))
@decorator_a
@decorator_b
def func():
    print("原函数执行")


func()
# ---------------------经典使用装饰器-----------------------
print('----------------- 函数计时装饰器 -------------------')

import time
import functools


def timer(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        start = time.time()
        result = func(*args, **kwargs)
        end = time.time()
        print(f"函数 {func.__name__} 耗时: {end - start:.4f}s")
        return result

    return wrapper


print('----------------- 重试装饰器 -------------------')

import time
import functools


def retry(max_times=3, delay=1):
    def decorator(func):
        @functools.wraps(func)
        def wrapper(*args, **kwargs):
            for i in range(max_times):
                try:
                    return func(*args, **kwargs)
                except Exception as e:
                    print(f"第 {i + 1} 次调用失败: {e}")
                    if i < max_times - 1:
                        time.sleep(delay)
            raise RuntimeError(f"函数 {func.__name__} 重试 {max_times} 次全部失败")

        return wrapper

    return decorator
