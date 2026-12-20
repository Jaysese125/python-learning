# What Are Ranges and How Can You Use Them in a Loop?

The `range()` function is used to generate a sequence of integers. 

## Basic Syntax
The basic syntax for the `range()` function is:
`range(start, stop, step)`

### The `stop` argument (Required)
The `stop` argument is an integer that represents the end point for the sequence of numbers being generated. **It is non-inclusive**, meaning the loop stops *before* it reaches this number.

```python
for num in range(3):
    print(num)
# Output: 0, 1, 2 (The number 3 is not included)
```

### The `start` argument (Optional)
If a `start` argument is not specified, the default is `0`. You can use the optional `start` argument to begin the sequence at a different number.

```python
for num in range(1, 5):
    print(num)
# Output: 1, 2, 3, 4
```

### The `step` argument (Optional)
By default, the sequence increments by `1`. You can change this using the optional `step` argument.

```python
# Generates even integers between 2 and 10
for num in range(2, 11, 2):
    print(num)
# Output: 2, 4, 6, 8, 10
```

## Decrementing Order (Negative Step)
If you want to generate a sequence of integers in decrementing order, you can use a negative integer for the `step` argument.

```python
for num in range(40, 0, -10):
    print(num)
# Output: 40, 30, 20, 10
```

## Converting a Range to a List
A range object is immutable. If you want to actually see the list of numbers generated (or manipulate them), you can pass the range to the `list()` constructor.

```python
numbers = list(range(2, 11, 2))
print(numbers) # [2, 4, 6, 8, 10]
```

## ⚠️ Important Errors to Avoid
1.  **No arguments:** If you don't provide any arguments to `range()`, you'll get a `TypeError: range expected at least 1 argument, got 0`.
2.  **Floats:** The `range()` function only accepts integers, not floats. If you try to pass floats (like `range(1.5, 5.5)`), you'll get a `TypeError: 'float' object cannot be interpreted as an integer`.
