# Looping Over a Dictionary

cars = {
    "Galant": "Mitsubishi",
    "Skyline": "Nissan",
    "Civic": "Honda",
    "Corolla": "Toyota",
}


# Using .values(), .keys(), and .items()
print(cars.values())
print(cars.keys())
print(cars.items())


# Looping over values
for brand in cars.values():
    print(brand)


# Looping over keys
for model in cars.keys():
    print(model)

# Looping directly over a dictionary also iterates over its keys.
for model in cars:
    print(model)


# Looping over key-value pairs
for item in cars.items():
    print(item)

# Unpacking each pair into separate variables
for model, brand in cars.items():
    print(brand, model)


# Updating every value in a dictionary
add_three = {
    "first_num": 3,
    "second_num": 6,
    "third_num": 9,
}

for key, number in add_three.items():
    add_three[key] = number + 3

print(add_three)
# {'first_num': 6, 'second_num': 9, 'third_num': 12}


# Using enumerate() with dictionary keys
for item in enumerate(cars.keys()):
    print(item)

for index, model in enumerate(cars):
    print(index, model)


# Using enumerate() with dictionary values
for item in enumerate(cars.values()):
    print(item)

for index, brand in enumerate(cars.values()):
    print(index, brand)


# Using enumerate() with key-value pairs
for item in enumerate(cars.items()):
    print(item)

# Unpacking the counter, key, and value
for index, (model, brand) in enumerate(cars.items()):
    print(index, model, brand)


# Customizing enumerate()'s starting count
for index, brand in enumerate(cars.values(), 1):
    print(index, brand)
