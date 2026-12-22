# What Are Sets, and How Do They Work?

## What Are Sets?

A **set** is a built-in Python data structure that stores **unique elements**. Duplicate values are automatically removed.

Sets are:

- **Unordered** — elements do not have a guaranteed position. Do not rely on the order in which they are displayed or iterated.
- **Mutable** — you can add and remove elements after creating a set.
- **Unique** — a set cannot contain duplicate elements.
- **Unindexed** — you cannot access an element by an index or key.

A set can contain values such as numbers, strings, and tuples (provided the tuple contains only hashable elements). Lists, dictionaries, and sets cannot be elements of another set because they are unhashable.

## Creating a Set

Use curly braces with comma-separated elements:

```python
my_set = {1, 2, 3, 4, 5}
```

To create an empty set, use `set()`:

```python
empty_set = set()
empty_dictionary = {}

print(type(empty_set))        # <class 'set'>
print(type(empty_dictionary)) # <class 'dict'>
```

An empty pair of curly braces (`{}`) creates a dictionary, not a set.

## Adding Elements

Use `.add()` to add one element:

```python
my_set.add(6)
my_set.add(5)  # 5 is already present, so the set does not change
```

Adding a duplicate does not create another copy.

## Removing Elements

Python provides three useful methods:

- `.remove(element)` removes an element. It raises a `KeyError` if the element is not present.
- `.discard(element)` removes an element if present. It does not raise an error if the element is absent.
- `.clear()` removes every element, leaving an empty set.

```python
numbers = {1, 2, 3}

numbers.remove(2)
numbers.discard(10)  # No error, even though 10 is absent
numbers.clear()

print(numbers)  # set()
```

## Comparing Sets

These methods compare the elements in two sets:

- `.issubset(other)` returns `True` if every element in the set is also in `other`.
- `.issuperset(other)` returns `True` if the set contains every element in `other`.
- `.isdisjoint(other)` returns `True` if the sets have no elements in common.

```python
superset = {1, 2, 3, 4, 5}
subset = {1, 2, 3}

print(subset.issubset(superset))    # True
print(superset.issuperset(subset))  # True
print(superset.isdisjoint(subset))  # False
```

## Set Operations

Python supports mathematical set operations using operators:

| Operator | Operation | Result |
|---|---|---|
| `|` | Union | Elements found in either set |
| `&` | Intersection | Elements found in both sets |
| `-` | Difference | Elements in the left set but not the right set |
| `^` | Symmetric difference | Elements in either set, but not in both |

Example:

```python
my_set = {1, 2, 3, 4, 5}
your_set = {2, 3, 4, 6}

print(my_set | your_set)  # {1, 2, 3, 4, 5, 6}
print(my_set & your_set)  # {2, 3, 4}
print(my_set - your_set)  # {1, 5}
print(my_set ^ your_set)  # {1, 5, 6}
```

The order shown in set output may vary.

### Compound Assignment Operators

Each set operation has a compound assignment form that updates the set on the left:

- `|=` — update with the union
- `&=` — update with the intersection
- `-=` — update with the difference
- `^=` — update with the symmetric difference

For example:

```python
my_set = {1, 2, 3, 4, 5}
your_set = {2, 3, 4, 6}

my_set -= your_set
print(my_set)  # {1, 5}
```

## Checking Membership

Use the `in` operator to check whether an element is in a set. It returns a Boolean:

```python
my_set = {1, 2, 3}

print(2 in my_set)  # True
print(5 in my_set)  # False
```

## Quick Reference

| Goal | Syntax |
|---|---|
| Create a set | `{1, 2, 3}` |
| Create an empty set | `set()` |
| Add an element | `my_set.add(value)` |
| Remove an element (error if absent) | `my_set.remove(value)` |
| Remove an element safely | `my_set.discard(value)` |
| Remove all elements | `my_set.clear()` |
| Check subset | `a.issubset(b)` |
| Check superset | `a.issuperset(b)` |
| Check disjoint sets | `a.isdisjoint(b)` |
| Union | `a | b` |
| Intersection | `a & b` |
| Difference | `a - b` |
| Symmetric difference | `a ^ b` |
| Check membership | `value in my_set` |

## Knowledge Check

1. What are two defining characteristics of Python sets?
   - They contain unique elements and are unordered.
2. How do you create an empty set?
   - Use `set()`. Empty curly braces create a dictionary.
3. Which method removes an element without raising an error if it is absent?
   - `.discard()`.
4. Which operator returns elements that are in either set, but not both?
   - The symmetric difference operator (`^`).
5. Which operator checks whether an element belongs to a set?
   - `in`.

## Key Takeaway

Use a set when you need to store unique values and perform membership checks or mathematical set operations. Since sets are unordered, use a list or another ordered collection when element position matters.
