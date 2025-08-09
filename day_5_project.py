import random
letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q',
           'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q',
           'R', 'S', 'T', 'U', 'V', 'W', 'X', 'Y', 'Z']
numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
symbols = ['!', '#', '$', '%', '&', '*', '(', ')', '+']
print("Welcome to PyPassword Generator! ")
nr_letters = int(input("How many letters would you like in your password? \n"))
nr_numbers = int(input(f"How many numbers would you like in your password? \n"))
nr_symbols = int(input(f"How many symbols would you like in your password? \n"))
a = 0
c = 0
b = 0
d = ''
e = ''
f = ''
for letter in letters:
    n = random.choice(letters)
    a = a + len(n)
    d += n  
    if a == nr_letters:
        break
for number in numbers:
    m = random.choice(numbers)
    b = b + len(m)
    e += m  
    if b == nr_numbers:
        break
for symbol in symbols:
    k = random.choice(symbols)
    c = c + len(k)
    f += k 
    if c == nr_symbols:
        break
g = (d + e + f)
char_list = list(g)
random.shuffle(char_list)
result = ''.join(char_list)
print(f"Your password is : {result}")
"""
random_goal = random.randint(0, 2)
while random_goal != 1:
    print(random_goal)
"""


    
    

        
     
    