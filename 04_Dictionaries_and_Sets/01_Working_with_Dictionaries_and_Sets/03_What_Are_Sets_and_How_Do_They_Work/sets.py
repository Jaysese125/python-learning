# What Are Sets, and How Do They Work?

# Comparing common Python data structures
my_list = ["a", "b", "c"]
my_tuple = ("a", "b", "c")
my_dictionary = {"a": 1, "b": 2, "c": 3}
my_set = {"a", "b", "c"}

print(type(my_list))
print(type(my_tuple))
print(type(my_dictionary))
print(type(my_set))

# Sets are unordered. Do not rely on their iteration order.
for letter in my_set:
    print(letter)

# Creating an empty set and an empty dictionary
empty_set = set()
empty_dictionary = {}

print(type(empty_set))
print(empty_set)  # set()
print(type(empty_dictionary))
print(empty_dictionary)  # {}

# Adding elements to a set
cars = {"Galant", "Sentra", "Corolla", "Civic"}

cars.add("M3")
print(cars)

cars.add("Civic")  # Duplicate values are not added
print(cars)

# Removing elements from a set
cars.remove("M3")  # Raises KeyError if the element is absent
cars.discard("M3")  # Does not raise an error if the element is absent

cars.clear()  # Removes every element
print(cars)  # set()

# Comparing sets
superset = {1, 2, 3, 4, 5}
subset = {1, 2, 3}

print(superset.issuperset(subset))  # True
print(superset.issubset(subset))  # False
print(subset.issubset(superset))  # True
print(subset.issuperset(superset))  # False

# .isdisjoint() is True when two sets have no elements in common.
print(superset.isdisjoint(subset))  # False: both sets contain 1, 2, and 3

# Set operators
new_set = {1, 2, 3}

# Union (|): all unique elements from both sets
print(my_set | new_set)

# Intersection (&): elements found in both sets
print(superset & subset)  # {1, 2, 3}

# Difference (-): elements in the left set but not the right set
print(superset - subset)  # {4, 5}
print(subset - superset)  # set()

# Symmetric difference (^): elements in either set, but not both
print(superset ^ subset)  # {4, 5}
print(subset ^ superset)  # {4, 5}

combined_set = my_set | new_set
print(superset ^ combined_set)

# Compound assignment operators update the set on the left.
# |= union, &= intersection, -= difference, ^= symmetric difference

cars = {"Galant", "Sentra", "Corolla", "Civic"}

combined_set |= cars  # Add all unique elements from cars
print(combined_set)

combined_set -= cars  # Remove elements that are in cars
print(combined_set)

combined_set -= my_set  # Remove elements that are in my_set
print(combined_set)

# Checking whether an element is in a set
print("a" in combined_set)  # False
