# ==========================================
# 1. Creating Tuples vs Lists
# ==========================================
cars_tuple = ('Galant', 2003, 'Shark')
print("Tuple:", cars_tuple)

cars_list = ['Galant', 2003, 'Shark']
print("List:", cars_list)

# In tuples, parentheses are optional
cars_tuple_no_parens = 'Galant', 2003, 'Shark'
print("Tuple (no parens):", cars_tuple_no_parens)

# Single element List
cars_list_a = ['Galant']
print("Single element list:", cars_list_a)

# Single element Tuple (REQUIRES A TRAILING COMMA)
cars_tuple_a = 'Galant',
print("Single element tuple:", cars_tuple_a)
print(type(cars_tuple_a)) # <class 'tuple'>
print(isinstance(cars_tuple_a, tuple)) # True

# Without the comma, it is not a tuple, just a string
cars_tuple_b = ('Galant')
print("Without comma:", cars_tuple_b)
print(type(cars_tuple_b)) # <class 'str'>

# ==========================================
# 2. Immutability
# ==========================================
# Tuples cannot be changed, but lists can be changed
cars_list[0] = 'Lancer'
print("\nChanged list:", cars_list) # ['Lancer', 2003, 'Shark']

# cars_tuple[0] = 'Lancer'
# This will raise a TypeError because tuples are immutable

# ==========================================
# 3. Accessing Elements
# ==========================================
print("\nIndex 0:", cars_tuple[0]) # Galant
print("Last item:", cars_tuple[-1]) # Shark

# ==========================================
# 4. Constructors
# ==========================================
car_brand = 'Nissan'
print("\nList from string:", list(car_brand))
print("Tuple from string:", tuple(car_brand))

# ==========================================
# 5. The `in` Operator
# ==========================================
print("\n'Galant' in list:", 'Galant' in cars_list)
print("'Galant' in tuple:", 'Galant' in cars_tuple)

# ==========================================
# 6. Unpacking Tuples
# ==========================================
brand, year, model = cars_tuple
print("\nUnpacked:", brand, year, model)

# Unpacking with *
brand, *rest = cars_tuple
print("First item:", brand)
print("Remaining items:", rest)

# Simultaneous Assignment / Swapping
first, second = 10, 20
first, second = second, first
print("\nSwapped:", first, second)

# ==========================================
# 7. Returning Tuples from Functions
# ==========================================
def get_car_info():
    return 'Galant', 2003, 'Shark'

brand, year, model = get_car_info()
print("\nReturned from function:", brand, year, model)

# ==========================================
# 8. Slicing Tuples
# ==========================================
print("\nSlice [0:2]:", cars_tuple[0:2]) # ('Galant', 2003)

# ==========================================
# 9. Lexicographical Comparison
# ==========================================
# Compares first elements, if equal, moves to next, etc.
tuple1 = (1, 2, 3)
tuple2 = (1, 2, 4)
print("\ntuple1 < tuple2:", tuple1 < tuple2) # True (3 is less than 4)

# If an earlier element determines the result, it won't compare the rest
tuple3 = (1, 2, 'three')
tuple4 = (3, 2, 1)
print("tuple3 < tuple4:", tuple3 < tuple4) # True (1 is less than 3, so it stops)

# Cannot compare different types (e.g., int vs str)
# print((1, 3) < (1, 'five')) # TypeError

# ==========================================
# 10. Deleting Tuples
# ==========================================
# You cannot delete an element from a tuple
# del cars_tuple[0] # TypeError

# But you can delete the entire tuple
del cars_tuple
# print(cars_tuple) # NameError: name 'cars_tuple' is not defined