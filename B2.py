# B2
number = int(input("Nhập 1 số nguyên dương > 1: "))

def is_prime(x:int):
    for i in range(2, int(x**0.5)+1):
        if x % i == 0:
            return False
    return True   

if number <= 1:
    print("Nhập số nguyên dương > 1")
else:
    if is_prime(number):
        print(f"{number} là số nguyên tố")
    else:
        print(f"{number} không là số nguyên tố")
