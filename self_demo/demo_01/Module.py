def add_fu(a, b):
    return a + b


def hello():
    print("测试代码")


class MyClass:
    def __init__(self):
        self.x = 1
        self.y = 2

    def method1(self):
        pass


obj = MyClass()
print(dir(obj))


def my_function():
    pass


variable = 10
print(dir())

# print(__name__)


if __name__ == "__main__":
    # 只有直接运行这个文件才执行，导入时不执行
    hello()
