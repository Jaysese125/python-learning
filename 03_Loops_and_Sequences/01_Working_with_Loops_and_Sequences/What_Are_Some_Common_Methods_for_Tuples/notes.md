# What Are Some Common Methods for Tuples?

In the previous lesson, you learned how to work with the tuple data type. In this lesson, you'll learn about some common methods and functions you'll use when working with tuples.

## The `count()` Method
The `count()` method is used to determine how many times an item appears in a tuple. 

```python
programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust')
print(programming_languages.count('Rust')) # 2
```

Since `Rust` appears twice, the method returns `2`. If the specified item is not present at all, the return value is `0`:

```python
print(programming_languages.count('JavaScript')) # 0
```

If no arguments are passed into the `count()` method, Python raises a `TypeError`.

## The `index()` Method
The `index()` method is used to find the index where a particular item is present in a tuple. 

```python
programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust')
print(programming_languages.index('Java')) # 1
```

If the specified item cannot be found, Python raises a `ValueError`.

### Optional Start and Stop Arguments
You can pass in optional `start` and `stop` index arguments to narrow down your search.

**Using a start index:**
```python
languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python')
print(languages.index('Python', 3)) # 5
```
By passing `3` as the second argument, we tell Python to start searching at index 3. Since `Python` appears twice, it ignores the first one (index 2) and returns index 5.

**Using a start and stop index:**
```python
languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python', 'JavaScript', 'Python')
print(languages.index('Python', 2, 5)) # 2
```
Now the result is index `2` because we start searching at index `2`, and search up to (but not including) index `5`.

## The `sorted()` Function
The `sorted()` function can be used on any iterable, including tuples. 

```python
numbers = (13, 2, 78, 3, 45, 67, 18, 7)
print(sorted(numbers)) # [2, 3, 7, 13, 18, 45, 67, 78]
```
*Note: The `sorted()` function always creates a **new list** of the sorted values. This differs from the `sort()` method (used on lists) which sorts the elements in place and returns `None`.*

### Customizing Sort Behavior
You can use the optional `key` and `reverse` arguments to customize the sorting.

**Sorting by length using `key=len`:**
```python
programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python')
print(sorted(programming_languages, key=len))
```

**Sorting in descending order using `reverse=True`:**
```python
programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python')
print(sorted(programming_languages, reverse=True))
# Result: ['Rust', 'Rust', 'Python', 'Python', 'Java', 'C++']
```