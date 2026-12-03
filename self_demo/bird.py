from datetime import datetime


class Person:
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender


class Student(Person):
    # 计算器
    count = 0

    def __init__(self, name, age, gender):
        super().__init__(name, age, gender)
        Student.count += 1
        self.stu_id = f'{datetime.now().year}{Student.count:03d}'
        self.scores = {}  # {'语文':90,'数学':80,'英语':70}

    # 添加成绩
    def add_score(self, subject, score):
        self.scores[subject] = score

    # 计算平均成绩
    def calcu_avg(self):
        if self.scores:
            return sum(self.scores.values()) / len(self.scores)
        else:
            return

    #     魔法方法
    def __str__(self):
        return f'{self.name}({self.age}-{self.gender}),成绩：{self.scores},平均分：{self.calcu_avg()}'


class Mananger():
    def __init__(self):
        self.stu_list = []

    # 添加学生
    def add_student(self):
        name = input('请输入姓名：')
        age = int(input('请输入年龄：'))
        gender = input('请输入性别：')
        stu = Student(name, age, gender)
        self.stu_list.append(stu)
        print(f'添加成功！学号是：{stu.stu_id}')

    # 删除学生
    def del_student(self):
        sid = ('请输入学号：')
        target = None
        for stu in self.stu_list:
            if stu.stu_id == sid:
                target = stu
        if target:
            self.stu_list.remove(target)
            print('删除成功！')
        else:
            print('删除失败，学好有误！')

    def show_all_student(self):
        if self.stu_list:
            for stu in self.stu_list:
                print(stu)
        else:
            print('暂无学生！')

    def set_score(self):
        sid = input('请输入学号：')
        for stu in self.stu_list:
            if stu.stu_id == sid:
                score_str = input('请输入成绩（学科-分数，学科-分数）')
                score_list = score_str.replace('，', ',').split(',')
                for item in score_list:
                    subject, score = item.split('-')
                    subject = subject.strip()
                    score = float(score.strip())
                    stu.add_score(subject, score)
                print('添加成功')
                return
        print('学号有无误！')

    def run(self):
        while True:
            print('********************学生管理系统************************')
            print('1、添加学生')
            print('2、删除学生')
            print('3、查看所有学生')
            print('4、录入成绩')
            print('5、推出')

            chocie = input('请输入操作编号：')
            if chocie == '1':
                self.add_student()
            elif chocie == '2':
                self.del_student()
            elif chocie == '3':
                self.show_all_student()
            elif chocie == '4':
                self.set_score()
            elif chocie == '5':
                print('再见')
                break
            else:
                print('输入有误！')


m1 = Mananger()
m1.run()

# s1 = Student('张三', 20, '男')
# s2 = Student('李四', 18, '女')
#
# s1.add_score('语文', 90)
# s1.add_score('数学', 86)
# s1.add_score('英语', 76)
# print(s1.calcu_avg())
# print(s1)
# print(s1.__dict__)
# print(s2.__dict__)
