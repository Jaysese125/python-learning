# What Are Dictionaries, and How Do They Work?

In Python, dictionaries are built-in data structures that store collections of **key–value pairs**. They work like a real dictionary: you look up a key (word) to get its value (meaning).

Use a dictionary when you need to **associate values with unique keys** — for fast lookups and for structured data.

## Dictionary Syntax

```python
dictionary = {
    key1: value1,
    key2: value2
}
```

- Curly braces `{}` wrap the dictionary.
- Each entry is `key: value`.
- Entries are separated by commas.
- **Keys must be unique.** Strings are the most common keys; numbers and tuples of strings/numbers are also valid.
- **Values can repeat** and can be any data type.

### Example

```python
pizza = {
    'name': 'Margherita Pizza',
    'price': 8.9,
    'calories_per_slice': 250,
    'toppings': ['mozzarella', 'basil']
}
```

### Using the `dict()` constructor

`dict()` builds a dictionary from a sequence of `(key, value)` tuples:

```python
pizza = dict([
    ('name', 'Margherita Pizza'),
    ('price', 8.9),
    ('calories_per_slice', 250),
    ('toppings', ['mozzarella', 'basil'])
])
```

## Accessing Dictionary Values

Use **bracket notation**:

```python
dictionary[key]
```

```python
pizza['name']    # 'Margherita Pizza'
```

## Updating Dictionary Values

Assign to a key with `=`:

```python
pizza['name'] = 'Margherita'
print(pizza['name'])   # 'Margherita'
```

- If the key **exists**, its value is overwritten.
- If the key **doesn't exist**, a new key–value pair is added.
- In Python 3.7+, dictionaries **preserve insertion order**.

## Dictionary Methods

### `.get(key, default)`
Retrieves the value for `key`. If the key doesn't exist, returns `default` instead of raising `KeyError`.

```python
pizza.get('toppings', [])    # ['mozzarella', 'basil']
pizza.get('tires', [])       # []  — default returned because key missing
```

Compare:
```python
pizza['tires']   # KeyError: 'tires'
```

### `.keys()` and `.values()`
Return **view objects** with all keys and all values respectively.

```python
pizza.keys()
# dict_keys(['name', 'price', 'calories_per_slice', 'toppings'])

pizza.values()
# dict_values(['Margherita', 8.9, 250, ['mozzarella', 'basil']])
```

A view object lets you see the dictionary's contents **without creating a copy**.

### `.items()`
Returns a view of all `(key, value)` pairs.

```python
pizza.items()
# dict_items([('name', 'Margherita'), ('price', 8.9),
#             ('calories_per_slice', 250), ('toppings', ['mozzarella', 'basil'])])
```

### `.clear()`
Removes **all** key–value pairs. Returns `None`.

```python
pizza.clear()
```

### `.pop(key, default)`
Removes the key–value pair with `key` and **returns its value**.
- If `key` doesn't exist and a `default` is given → returns `default`.
- If `key` doesn't exist and no `default` is given → raises `KeyError`.

```python
pizza.pop('price', 10)      # returns the price value
pizza.pop('total_price')    # KeyError
```

### `.popitem()`
In Python 3.7+, removes the **last inserted** item (LIFO order).

```python
pizza.popitem()
```

### `.update(other_dict)`
Merges another dictionary into this one.
- Common keys → values overwritten.
- New keys → added.

```python
pizza.update({ 'price': 15, 'total_time': 25 })
```

Result:
```python
{
    'name': 'Margherita Pizza',
    'price': 15,
    'calories_per_slice': 250,
    'toppings': ['mozzarella', 'basil'],
    'total_time': 25
}
```

## Quick Summary

| Method | What it does | Returns |
|---|---|---|
| `d[k]` | Access value | Value (KeyError if missing) |
| `d[k] = v` | Update / add | None |
| `d.get(k, default)` | Safe access | Value or default |
| `d.keys()` | All keys | View object |
| `d.values()` | All values | View object |
| `d.items()` | All (k, v) pairs | View object |
| `d.clear()` | Empty dict | None |
| `d.pop(k, default)` | Remove + return value | Value or default |
| `d.popitem()` | Remove last inserted | (k, v) tuple |
| `d.update(other)` | Merge another dict | None |

## Knowledge Check

**Q: How are elements primarily organized and accessed in a Python dictionary?**  
A: Using **key–value pairs**, where keys are unique.

**Q: What makes a Python dictionary different from a list or tuple?**  
A: It allows **fast lookups using keys**.

**Q: Which method retrieves a value by key without removing it, and provides a default if the key is missing?**  
A: `.get()`
