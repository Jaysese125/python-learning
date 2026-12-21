# Is a dictionary like a class? No.
# A class is a blueprint for creating objects.
# A dictionary is a built-in mapping type: it stores key -> value pairs.
# It's closer to a list, except you look values up by KEY instead of by INDEX.

car = {
    'brand': 'Mitsubishi',
    'model': 'Galant',
    'year': 2003,
    'variant': 'GT-A',
    'other_models': ['Lancer', 'Evo']
}
print(car)


# Using the dict() constructor — pass a list of (key, value) tuples
car_dict = dict([
    ('brand', 'Mitsubishi'),
    ('model', 'Galant'),
    ('year', 2003),
    ('variant', 'GT-A'),
    ('other_models', ['Lancer', 'Evo'])
])


# Accessing dictionary values with bracket notation
# dictionary[key]
print(car['brand'], car_dict['model'])


# Updating dictionary values
# dictionary[key] = new value
car['year'] = 2004
print(car['year'])  # 2003 -> now 2004


# Accessing dictionary values safely with .get()
# dictionary.get(key, default)
# Uncommenting the next line would raise KeyError because 'tires' doesn't exist:
# print(car['tires'])

print(car.get('tires', []))     # Key doesn't exist -> returns default (empty list)
print(car.get('variant', []))   # Key exists -> returns its value ('GT-A')


# .keys() and .values() — view objects, not copies
print(car.keys())
print(car.values())
# dict_keys(['brand', 'model', 'year', 'variant', 'other_models'])
# dict_values(['Mitsubishi', 'Galant', 2004, 'GT-A', ['Lancer', 'Evo']])


# .items() — view of (key, value) pairs
print(car.items())
# dict_items([('brand', 'Mitsubishi'), ('model', 'Galant'), ('year', 2004),
#             ('variant', 'GT-A'), ('other_models', ['Lancer', 'Evo'])])


# .clear() — empties the dictionary in place, returns None
print(car.clear())   # None
# NOTE: after this, `car` is an empty dict — no keys left in it.


# .pop(key, default) — removes the key and returns its value
print(car_dict)
# {'brand': 'Mitsubishi', 'model': 'Galant', 'year': 2003,
#  'variant': 'GT-A', 'other_models': ['Lancer', 'Evo']}

print(car_dict.pop('variant'))  # 'GT-A' — popped, so it's gone from the dict
print(car_dict)
# {'brand': 'Mitsubishi', 'model': 'Galant', 'year': 2003,
#  'other_models': ['Lancer', 'Evo']}


# Popping a non-existent key WITH a default — returns the default, no error
print(car_dict.pop('variant', 'V6'))   # 'V6'


# Re-adding 'variant' then using .popitem()
# In Python 3.7+, .popitem() removes the LAST inserted item.
car_dict['variant'] = 'GT-A'
print(car_dict)        # 'variant': 'GT-A' is now back (and last)

car_dict.popitem()     # removes the last inserted item — 'variant' again
print(car_dict)        # 'variant' is gone again


# .update() — merges another dict into this one.
# Existing keys get overwritten; new keys are added.
car_dict.update({
    'year': 2004,       # 'year' exists -> overwritten (2003 -> 2004)
    'variant': 'GT-A'   # 'variant' was popped -> added as a new key
})
print(car_dict)
# {'brand': 'Mitsubishi', 'model': 'Galant', 'year': 2004,
#  'other_models': ['Lancer', 'Evo'], 'variant': 'GT-A'}
