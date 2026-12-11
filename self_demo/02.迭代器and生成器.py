def f2():
    print("函数中的第1条语句")
    get_value1 = yield 1
    print("通过send函数第一次发送的数据，get_value1的取值为", get_value1)
    get_value2 = yield 2
    print("通过send函数第二次发送的数据，get_value2的取值为", get_value2)
    yield 3


gen_2 = f2()

# print(next(gen_2))
# print(gen_2.send(100))
# print(gen_2.send(200))

print(gen_2.send(None))
print(gen_2.send(100))
print(gen_2.send(200))
