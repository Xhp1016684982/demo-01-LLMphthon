# Model, License_plate, Rent
# 型号     车牌           租金

class Car:
    def __init__(self, License_plate, Brand, dayRent):
        self.Brand = Brand
        self.dayRent = dayRent
        self.License_plate = License_plate

    # Calculate the rent  计算租金
    def calr(self):
        pass


# Car, Sedan, Coach
# 车      轿车      客车
class Sedan(Car):
    def __init__(self, Model, License_plate, Brand, dayRent):
        super().__init__(License_plate, Brand, dayRent)
        self.Model = Model
        self.numb = 0
        self.rent = 0

    def calr(self):
        if 0 <= self.numb <= 7:
            self.rent = self.numb * self.dayRent
        elif self.numb <= 150:
            self.rent = self.numb * self.dayRent * 0.9
        else:
            self.rent = self.numb * self.dayRent * 0.7
        return self.rent


carSedan1 = Sedan('x6', 'NY28588', '宝马', 600)
carSedan2 = Sedan('550', '京CNY3284', '宝马', 600)
carSedan3 = Sedan('林荫大道', '京NT37465', '宝马', 300)
carSedan4 = Sedan('GL8', '京NT96968', '宝马', 600)


class Coach(Car):
    def __init__(self, Model, License_plate, Brand, dayRent):
        super().__init__(License_plate, Brand, dayRent)
        self.Model = Model
        self.numb = 0
        self.rent = 0

    def calr(self):
        if 0 <= self.numb <= 3:
            self.rent = self.numb * self.dayRent

        elif self.numb <= 7:
            self.rent = self.numb * self.dayRent * 0.9

        elif self.numb <= 150:
            self.rent = self.numb * self.dayRent * 0.8

        else:
            self.rent = self.numb * self.dayRent * 0.6
        return self.rent


carCoach1 = Coach('16座', '京6566754', '金杯', 800)
carCoach2 = Coach('34座', '京9696996', '金杯', 1500)
carCoach3 = Coach('34座', '京8696998', '金龙', 1500)
carCoach4 = Coach('16座', '京8696998', '金龙', 700)


# Model, License_plate, Brand, dayRent
class Mananger():
    def __init__(self):
        self.carList = [carCoach1, carCoach2, carCoach3, carCoach4, carSedan1, carSedan2, carSedan3, carSedan4]

    def select_car(self, Brand, Model):
        for item in self.carList:
            if item.Brand == Brand and item.Model == Model:
                return item

    def run(self):
        while True:
            print('********************欢迎光临秋名山守望者汽车租赁公司************************')
            print('1、轿车2、客车')
            classCar = int(input('请选择你要租赁的汽车类型：'))
            if classCar == 2:
                Brand = input('请选择你要租赁的汽车品牌:')
                Model = input('请选择你要租赁的汽车座位数:')
                selcar = self.select_car(Brand, Model)
                selcar.numb = int(input('请输入您要租赁的天数:'))
            elif classCar == 1:
                Brand = input('请选择你要租赁的汽车品牌:')
                Model = input('请选择你要租赁的汽车类型:')
                selcar = self.select_car(Brand, Model)
                selcar.numb = int(input('请输入您要租赁的天数:'))
            else:
                print('输入有误')
            print(f'分配给您的汽车牌号是:{selcar.License_plate}')
            print(f'您需要支付的租赁费用是:{selcar.calr()}元')

            chocie = input('请输入5退出：')
            if chocie == '5':
                print('再见')
                break


ma1 = Mananger()
ma1.run()
