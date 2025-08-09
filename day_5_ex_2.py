print("Welcome to Highest Student Score Selector")
student_scores = input("Input a list of student score ").split()
for n in range(0, len(student_scores)):
    student_scores[n] = int(student_scores[n])
print(student_scores)
max_score = student_scores[n]
for score in student_scores[0:]:
    if score > max_score:
        max_score = score
print(max_score)


        #78 65 89 86 55 91 64
