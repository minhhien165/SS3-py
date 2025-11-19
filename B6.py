# B6
number = int(input("Nhập 1 số nguyên"))

def sum(number: int):
    total = 0
    a = number
    if number < 0:
        a = -number
    b = str(a)
    for i in range(0, len(b)):
        total += int(b[i])
    return total

if number == 0:
    print("tổng các chữ số trong số nguyên 0 = 0")
else:
    print(f"tổng các chữ số trong số nguyên {number} = {sum(number)}")
