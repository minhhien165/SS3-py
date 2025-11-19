# Cú pháp khai báo hàm
def printHello():
    print("Hello World")


# Hàm có tham số truyền vào
def total(firstNumber=10, secondNumber=20):
    """_summary_

    Args:
        firstNumber (_int_): _Số nguyên thứ nhất_
        secondNumber (_int_): _Số nguyên thứ 2_

    Returns:
        _int_: _Tổng của 2 số nguyên_
    """
    print(f"First number - Second number: {firstNumber} {secondNumber}")
    return firstNumber + secondNumber


# Type hints:
def getName(name: str) -> str:
    return 10


# Hàm lambda
# transferNumber = lambda a, b: a * 10 + b * 20 


printHello()
print(total())
print(total(30))
print(f"getName: {getName("nam")}")


