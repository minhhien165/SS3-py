# B8
number = int(input("Nhập 1 số nguyên dương N: "))

def perfect_num(number: int):
    num = 0
    for i in range(1, number):
        if number % i == 0:
            num += i
    if num == number:
        return True
    else:
        return False
    
if number < 0:
    print("Nhập N > 0")
elif perfect_num(number):
    print(f"{number} là số hoàn hảo")
else:
    print(f"{number} không là số hoàn hảo")

