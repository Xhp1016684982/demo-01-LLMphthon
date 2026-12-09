from operator import index


class Person:
    def __init__(self, name, age, gender, address):
        self.age = age
        self.gender = gender
        self.address = address
        self.name = name
        self.index = 0
        self.attrs = [name, age, gender, address]

    def __iter__(self):
        self.index = 0
        return self

    def __next__(self):
        # 如果指针的位置超出范围，那就抛出StopIteration异常
        if self.index >= len(self.attrs):
            raise StopIteration

        # 获取要返回的内容
        valus = self.attrs[self.index]

        # 更新迭代器状态(指针位置)
        self.index += 1
        return valus


p1 = Person('张三', 14, '男', 'beijing')

for item in p1:
    print(item)

for item in p1:
    print(item)

for item in p1:
    print(item)
