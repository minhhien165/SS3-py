# B3
number = int(input("Nhập 1 số nguyên dương: "))

def fac(number: int):
    x = 1
    for i in range(1, number + 1):
        x *= i
    return x


if number <= 0:
    print("Nhập số nguyên dương: ")
else:
    print(f"giá trị giai thừa của số {number}: {fac(number)}")
