#print("Adding numbrs from 1 to 100")
#total_number = 0
#for number in range(1, 101):
 #   total_number += number
#print(total_number)
print("Adding even numbrs from 1 to 100")
total_number = 0
for number in range(1, 101, 2):
    if number % 2 == 1: 
        total_number += (number + 1)
print(total_number) 
    