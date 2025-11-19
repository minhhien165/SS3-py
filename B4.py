# B4
radius = float(input("Nhập bán kính hình tròn"))

def circle_area(radius: float):
    return 3.14159 * radius * radius

if radius <= 0:
    print("bán kính hình tròn phải > 0")
else:
    print(f"Diện tích hình tròn: {circle_area(radius)}")
