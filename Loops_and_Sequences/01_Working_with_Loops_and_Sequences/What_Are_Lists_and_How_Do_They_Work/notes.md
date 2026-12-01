# What Are Lists and How Do They Work?

This lesson introduces lists, one of Python's basic sequence types. Lists allow you to store multiple values in a single variable.

Other sequence types covered in this section include tuples and ranges.

## 1. What Is a List?

A **list** is an ordered collection of elements. It can contain strings, numbers, Booleans, or even other lists.

Lists are **mutable**, which means their elements can be changed after the list is created.

Lists use **zero-based indexing**, meaning the first element has an index of `0`.

### Creating a List

```python
cities = ['Los Angeles', 'London', 'Tokyo']
```

## 2. Accessing List Elements

You can access an element by using its index inside square brackets.

```python
cities = ['Los Angeles', 'London', 'Tokyo']

print(cities[0])  # Los Angeles
```

The first element is at index `0`, the second at index `1`, and the third at index `2`.

### Negative Indexing

Negative indexing allows you to access elements starting from the end of a list.

```python
cities = ['Los Angeles', 'London', 'Tokyo']

print(cities[-1])  # Tokyo
print(cities[-2])  # London
```

- `-1` accesses the last element.
- `-2` accesses the second-to-last element.
- `-3` accesses the third-to-last element.

## 3. Using the `list()` Constructor

The `list()` constructor converts an iterable into a list.

An **iterable** is an object whose elements can be accessed one at a time.

For example, a string is iterable, so it can be converted into a list of individual characters.

```python
developer = 'Jessica'

print(list(developer))
# ['J', 'e', 's', 's', 'i', 'c', 'a']
```

An integer is not iterable. If you want to turn its digits into individual list elements, convert it to a string first.

```python
number = 121212

print(list(str(number)))
# ['1', '2', '1', '2', '1', '2']
```

### Using `split()` to Create a List

The `split()` string method separates a string into a list using a separator.

```python
car_info = 'Mitsubishi Galant Shark GT-A'

car_info_list = car_info.split(' ')

print(car_info_list)
# ['Mitsubishi', 'Galant', 'Shark', 'GT-A']
```

In this example, the space character is the separator.

## 4. Getting the Length of a List

The `len()` function returns the total number of elements in a list.

```python
numbers = [1, 2, 3, 4, 5]

print(len(numbers))  # 5
```

The returned length can also help you understand how many elements are available for indexing.

Remember that list indexes start at `0`, while `len()` returns the actual number of elements.

## 5. Updating List Elements

Lists are mutable, so you can change an element by assigning a new value to its index.

```python
programming_languages = ['Python', 'Java', 'C++', 'Rust']

programming_languages[0] = 'JavaScript'

print(programming_languages)
# ['JavaScript', 'Java', 'C++', 'Rust']
```

You can also use negative indexing when updating an element.

```python
programming_languages[-1] = 'Go'
```

### IndexError

If you try to update an index that does not exist, Python raises an `IndexError`.

```python
programming_languages = ['Python', 'Java', 'C++', 'Rust']

programming_languages[10] = 'JavaScript'
```

The error occurs because index `10` is outside the valid range of the list.

```text
IndexError: list assignment index out of range
```

## 6. Removing Elements from a List

You can use the `del` keyword to remove an element at a specific index.

```python
developer = ['Jane Doe', 23, 'Python Developer']

del developer[1]

print(developer)
# ['Jane Doe', 'Python Developer']
```

The element at index `1` is removed, and the remaining elements shift to fill its position.

## 7. Checking If an Element Is in a List

The `in` keyword checks whether an element exists in a list.

It returns a Boolean value: `True` if the element is present and `False` if it is not.

```python
programming_languages = ['Python', 'Java', 'C++', 'Rust']

print('Rust' in programming_languages)  # True
print('PHP' in programming_languages)   # False
```

## 8. Working with Nested Lists

A **nested list** is a list placed inside another list.

```python
developer = ['Alice', 25, ['Python', 'Rust', 'C++']]
```

The nested list is at index `2` because Python uses zero-based indexing.

```python
print(developer[2])
# ['Python', 'Rust', 'C++']
```

To access the second language inside the nested list, use another index:

```python
print(developer[2][1])
# Rust
```

The first index selects the nested list. The second index selects an element inside that nested list.

## 9. Unpacking Values from a List

**Unpacking** assigns the elements of a list to separate variables.

```python
developer = ['Alice', 34, 'Rust Developer']

name, age, job = developer

print(name)  # Alice
print(age)   # 34
print(job)   # Rust Developer
```

The number of variables on the left must normally match the number of elements in the list.

### Using the Asterisk (`*`) Operator

You can use `*` to collect the remaining elements into a list.

```python
developer = ['Alice', 34, 'Rust Developer']

name, *rest = developer

print(name)  # Alice
print(rest)  # [34, 'Rust Developer']
```

Here, `name` receives the first element, while `rest` collects the remaining elements.

You can also use it in other positions:

```python
developer = ['Alice', 34, 'Rust Developer']

name, age, *other_details = developer

print(name)          # Alice
print(age)           # 34
print(other_details) # ['Rust Developer']
```

### ValueError When Unpacking

If the number of variables does not match the number of elements and there is no starred variable to collect the remaining values, Python raises a `ValueError`.

For example:

```python
developer = ['Alice', 34, 'Rust Developer']

name, age, job, city = developer
```

This produces:

```text
ValueError: not enough values to unpack (expected 4, got 3)
```

There are only three elements but four variables.

If there are fewer variables than elements, Python reports too many values to unpack instead.

## 10. Slicing Lists

List slicing allows you to retrieve a portion of a list.

The syntax is:

```python
list_name[start:stop:step]
```

- `start` – The index where slicing begins.
- `stop` – The index where slicing ends. This position is not included.
- `step` – The interval between selected elements.

### Basic Slicing

```python
desserts = ['Cake', 'Cookies', 'Ice Cream', 'Pie', 'Brownies']

print(desserts[1:4])
# ['Cookies', 'Ice Cream', 'Pie']
```

The slice starts at index `1` and stops before index `4`.

### Slicing with a Step

```python
numbers = [1, 2, 3, 4, 5, 6]

print(numbers[1::2])
# [2, 4, 6]
```

The first value is at index `1`. The stop value is omitted, so slicing continues to the end of the list. The step is `2`, so Python selects every second element.

More examples:

```python
numbers = [1, 2, 3, 4, 5, 6]

print(numbers[::2])   # [1, 3, 5]
print(numbers[1:5])   # [2, 3, 4, 5]
print(numbers[1:4:2]) # [2, 4]
```

## Key Takeaways

- Lists store multiple elements in one variable.
- Lists are ordered and mutable.
- List indexing starts at `0`.
- Negative indexing starts from the end, with `-1` representing the last element.
- `list()` converts an iterable into a list.
- `split()` separates a string into a list using a separator.
- `len()` returns the number of elements in a list.
- You can update elements using their indexes.
- `del` removes an element from a list.
- `in` checks whether an element exists in a list.
- Nested lists contain other lists.
- Unpacking assigns list elements to variables.
- The `*` operator collects remaining elements during unpacking.
- Slicing uses `[start:stop:step]`, and the stop index is excluded.

## Questions and Answers

**1. Which of the following is true about lists?**

Answer: Lists use zero-based indexing.

**2. Which is the correct way to access the second element in a list?**

Answer: `list_name[1]`, because the first element is at index `0`.

**3. Which is the correct way to access the second element from the end?**

Answer: `list_name[-2]`, because negative indexing starts from the end, with `-1` representing the last element.

## Next Lesson

The next lesson covers common methods used with lists.