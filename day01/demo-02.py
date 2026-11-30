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


# 三目运算
a=10
b=20
print("True" if a > b else "False")
num1 = 2
num2 = 3
max_num = num1 if num1 > num2 else num2
print(max_num)

import time

num = 1
while num < 100:
    print("\r" + "=" * num, end="=>>")
    num += 1
    # time.sleep
print()


# 九九乘法表
for i in range(1,10):
  for j in range(1, i + 1):
    print(f"{i} x {j} = {i * j}", end="\t")
  print()

get_sum = 0
for i in range(10):
    get_sum = get_sum + i**i
    if get_sum > 10000000:
      print(i, get_sum)
      break

