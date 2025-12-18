"DAY 2:LOOPING STATEMENTS AND FUNCTIONS"
#for loop

for i in range(5):
    print("Hello", i)

#range()==(start,end,step)
#only end
for i in range(5):
    print(i)

#start,end
for i in range(1, 6):
    print(i)

#start,end,sep
for i in range(1, 10, 2):
    print(i)

#reverse loop
for i in range(10, 0, -1):
    print(i)

#for loop with string
name = "poojaf"
for ch in name:
    print(ch)

#for loop with list
students = ["viji", "lakshmi", "pooja", "Gopika"]
for student in students:
    print(student)

#sum of N numbers
n = int(input("Enter a number: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Sum is:", total)
#count vowels and constants
s = "kaviya"
vowels = ['a', 'e', 'i', 'o', 'u']
vow_count = 0
con_count = 0

for ch in s:
    if ch in vowels:
        vow_count += 1
    else:
        con_count += 1

print("Vowels:", vow_count)
print("Consonants:", con_count)

#prime num check

n = int(input("Enter a number: "))
flag = 1

for i in range(2, n):
    if n % i == 0:
        flag = 0
        break

result = ("Not Prime", "Prime")[flag == 1]
print(result)
#factorial of a NUM

x = int(input("Enter number: "))
fact = 1

for i in range(1, x + 1):
    fact *= i

print("Factorial:", fact)

count = 0
#COUNT numbers divisible by 3 0r 5(1-100)
for i in range(1, 101):
    if i % 3 == 0 or i % 5 == 0:
        count += 1

print("Count:", count)


#WHILE LOOP BASIC
i = 1
while i <= 5:
    print(i)
    i += 1
#whil with break and continue

mark = 100

while True:
    if mark == 50:
        print("Fail", mark)
        mark -= 10
        continue
    elif mark <= 0:
        break
    else:
        print("Hi", mark)
        mark -= 10

#nested loop
count = 0
for i in range(10):
    for j in range(10):
        count += 1
        print("Hi", count)

#match statement
choice = int(input("Enter choice (1–3): "))

match choice:
    case 1:
        print("Addition")
    case 2:
        print("Subtraction")
    case 3:
        print("Multiplication")
    case _:
        print("Invalid choice")


        #FUNCTIONS
  #takes nothing,returns nothing      

def fun():
    print("This is my function")

fun()

#takes something,return nothing

def fun(a):
    print("hi",a)
fun("pooja")
#takes nothing,returns something
def fun():
    return 5
a=fun()
print(a)
#takes something,return something
def add(a, b):
    return a + b
result = add(100, 20)
print(result)

