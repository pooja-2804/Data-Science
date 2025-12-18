# 1. DICTIONARY

# Dictionary creation
d = {1: 123, "obj": "Table", "mark": 9.5}
print(d[1])

# get() METHOD

# Without default
print(d.get(2))           # Returns None

# With default
print(d.get(2, "Key Not Found"))

# ADD / UPDATE VALUES

# Single key-value update
d[(1, 2, 3)] = "This is tuple"

# Multiple key-value update
d.update({"up": 100, "up2": 200})
print(d)

# DELETE OPERATIONS

dict2 = {1: 'a', 2: 'b', 3: 'c'}
dict2[18] = 'r'

dict2.pop(3)          # Remove using key
del dict2[1]          # Delete using del
print(dict2)

# Clear dictionary
dict2.clear()
print(dict2)

# DICTIONARY METHODS

sample = {1: 'a', 2: 'b', 3: 'c'}

print(sample.keys())
print(sample.values())

for k in sample.keys():
    print("Key:", k)

for v in sample.values():
    print("Value:", v)

for k, v in sample.items():
    print(k, "-", v)

# Remove last inserted item
sample.popitem()
print(sample)

# fromkeys()

keys = ['a', 'b', 'c', 'd']
dict3 = dict.fromkeys(keys, 0)
print(dict3)

# 2. DICTIONARY – REAL USE (LeetCode Logic)

def majorityElement(nums):
    d = dict.fromkeys(nums, 0)
    for i in nums:
        d[i] += 1
    return max(d.values())

print(majorityElement([3, 2, 3]))

# 3. MATCH STATEMENT (REVISION)

day = 2

match day:
    case 1:
        print("Monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case 4:
        print("Thursday")
    case 5:
        print("Friday")

# 4. ITERATOR

words = ["Python", "Friend", "Language"]

my_iter = iter(words)

print(next(my_iter))
print(next(my_iter))
print(next(my_iter))

# 5. MODULE & IMPORT

"""
MODULE:
A module is a Python file containing functions or variables.
Example: hi.py
"""

# Import full module
import hi
hi.Srimathi()

# Import with alias
import hi as a
a.confidential()

# Import specific function
from hi import Srimathi
Srimathi()

# Import everything (not recommended for large projects)
from hi import *
fun(10, 20)
confidential()

# END OF FILE