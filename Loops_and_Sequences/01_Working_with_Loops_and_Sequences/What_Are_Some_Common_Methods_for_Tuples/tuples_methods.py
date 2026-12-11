# --- The count() Method ---
print("--- count() Method ---")
cars_tuple = ("Galant", "Sentra", "Corolla", "Accord", "Corolla")
print("Count of 'Corolla':", cars_tuple.count("Corolla")) 
# Output: 2

# If the element is not found, count() returns 0
print("Count of 'Astina':", cars_tuple.count("Astina"))
# Output: 0

# If no arguments are passed into the count() method, it will raise a TypeError:
# print(cars_tuple.count()) 
# Output: TypeError: tuple.count() takes exactly one argument (0 given)


# --- The index() Method ---
print("\n--- index() Method ---")
print("Index of 'Sentra':", cars_tuple.index("Sentra"))
# Output: 1

# If the specified item cannot be found, Python raises a ValueError
# print(cars_tuple.index("Astina"))
# Output: ValueError: tuple.index(x): x not in tuple

# Passing in an Optional Start Index
print("Index of 'Corolla' starting at index 3:", cars_tuple.index("Corolla", 3))
# Output: 4
# It starts searching at index 3, so 'Corolla' at index 2 is ignored.

# Passing in an Optional Start and Stop Index
print("Index of 'Corolla' between index 2 and 4:", cars_tuple.index("Corolla", 2, 4))
# Output: 2
# Starts at index 2, searches up to (but not including) index 4.


# --- The sorted() Function ---
print("\n--- sorted() Function ---")
# It will sort a tuple and return a NEW LIST
tuple_num = (3, 5, 9, 13, 17)
print("Sorted numbers:", sorted(tuple_num))
# Output: [3, 5, 9, 13, 17] (Notice the square brackets, it's a list now)

# Sorted Function with key argument
pets = ("Cat", "Snake", "Dog", "Spider")
print("Sorted pets by length:", sorted(pets, key=len))
# Output: ['Cat', 'Dog', 'Snake', 'Spider']

# Sorted Function with reverse argument
print("Sorted pets in reverse alphabetical order:", sorted(pets, reverse=True))
# Output: ['Spider', 'Snake', 'Dog', 'Cat']