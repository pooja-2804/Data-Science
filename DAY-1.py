#PYTHON CLASS DAY-01
# 1. Normal Output
print("Hello World")

# 2. Multiple values output
print("Python", "Java", "C")

# 3. Output using sep
print("Python", "Java", "C", sep=" | ")

# 4. Output using end
print("Hello", end=" ")
print("World")

# 5. Formatted Output
name = "pooja"
age = 19
print("Name:", name, "Age:", age)

# 3. ALL TYPES OF INPUT

# 1. String Input
name = input("Enter your name: ")
print("Name:", name)

# 2. Integer Input
age =int(input("enter your age:"))
print("Age",age)
# 3. Float Input
salary = float(input("Enter your salary: "))
print("Salary:", salary)

# 4. Multiple Inputs in one line
a, b = input("Enter two numbers: ").split()
a = int(a)
b = int(b)
print("A:", a, "B:", b)
# 4. VARIABLES AND DATA TYPES

a = 10          # int
b = 10.5        # float
c = "Python"    # string
d = True        # boolean

print(a, type(a))
print(b, type(b))
print(c, type(c))
print(d, type(d))
# 5. TYPE CASTING
# IMPLICIT TYPE CONVERSION

x = 10      # int
y = 2.5     # float

result = x + y   # int + float → float
print(result)
print(type(result))

# EXPLICIT TYPE CONVERSIOn

a = "100"
b = "200"

print(a + b)     # string concatenation

a = int(a)
b = int(b)

print(a + b)     # integer addition

# Explicit conversions
print(int(5.8))
print(float(10))
print(str(100))


# 6. OPERATORS


# Arithmetic Operators
a = 10
b = 3

print("Add:", a + b)
print("Sub:", a - b)
print("Mul:", a * b)
print("Div:", a / b)
print("Mod:", a % b)
print("Power:", a ** b)
print("Floor:", a // b)

# Relational Operators
print(a > b)
print(a < b)
print(a == b)
print(a != b)

# Logical Operators
x = True
y = False

print(x and y)
print(x or y)
print(not x)


# 7. TERNARY OPERATOR

# Syntax:
# value_if_true if condition else value_if_false

num = int(input("Enter a number: "))

result = "Even" if num % 2 == 0 else "Odd"
print(result)

# Example 2
age = int(input("Enter age: "))
status = "Eligible to Vote" if age >= 18 else "Not Eligible"
print(status)

# 8. CONDITIONAL STATEMENTS


marks = int(input("Enter marks: "))

if marks >= 90:
    print("Grade A")
elif marks >= 75:
    print("Grade B")
elif marks >= 60:
    print("Grade C")
else:
    print("Fail")

# Program 1: Positive or Negative
num = int(input("Enter number: "))

if num > 0:
    print("Positive")
else:
    print("Negative")

# Program 2: Largest of Two Numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

print("A is greater" if a > b else "B is greater")

# Program 3: Simple Calculator
a = int(input("Enter number 1: "))
b = int(input("Enter number 2: "))

print("Addition:", a + b)
print("Subtraction:", a - b)
print("Multiplication:", a * b)
print("Division:", a / b)


