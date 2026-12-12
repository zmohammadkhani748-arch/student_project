from student import get_average, get_max, get_min, check_status

# لیست نمرات دانشجو
grades = [20, 18, 17, 15]

# گرفتن نام کاربر
name = input("Enter student name: ")

# فراخوانی توابع
average = get_average(grades)
highest = get_max(grades)
lowest = get_min(grades)
status = check_status(average)

print()
print(f"Student: {name}")
print(f"Avg = {average}")
print(f"Max = {highest}")
print(f"Min = {lowest}")
print(f"Status = {status}")
