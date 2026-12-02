class Preson:
    # 类属性用于保存：公共数据。既可以通过类访问，也可以通过实例访问
    max_age=120
    planet = '地球'

    # 初始化方法
    def __init__(self,name,age,gender):
        self.name = name
        # 显示age的最大值
        if age <= Preson.max_age:
            self.age = age
        else:
            print(f'年龄超出范围了，已将将年龄设置为最大年龄{Preson.max_age}')
            self.age = Preson.max_age
        self.gender = gender
    # 自定义方法
    def speak(self,msg):
        print(f'我叫{self.name}，年龄是{self.age}，性别是{self.gender}，我想说: {msg}')
    def run(self,distance):
        print(f'{self.name}疯狂的奔跑了{distance}米')

# 创建Preson类实例对象
p1 = Preson('张三',180,'男')
p2 = Preson('李四',20,'女')
# 通过实例.__dict__可以查看实例身上的所有属性
print(Preson.__dict__)
print(p1.__dict__)
print(p2.__dict__)
print(p1.max_age)
print(p2.planet)

# 通过类来调用实例方法
Preson.run(p1,100)

#实例创建完毕后，依然可以通过 实例.属性名=值 去给实例追加属性
p1.address='北京昌平宏福科技园'
print(p1.__dict__)
