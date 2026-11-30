from operator import truediv

print(isinstance(True, int))#bool 是继承int类型

print("输入","*"*100)
# input_str=input("请输入：")#请输入：213
# print("input_str类型为",type(input_str))#input_str类型为 <class 'str'>

# age=input("请输入年龄：")#请输入年龄：34
# print(f"你输入的年龄是{age},{type(age)}")#你输入的年龄是34,<class 'str'>

print("输出","*"*100)
a=100
b=2.5
c=True
print("a={0},b={1},c={2}".format(a,b,c))
print("a={r1},b={r2},c={r3}".format(r1=a,r2=b,r3=c))

print("*************数字格式化***************************************************************************************")
float_1=465434.567898765
print("{:*^20,.2f}".format(float_1))
print(f"{a=},{b=},{c=},{float_1=}")