# --- 1. Tracking the Index of a for Loop Manually ---
kirito = ['Asuna', 'Sinon', 'Lizbeth']

for wife in kirito:
    print(wife)

# Using index variable and increment
index = 0
for wife in kirito:
    print(f'Index {index} and wife {wife}')
    index += 1

print("\n--- 2. Using the enumerate() Function ---")
# enumerate() returns an enumerate object
print(enumerate(kirito))
# Output: <enumerate object at 0x...>

print(type(enumerate(kirito)))  # <class 'enumerate'>
print(list(enumerate(kirito)))  # [(0, 'Asuna'), (1, 'Sinon'), (2, 'Lizbeth')]

# Checking the type of the elements inside the enumerate object
print(type(list(enumerate(kirito))))       # <class 'list'>
print(type(list(enumerate(kirito))[0]))    # <class 'tuple'>

print("\n--- 3. Using index and enumerate in a Loop ---")
for index, wife in enumerate(kirito):
    print(f'Index {index} and wife {wife}')
# Index 0 and wife Asuna
# Index 1 and wife Sinon
# Index 2 and wife Lizbeth

print("\n--- 4. With Start Argument ---")
for index, wife in enumerate(kirito, 1):
    print(f'Index {index} and wife {wife}')
# Index 1 and wife Asuna
# Index 2 and wife Sinon
# Index 3 and wife Lizbeth

print("\n--- 5. Using the zip() Function ---")
brand = ['Mitsubishi', 'Toyota', 'Nissan']
model = ['Galant', 'Corolla', 'Sentra']

print(zip(brand, model))
# Output: <zip object at 0x...>

print(type(zip(brand, model)))  # <class 'zip'>
print(list(zip(brand, model)))
# [('Mitsubishi', 'Galant'), ('Toyota', 'Corolla'), ('Nissan', 'Sentra')]

print("\n--- 6. Using zip() in a Loop ---")
for bra, mod in zip(brand, model):
    print(f'My Favorite Car is {bra} {mod}')
# My Favorite Car is Mitsubishi Galant
# My Favorite Car is Toyota Corolla
# My Favorite Car is Nissan Sentra