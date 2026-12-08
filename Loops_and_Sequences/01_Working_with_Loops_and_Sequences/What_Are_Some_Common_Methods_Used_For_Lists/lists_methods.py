# --- Adding Elements ---
print("--- Adding Elements ---")
cars = ["Galant", "Sentra", "Corolla", "Accord"]
cars.append("Astina")
print("After append:", cars) 

brands = ['Mitsubishi', 'Nissan', 'Toyota', 'Honda', 'Mazda']
cars.append(brands)
print("After appending a list (nested):", cars)

cars.extend(brands)
print("After extend (flattened):", cars)

cars.insert(2, "Dodge")
print("After insert at index 2:", cars)

print("\n--- Removing Elements ---")
# Removing the nested list and the extended elements we just added
cars.remove(['Mitsubishi', 'Nissan', 'Toyota', 'Honda', 'Mazda'])
cars.remove('Mitsubishi')
cars.remove('Nissan')
cars.remove('Toyota')
cars.remove('Honda')
cars.remove('Mazda')
print("After remove():", cars)

# pop() removes by index and returns the value
cars.pop(2)
print("After pop(2):", cars)

# pop() without an index removes the last item
cars.pop()
print("After pop() (last item):", cars)

# clear() empties the list
brands.clear()
print("After clear() on brands:", brands)

print("\n--- Sorting and Reversing ---")
cars.sort()
print("After sort() (in-place):", cars)

sorted_cars = sorted(cars)
print("Using sorted() (new list):", sorted_cars)

cars.reverse()
print("After reverse():", cars)

print("\n--- Finding Index ---")
print("Index of 'Corolla':", cars.index("Corolla"))