print("Lambda匿名小函数","*"*100)
def myfunc(n):
  return lambda a : a * n

mytripler = myfunc(3)

print(mytripler(11))

print("数组","*"*100)

cars = ["Porsche", "Volvo", "BMW"]
cars.append("Audi")
print(cars)#['Porsche', 'Volvo', 'BMW', 'Audi']末尾加入
print(cars.index("Audi"))#3

lst = [10,20,30]
lst.insert(1, 99)
print(lst)# [10, 99, 20, 30]

lst = [1, 2]
lst.append([3, 4])
print(lst)  # [1, 2, [3, 4]]  直接把整个列表当成一个元素塞进去

lst2 = [1, 2]
lst2.extend([3, 4])
print(lst2)  # [1, 2, 3, 4] 拆开，逐个添加
