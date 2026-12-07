# 1. 自定义异常
class AgeError(Exception):
    """年龄不合法自定义异常"""
    pass


def check_age(age):
    if age < 0:
        # 2. 主动抛出异常
        raise AgeError("年龄不能是负数")
    if age > 120:
        raise AgeError("年龄太大了")
    return age


if __name__ == "__main__":
    try:
        num = int(input("请输入年龄："))
        res = check_age(num)
        print(f"合法年龄：{res}")
    except ValueError:
        # 捕获内置异常：转数字失败
        print("异常：输入不是整数")
    except AgeError as e:
        # 捕获自己定义的异常
        print(f"自定义异常：{e}")
    except Exception as e:
        # 兜底，捕获其他所有异常
        print(f"其他未知异常：{e}")
    else:
        # 没有异常的时候执行
        print("程序正常运行，没有报错")
    finally:
        # 无论是否异常，一定会执行
        print("===== 年龄校验结束 =====")


# 抛出异常
def int_add(x, y):
    if isinstance(x, int) and isinstance(y, int):
        return x + y
    else:
        raise TypeError("参数类型错误")


print(int_add(1, 2))  # 3
print(int_add("1", "2"))  # TypeError: 参数类型错误


def int_add(x, y):
    assert isinstance(x, int) and isinstance(y, int), "参数类型错误"
    return x + y


print(int_add(1, 2))  # 3
print(int_add("1", "2"))  # AssertionError: 参数类型错误


class MyError(Exception):
    def __init__(self, value):
        self.value = value

    def __str__(self):
        return repr(self.value)


try:
    raise MyError(1)
except MyError as e:
    print("触发自定义异常:", e.value)
