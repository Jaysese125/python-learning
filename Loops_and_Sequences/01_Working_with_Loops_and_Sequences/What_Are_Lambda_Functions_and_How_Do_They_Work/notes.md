# What Are Lambda Functions and How Do They Work?

Throughout the previous lessons, you have been defining functions using the `def` keyword:

```python
def square(num):
    return num ** 2

print(square(4))  # 16
```

But when working with higher-order functions like `map()` and `filter()`, you can use an **anonymous inline function** — this is where `lambda` functions come in.

## Basic Syntax
Here is the `square()` function refactored into a lambda function:

```python
lambda num: num ** 2
```

A lambda has no name. The syntax is `lambda parameters: expression`. There is no `return` keyword — the expression is automatically returned.

## Using Lambda with `filter()`
Lambda functions are most useful when passed directly into higher-order functions:

```python
numbers = [1, 2, 3, 4, 5]

even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # [2, 4]
```

Here, `lambda x: x % 2 == 0` is passed as the filter function. It does not need a name because it is only used in this one place.

## Best Practices

### ❌ Don't assign a lambda to a variable
This defeats the purpose of using an anonymous function:

```python
square = lambda x: x ** 2
squared_numbers = list(map(square, numbers))
```

If the function needs a name, use `def`:

```python
def square(num):
    return num ** 2

squared_numbers = list(map(square, numbers))
```

### ❌ Don't create complex lambdas
This works, but it is hard to read:

```python
result = (lambda x: (x**2 + 2*x - 1) if x > 0 else (x**3 - x + 4))(3)
print(result)  # 14
```

A named function with `if/else` is much clearer:

```python
def calculate_expression(x):
    if x > 0:
        return x**2 + 2*x - 1
    else:
        return x**3 - x + 4

print(calculate_expression(3))  # 14
```

## When to Use Lambda
- ✅ Short, one-expression functions used once inside `map()`, `filter()`, or `sorted()`.
- ❌ Named reusable functions → use `def`.
- ❌ Functions with multiple statements or `if/else` logic → use `def`.

