print("Welcome to Average Student Height Calculator")
student_heights = input("Input a list of student height ").split()
for n in range(0, len(student_heights)):
    student_heights[n] = int(student_heights[n])
print(student_heights)
result = 0
for n in student_heights:
    result = result + n
print(result)
no_student = 0
for x in student_heights:
    no_student += 1
print(no_student)
average_height = round(result / no_student)
print(average_height)












        #160 165 170 175 180 185