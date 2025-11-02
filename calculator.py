"""简单交互式计算器

提供加、减、乘、除四则运算。将交互逻辑封装在 main() 中，并提供可直接导入调用的函数。
"""

from typing import Union


def add(x: float, y: float) -> float:
    return x + y


def subtract(x: float, y: float) -> float:
    return x - y


def multiply(x: float, y: float) -> float:
    return x * y


def divide(x: float, y: float) -> float:
    if y == 0:
        raise ZeroDivisionError("除数不能为零")
    return x / y


def _get_float(prompt: str) -> float:
    """不断提示直到用户输入可转换为浮点数的值。"""
    while True:
        s = input(prompt)
        try:
            return float(s)
        except ValueError:
            print("无效数字，请重新输入。")


def calculate(choice: str, x: float, y: float) -> Union[float, str]:
    """根据 choice 执行计算并返回结果或错误信息（用于 CLI）。"""
    try:
        if choice == '1':
            return add(x, y)
        if choice == '2':
            return subtract(x, y)
        if choice == '3':
            return multiply(x, y)
        if choice == '4':
            return divide(x, y)
        raise ValueError("无效操作")
    except ZeroDivisionError as e:
        return f"错误：{e}"


def main() -> None:
    """交互式主循环。"""
    while True:
        print("\n简单计算器")
        print("1. 加法")
        print("2. 减法")
        print("3. 乘法")
        print("4. 除法")
        print("5. 退出")

        choice = input("请选择操作（1-5）：")

        if choice == '5':
            print("感谢使用！再见！")
            break

        if choice in ('1', '2', '3', '4'):
            num1 = _get_float("请输入第一个数字：")
            num2 = _get_float("请输入第二个数字：")
            result = calculate(choice, num1, num2)
            print(f"结果: {result}")
        else:
            print("无效的输入，请重试！")


if __name__ == '__main__':
    main()