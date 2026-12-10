import functools
import datetime

print('--------------------Definition-------------------------')


def count():
    def re_count():
        print('内部函数')

    return re_count


f = count()
f()

print('--------------------Define decorators-------------------------')


def defdecorator(func):
    def warpper():
        print('======函数执行前======')
        res = func()
        print('======函数执行后======')
        return res

    return warpper


@defdecorator
def count():
    count = 0
    count += 1
    print(f'Current count：{count}')
    return count


c = count()
print(f'{c}')

print('--------------------Decorator that is compatible with any parameters----------------------')


def defdecorator(func):
    def warpper(*args, **kwargs):
        print('======函数执行前======')
        res = func(*args, **kwargs)
        print('======函数执行后======')
        return res

    return warpper


@defdecorator
def add(a, b):
    count = a + b
    print(f'相加之和：{count}')
    return count


print(add(1, 2))

print('--------------------Log this kind of action---------------------')


def log(prefix):
    def defdecorator(func):
        functools.wraps(func)

        def warpper(*args, **kwargs):
            print(f"[{prefix}] 函数 {func.__name__} {datetime.datetime.now()}开始执行")
            result = func(*args, **kwargs)
            print(f"[{prefix}] 函数 {func.__name__} {datetime.datetime.now()}执行结束")
            return result

        return warpper

    return defdecorator


@log(prefix='DEBUG')
def add(a, b):
    count = a + b
    print(f'相加之和：{count}')
    return count


print(add(1, 2))

print('--------------------Class decorator---------------------')


class CountCall:
    def __init__(self, func):
        self.func = func
        self.count = 0

    def __call__(self, *args, **kwargs):
        self.count += 1
        print(f" 函数 {self.func.__name__} {datetime.datetime.now()}开始执行")
        result = self.func(*args, **kwargs)
        print(f"函数已调用 {self.count} 次")
        print(f" 函数 {self.func.__name__} {datetime.datetime.now()}执行结束")
        return result


@CountCall
def test(a, b):
    a *= b
    print(a, end='')
    return a


test(1, 2)

c = test(4, 5)

print('--------------------The execution order of multiple decorators---------------------')


def defdecoratorA(func):
    def warpper(*args, **kwargs):
        print('A前置逻辑')
        result = func(*args, **kwargs)
        print('A后置逻辑')
        return result

    return warpper


def defdecoratorB(func):
    def warpper(*args, **kwargs):
        print('B前置逻辑')
        result = func(*args, **kwargs)
        print('B后置逻辑')
        return result

    return warpper


@defdecoratorA
@defdecoratorB
def func():
    print('原函数执行')


func()
