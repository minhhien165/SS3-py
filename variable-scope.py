# phạm vi của biến
x = 5


def getNumber():
    global x
    x = 10
    print(f"x = {id(x)}")


getNumber()
print(f"x ngoài {id(x)}")


# HOF (Higher Order Function)
def outer():
    y = 10

    def inner():
        
        nonlocal y
        y = 80
    
    inner()

    print(f"y = {y}")


outer()