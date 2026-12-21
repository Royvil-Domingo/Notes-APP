

failed = passed = 0
grades = []

num = int(input("Enter Number of grade: "))

for i in range(num):
    grades.append(int(input("Enter grade: ")))

for grade in grades:
    if grade >= 75:
        passed+=1
    else:
        failed+=1

for grade in grades:
    print(grade)
print("Number of Passed: ", passed)
print("Number of Failed: ", failed)
