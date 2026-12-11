import os
import time
from multiprocessing import Process, Lock
from multiprocessing.process import current_process

lock = Lock()

print(__name__)


# 定义一个speak函数，功能是:每隔一秒说话一次(一共说话10次)
def speak(Lock):
    for index in range(10):
        Lock.acquire()
        print('好好', end='')
        print('学习', end='')
        print('天天', end='')
        print('向上')
        Lock.release()
        time.sleep(1)


# 定义一个study 函数，功能是:每隔一秒学习一次(一共学习15次)
def study(Lock):
    for index in range(15):
        with Lock:
            print('A', end='')
            print('B', end='')
            print('C', end='')
            print('D')
        time.sleep(1)


if __name__ == '__main__':
    print(os.getpid())
    print('开头')

    p1 = Process(target=speak, args=(lock,))
    p2 = Process(target=study, args=(lock,))

    print(p1.name)
    print(p2.name)

    p1.start()
    p2.start()
    print('结尾')
