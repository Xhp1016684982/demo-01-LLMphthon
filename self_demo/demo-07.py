# region Description
# 打开文件
# str = open('C:/Users/10166/Desktop/demo/demo_text.txt', 'r', encoding='utf-8')
# str = open('C:/Users/10166/Desktop/demo/QQ.jpg', 'rb')
str = open('演示文件.text', 'r', encoding='utf-8')

# 操作文件
content_r1 = str.readline()
content = str.read()

# 红藕香残玉簟秋，轻解罗裳，独上兰舟。\n
# 云中谁寄锦书来？雁字回时，月满西楼。\n
# 花自飘零水自流，一种相思，两处闲愁。\n
# 此情无计可消除，才下眉头，却上心头。\n

# 关闭文件
str.close()
print(content_r1)
print()
print(content)

# endregion
