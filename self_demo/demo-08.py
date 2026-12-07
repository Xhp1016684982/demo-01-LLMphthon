# 写入文件
with open("test.txt", "w", encoding="utf-8") as f:
    f.write("第一行内容\n")
    f.write("第二行内容")

# 读取文件
with open("test.txt", "r", encoding="utf-8") as f:
    content = f.read()
print(content)

# 按行读取
with open("test.txt", "r", encoding="utf-8") as f:
    for line in f:
        print(line.strip())

# 追加写入
with open("test.txt", "a", encoding="utf-8") as f:
    f.write("\n追加一行文字")

# 传统open+close
f = open("test.txt", "r", encoding="utf-8")
print(f.read())
f.close()
