# What Are Some Common Techniques to Loop Over a Dictionary?

A Python dictionary stores data as **key–value pairs**. A `for` loop can process its keys, values, or complete pairs.

The main methods are:
- `.keys()` — a view of the dictionary's keys.
- `.values()` — a view of its values.
- `.items()` — a view of its `(key, value)` pairs.

These are dynamic view objects, not ordinary lists.

## Example

```python
products = {
    "Laptop": 990,
    "Smartphone": 600,
    "Tablet": 250,
    "Headphones": 70,
}
```

## Looping Over Values

Use `.values()` when you only need the values:

```python
for price in products.values():
    print(price)
```

## Looping Over Keys

Use `.keys()` to explicitly loop over keys:

```python
for product in products.keys():
    print(product)
```

You can also loop directly over a dictionary. By default, this iterates over its keys:

```python
for product in products:
    print(product)
```

## Looping Over Key–Value Pairs

Use `.items()` when you need both the key and its value. Each item is a tuple:

```python
for item in products.items():
    print(item)
```

You can unpack each tuple into two loop variables. The key comes first, followed by the value:

```python
for product, price in products.items():
    print(product, price)
```

## Updating Values While Looping

Use the key to assign a new value to its dictionary entry. A 20% discount means keeping 80% of each price:

```python
for product, price in products.items():
    products[product] = round(price * 0.8)

print(products)
```

The rounded discounted prices are 792, 480, 200, and 56. This updates existing values without adding or removing keys.

## Using enumerate() to Track a Counter

Use `enumerate()` to get a counter along with each item. By default, counting starts at `0`:

```python
for index, product in enumerate(products):
    print(index, product)
```

Because iterating over a dictionary directly gives its keys, this is equivalent in purpose to `enumerate(products.keys())`.

You can also use `enumerate()` with values:

```python
for index, price in enumerate(products.values()):
    print(index, price)
```

Or with key–value pairs:

```python
for index, item in enumerate(products.items()):
    print(index, item)
```

To unpack the key and value as well:

```python
for index, (product, price) in enumerate(products.items()):
    print(index, product, price)
```

## Customizing the Starting Count

Pass a second argument to `enumerate()` to choose the starting number:

```python
for index, item in enumerate(products.items(), 1):
    print(index, item)
```

Now the counter starts at `1` instead of `0`.

## Quick Reference

| Technique | Use |
|---|---|
| `dictionary.values()` | Values only |
| `dictionary.keys()` | Keys only |
| `for key in dictionary` | Keys (default iteration) |
| `dictionary.items()` | Key–value pairs |
| `enumerate(iterable)` | Items with a counter starting at 0 |
| `enumerate(iterable, start)` | Items with a custom starting counter |

## Knowledge Check

1. **Which dictionary method gives access to key–value pairs in a loop?**  
   `.items()`

2. **With `enumerate(dictionary.items())`, what does the first loop variable represent?**  
   The index or count of the pair.

3. **Which method is used to iterate over only the keys?**  
   `.keys()` (or iterate over the dictionary directly).

## Key Takeaway

Use `.keys()` for keys, `.values()` for values, and `.items()` for both. Add `enumerate()` when you also need a counter.
