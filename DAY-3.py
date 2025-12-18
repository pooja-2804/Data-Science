# 1. FUNCTION WITH DEFAULT VALUE PARAMETER
def student(name="No Student Name"):
    print("Hello", name)

# Calling function
student()
student("pooja")

# 2. VARIABLE LENGTH PARAMETER (*args)
# Used when number of arguments is not fixed
def calc(*nums):
    print(nums)

calc(1, 2, 3)
calc(10, 20, 30, 40, 50)

# 3. VARIABLE LENGTH KEYWORD PARAMETER (**kwargs)
# Used when arguments are in key=value format
def details(**det):
    print(det)

details(a=1, b=2, c=3)
details(name="pooja", age=19, city="chennai")

# 4. KEYWORD ARGUMENT
# Passing arguments using parameter name
def voters(name, age):
    if age >= 18:
        print(name, "can Vote")
    else:
        print(name, "cannot Vote")

voters(age=18, name="pooja")
voters(name="leka", age=16)

# 5. LOCAL VARIABLE
def block(a):
    No_Of_Street = a   # Local Variable
    print("Local Variable:", No_Of_Street)

block(10)

# 6. GLOBAL VARIABLE
No_of_Street = 10     # Global Variable

def town(a):
    global No_of_Street
    No_of_Street = 20
    print(a, No_of_Street)
    No_of_Street = 100

town("chennai")
print("Global Variable after function call:", No_of_Street)

# 7. STRING INDEXING & SLICING (CONCEPT)
"""
Index Positions:
-6 -5 -4 -3 -2 -1
 v  i  c  k  e  y
 0  1  2  3  4  5
"""

Name = "vickey"

print(Name[0])       # v
print(Name[-1])      # y
print(Name[1:4])     # ick
print(Name[1:-2])    # ick

# 8. STRING METHODS
Name = "vickey vickey"

print(Name.upper())           # Convert to uppercase
print(Name.lower())           # Convert to lowercase
print(Name.strip())           # Remove spaces
print(Name.replace("v", "b")) # Replace character
print(Name.split(" "))        # Split into list
