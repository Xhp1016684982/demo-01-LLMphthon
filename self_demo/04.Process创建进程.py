import os
import time
from multiprocessing import Process
from multiprocessing.process import current_process

print(__name__)


# 定义一个speak函数，功能是:每隔一秒说话一次(一共说话10次)
def speak(a, b, msg):
    for index in range(10):
        print(
            f'{msg}--{a}--{b}--{current_process().name}--我在说话{index}，进程pid是：{os.getpid()},我的父进程是：{os.getppid()}')
        time.sleep(1)


# 定义一个study 函数，功能是:每隔一秒学习一次(一共学习15次)
def study():
    for index in range(15):
        print(f'我在学习{index}，进程pid是：{os.getpid()},我的父进程是：{os.getppid()}')
        time.sleep(1)


if __name__ == '__main__':
    print(os.getpid())
    print('开头')
    # Process的参数:
    #   group:默认值为None(应当始终为None)
    #   target:子进程要执行的可调用对象，默认值为None。
    #   name:进程名称，默认为None，如果设置为None，Python会自动分配名字
    #   args:给target传的位置参数(元组)
    #   kwargs: 给target传的关键字参数(字典)
    #   daemon: 标记进程是否为守护进程，取值为布尔值(默认为None，表示从创建方进程继承)
    p1 = Process(target=speak, name='说话进程', args=(666, 888), kwargs={'msg': '尚硅谷'})
    p2 = Process(target=study)

    print(p1.name)
    print(p2.name)

    p1.start()
    p2.start()
    print('结尾')
