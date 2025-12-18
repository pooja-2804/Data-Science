# LIST

# List creation
string_var = "Jayasrir"
list2 = ["leka", "sri"]

# Heterogeneous list
lst = ["String", 100, 123, 22.35, "preethi"]

# Replace element
lst[0] = string_var
print("After replacing:", lst)

# ADDING ELEMENTS

lst.append(100)           # Add at end
lst.insert(1, 200)        # Insert at index
lst.extend(list2)         # Add multiple values

print("After adding:", lst)

# DELETING ELEMENTS

lst.remove(100)           # Remove by value (first occurrence)
lst.pop(1)                # Remove by index
del lst[0]                # Delete by index

print("After deleting:", lst)

# Clear entire list
lst.clear()
print("After clear:", lst)

# LOOPING THROUGH LIST

sample_list = [10, 20, 30]
for i in sample_list:
    print(i)

# COPYING LIST

a = [1, 3, 2]
b = a.copy()      # Shallow copy
b[1] = 1

print("Original list:", a)
print("Copied list:", b)

# 2. TUPLE

# Tuple creation
t = (1, 2, 3)
print("Tuple:", t)

# Tuple unpacking
a, b, c = t
print("Unpacked values:", a, b, c)

# Tuple to list conversion
lst_from_tuple = list(t)
print("Tuple converted to list:", lst_from_tuple)

# 3. SET

# Set creation
s = {"V", (1, 2, 3)}
print("Initial Set:", s)

# ADDING ELEMENTS

s.add(200)                # Add single element
s.update([10, 20, 30])    # Add multiple elements

print("After adding:", s)

# DELETING ELEMENTS

# s.remove(123)           # Error if element not found
s.discard(123)            # No error if element not found

print("After discard:", s)

# SET OPERATIONS

s1 = {1, 3, 4}
s2 = {3, 5}

print("Difference:", s1.difference(s2))
print("Symmetric Difference:", s1.symmetric_difference(s2))

# 4. FROZENSET

fs = frozenset([1, 2, 3])
print("Frozenset:", fs)

# fs.add(4)  # ERROR: Frozenset is immutable

# END OF FILE