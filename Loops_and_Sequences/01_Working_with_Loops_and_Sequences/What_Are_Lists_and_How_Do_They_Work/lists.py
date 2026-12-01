# Working with Lists

# Creating a list
galant_ver = ['E30', 'Rayban', 'Shark']

# Accessing list elements using positive and negative indexing
print(galant_ver[2])
print(galant_ver[-1])

# Converting a string into a list
shark_ver = 'GT-A'
print(list(shark_ver))

# An integer is not iterable, so convert it to a string first
number = 121212
print(list(str(number)))

# Getting the number of items in a list
print(f'Items in list: {len(galant_ver)}')
print(galant_ver)

# Changing an item in a list
galant_ver[1] = 'E50'
print(galant_ver)

# Deleting an item from a list
del galant_ver[1]
print(galant_ver)

# Checking if an item exists in a list
print(f"'Shark' in galant_ver: {'Shark' in galant_ver}")

# Creating a nested list and accessing its elements
galant_engines = ['MPI', 'GDI', ['VR-4', 'V6'], 'TDI']

print(galant_engines[2][1])
print(galant_engines[2])

# Converting a string into a list using split()
# The space character is used as the separator
car_info = 'Mitsubishi Galant Shark GT-A'
car_info_list = car_info.split(' ')
print(car_info_list)

# Changing items in the list
car_info_list[2] = 'Rayban'
car_info_list[-1] = 'MPI'
print(car_info_list)

# Assigning one list element to a variable
brand = car_info_list[0]
print(brand)

# Unpacking a list into separate variables
brand, model, version, engine = car_info_list

print(brand)
print(model)
print(version)
print(engine)

# Using * to collect the remaining items
brand, model, *rest = car_info_list

print(brand)
print(model)
print(rest)

# Unpacking requires the correct number of values.
# If there are more variables than list items, Python raises a ValueError.
# Example:
# brand, model, version, engine, year = car_info_list
# ValueError: not enough values to unpack (expected 5, got 4)

# Slicing a list
print(car_info_list[0:4])   # First four items
print(car_info_list[1:3])   # Second and third items
print(car_info_list[::2])   # Every second item
print(car_info_list[1:4:2]) # Second and fourth items

# Slice syntax: [start:stop:step]