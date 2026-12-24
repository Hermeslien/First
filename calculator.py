"""小小的計算機，用來練習 PR、lint 與 CI。"""


def add(a, b):
    return a + b


def divide(a, b):
    if b == 0:
        raise ValueError("除數不能是 0")
    return a / b
