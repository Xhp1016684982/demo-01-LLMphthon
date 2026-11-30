# 定义一个Person类
class Person:
    # 初始化
    def __init__(self,name,age,gender):
        self.name=name
        self.age=age
        self.gender=gender

p1 = Person('张三','18','男')
p1.age=20
print(p1.name,p1.age,p1.gender)
# __dict__查看所有属性
print(p1.__dict__)
# 追加属性
p1.address = "阿波罗地心"
print(p1.__dict__)
# type函数查看是那个类
print(type(p1))

def changeList(myList) :
        myList[1] = 50
        print("函数内的值",myList)
        print("函数内列表的内存",id(myList))

mlist = [1,2,3]
changeList(mlist)
print("函数外的值",mlist)
print("函数外列表的内存",id(mlist))

def printInfo1(num1,*vartuple,num) :
    print(num)
    print(num1)
    print(vartuple)

printInfo1(10,num = 40)


def printInfo(num, **vardict):
    print(num)
    print(vardict)
    # return

printInfo(10, key1=20, key2=30)
printInfo(10, a=20, b=30)


def func(a, b, c):
    return a + b + c


tuple11 = (1, 2, 3)
print(func(*tuple11))
# 字典中key的名称和参数名必须一致
dict1 = {"a": 1, "b": 2, "c": 3}
print(func(**dict1))

print("*"*100)
import copy
def multiply2(var1):
    var1[3].append(400)
    print("函数内处理后：", var1)

list1 = [1, 2, 3, [100, 200, 300]]
print("函数外处理前：", list1)
multiply2(copy.deepcopy(list1))
print("函数外处理后：", list1)

print("*"*100)
def adult(age=18):
    """根据年龄判断是否成年"""
    result = "未成年"[age >= 18:]
    return result


help(adult)

a = int(2.9)  # 内建作用域 (Python本身提供的,在所有位置都可以访问)
b = 0  # 全局作用域
def outer():
    c = 1  # 嵌套作用域
    def inner():
        d = 2  #局部作用域
        print(d,c,b,a)
    return inner
in_func=outer()
in_func()

num = 2
if num > 1:
    msg = "helloWorld"
print(msg)


# def test():
#     msg_test = "welcome"
#
#
# print(msg_test)
sum = 0  # 这是一个全局变量


def add(num1, num2):
    sum = num1 + num2  # 这是一个局部变量
    print("函数内局部变量的值:", sum, id(sum))
    return sum


get_sum=add(10, 20)
# print(num1)  # num1访问不到
print("函数外全局变量:", sum, id(sum),get_sum,id(get_sum))
