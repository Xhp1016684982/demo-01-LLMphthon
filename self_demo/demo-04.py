list1 = [100, 200, 300, 400, 500, 600]
list2 = ['a', 'b', 'c', 'd', 'e', 'f']
print("--------------------------增加-----------------------------")
list1.insert(2, 700)
print(list1)
print("--------------------------删除-----------------------------")
del list1[2]
print(list1)

print(list2 * 2)

print("--------------------------遍历列表-----------------------------")
for item in list1:
    print(item)

for i, val in enumerate(list1):
    print(i, val)
# enumerate(iterable, start=0)
print(list(enumerate(list1)))  # [(0, 100), (1, 200), (2, 700), (3, 300), (4, 400), (5, 500), (6, 600)]
for item1, item2 in enumerate(list1):
    print(item1, item2)
print("--------------------------列表推导式----------------------------")
res = list(map(lambda x: x * x, filter(lambda x: x % 2 == 0, range(1, 11))))
print(res)
print(list(filter(lambda x: x % 2 == 0, range(1, 11))))

list1 = [1, 2, 3, 4, 5]
squares = [x ** 2 for x in list1]
print(squares)  # [1, 4, 9, 16, 25]
# 多循环列表推导式
list1 = [1, 2, 3, 4, 5]
list2 = ["a", "b", "c", "d", "e"]
tuple_list = [(i, j) for i in list1 for j in list2]
print(tuple_list)

print("--------------------------zip()函数-----------------------------")

list1 = [1, 2, 3, 4, 5]
list2 = ["a", "b", "c", "d", "e"]
zipped = zip(list1, list2)
print(list(zipped))  # [(1, 'a'), (2, 'b'), (3, 'c'), (4, 'd'), (5, 'e')]
print(list(zipped))  # []  一次迭代
