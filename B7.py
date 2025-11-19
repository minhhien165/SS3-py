# B7
number = int(input("Nhập 1 số nguyên dương N: "))

def handleReverseTheNumber(number: int):
    number = str(number)
    reverseNumber = ""
    for i in range(len(number) - 1, -1, -1):
        reverseNumber += number[i]
    return reverseNumber

if number < 0:
    print("Nhập N > 0")
else:
    print(f"số đảo ngược của {number} = {handleReverseTheNumber(number)}")
