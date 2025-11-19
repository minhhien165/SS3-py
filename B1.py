# B1
a = int(input("Nhập số nguyên 1: "))
b = int(input("Nhập số nguyên 2: "))

def sub(a: int, b: int):
    return a - b

def mul(a: int, b:int):
    return a * b

print(f"hiệu của hai số nguyên {sub(a, b)}")
print(f"tích của hai số nguyên {mul(a, b)}")