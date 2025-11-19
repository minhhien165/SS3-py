# B5
year = int(input("Nhập năm: "))

def is_leap_year(year: int):
    if (year % 4 == 0 and year % 100 != 0) or year % 400 == 0:
        return True
    else:
        return False
    
if year <= 0:
    print("Nhập 1 năm")
elif is_leap_year(year):
    print(f"năm {year} là năm nhuận")
else:
    print(f"Năm {year} Không là năm nhuận")
