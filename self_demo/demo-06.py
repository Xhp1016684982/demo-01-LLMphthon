class Preson:
    # 类属性用于保存：公共数据。既可以通过类访问，也可以通过实例访问
    max_age=120
    planet = '地球'

    # 初始化方法
    def __init__(self,name,age,gender):
        self.name = name
        self.age = age
        self.gender = gender
    # 自定义方法
    def speak(self,msg):
        print(f'我叫{self.name}，年龄是{self.age}，性别是{self.gender}，我想说: {msg}')

    def run(self,distance):
        print(f'{self.name}疯狂的奔跑了{distance}米')

    # 类方法：装饰器@classmethod
    # 类方法收到的参数:当前类本身(cls)、自定义的参数
    # 因为收到了c1s参数，所以类方法中是可以访问类属性的
    # 类方法通常用于实现:与类相关的逻辑，例如:操作类级别的信息、一些工厂方法
    @classmethod
    def test(cls,data):
        print(f'我是test1{data,cls}')

    @classmethod
    def chang_planet(cls, value):
        cls.planet = value


    @classmethod
    def test2(cls):
        print('我是test2')


p1 = Preson('张三',180,'男')
p2 = Preson('李四',20,'女')
print(Preson.__dict__)
print(p1.__dict__)
print(p2.__dict__)

# 类方法需要通过类调用
Preson.test(900)
Preson.chang_planet('月球')
print(Preson.__dict__)




