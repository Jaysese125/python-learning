# What Are List Comprehensions and What Are Some Useful Functions to Work with Lists?

## The Old Way: Loop + Append
For the past few lessons, you have been getting comfortable working with loops like this:

```python
even_numbers = []

for num in range(21):
    if num % 2 == 0:
        even_numbers.append(num)

print(even_numbers)
```

This creates an empty list, loops through numbers 0–20, checks if each number is even, and appends it if so. It works, but it is verbose.

## What Is List Comprehension?
List comprehension lets you create a new list in a **single line** by combining a loop and condition directly within square brackets.

```python
even_numbers = [num for num in range(21) if num % 2 == 0]
print(even_numbers)
```

This is shorter and often easier to read once you are used to the syntax.

### Using Conditional Expressions in List Comprehensions
You can also use a full `if ... else` expression inside the comprehension. Notice the order is different from a normal `if` filter:

```python
numbers = [1, 2, 3, 4, 5]
result = [(num, 'Even') if num % 2 == 0 else (num, 'Odd') for num in numbers]
print(result)
# [(1, 'Odd'), (2, 'Even'), (3, 'Odd'), (4, 'Even'), (5, 'Odd')]
```

**Rule of thumb:**
- `if` **at the end** → filters items out.
- `if ... else` **before the `for`** → transforms items.

## Filtering Lists with `filter()`
The `filter()` function selects elements from an iterable that meet a condition. It takes a **function** and an **iterable**:

```python
words = ['tree', 'sky', 'mountain', 'river', 'cloud', 'sun']

def is_long_word(word):
    return len(word) > 4

long_words = list(filter(is_long_word, words))
print(long_words) # ['mountain', 'river', 'cloud']
```

`filter()` returns a filter object, so you must wrap it in `list()` to see the result.

## Transforming Lists with `map()`
The `map()` function applies a function to **every** element of an iterable:

```python
celsius = [0, 10, 20, 30, 40]

def to_fahrenheit(temp):
    return (temp * 9/5) + 32

fahrenheit = list(map(to_fahrenheit, celsius))
print(fahrenheit) # [32.0, 50.0, 68.0, 86.0, 104.0]
```

### filter() vs map()
Both take a function and an iterable, but they behave differently:

```python
numbers = [1, 2, 3, 4, 5]

def less_than_three(num):
    return num < 3

# filter() keeps only items where the function returns True
print(list(filter(less_than_three, numbers)))  # [1, 2]

# map() applies the function to every item and returns each result
print(list(map(less_than_three, numbers)))     # [True, True, False, False, False]
```

**Summary:**
- `filter()` → *keep or drop* items based on truthiness.
- `map()` → *transform* each item into something else.

## Adding Up Values with `sum()`
The `sum()` function adds all numbers in an iterable:

```python
numbers = [5, 10, 15, 20]
total = sum(numbers)
print(total) # 50
```

You can pass a `start` value that is added to the total:

```python
total = sum(numbers, 10)         # positional
total = sum(numbers, start=10)   # keyword (more explicit)
print(total) # 60
```

## ⚠️ Watch Out: Don't Shadow Built-ins
If you accidentally name a variable `sum`, you overwrite the built-in `sum()` function and get:

```
TypeError: 'list' object is not callable
```

The fix is to `del sum` (or simply rename the variable). Avoid naming variables `sum`, `list`, `map`, `filter`, `str`, `int`, `type`, `id`, `max`, `min`, `input`.
