# -----------------------列表推导式--------------------------
# ----------------基础格式--------------
# [表达式 for 变量 in 可迭代对象]
# ----------------基础写法
list = [i * 2 for i in range(1, 10)]
print(list)

# ------------------带条件筛选（if放后面）-
# 只保留偶数
list01 = [i for i in range(1, 10) if i % 2 == 0]
print(list01)

# if-else分支（if else写前面）
# 只保留 0～15 里面偶数；偶数大于 10 改为 `'big'`，其余保留原数字
list02 = ['big' if x > 10 else x for x in range(16) if x % 2 == 0]
print(list02)
# -------------------嵌套循环推导式
# 普通写法
res = []
for x in [1, 2]:
    for y in [3, 4]:
        res.append((x, y))
print(res)
# 推导式
res = [(x, y) for x in [1, 2] for y in [3, 4]]
print(res)

from functools import reduce

nums = [1, 2, 3, 4]
# 求和 (((1+2)+3)+4)
res = reduce(lambda a, b: a + b, nums)
print(res)
