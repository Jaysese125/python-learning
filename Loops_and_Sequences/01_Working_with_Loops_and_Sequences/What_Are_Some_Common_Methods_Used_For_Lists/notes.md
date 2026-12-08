# What Are Some Common Methods Used for Lists?

In the previous lesson, you were introduced to the list data type and learned how to access elements from a list as well as list slicing. In this lesson, you will continue to learn about lists and some common methods associated with them like `append()`, `pop()`, and `sort()`.

## Adding Elements with `append()`
The `append()` method is used to add an item to the end of the list. 

```python
numbers = [1, 2, 3, 4, 5]
numbers.append(6)
print(numbers) # [1, 2, 3, 4, 5, 6]
```

If you want to add one list at the end of another, you can also use the `append()` method. Notice how the entire list is nested inside of the original list:
```python
numbers = [1, 2, 3, 4, 5]
even_numbers = [6, 8, 10]

numbers.append(even_numbers)
print(numbers) # [1, 2, 3, 4, 5, [6, 8, 10]]
```

## Adding Multiple Elements with `extend()`
The `extend()` method is similar to `append()`, but it adds multiple elements from one list to another. The nested list is flattened.

```python
numbers = [1, 2, 3, 4, 5]
even_numbers = [6, 8, 10]

numbers.extend(even_numbers)
print(numbers) # [1, 2, 3, 4, 5, 6, 8, 10]
```

## Inserting Elements at a Specific Index
To insert an element at a specific index, use `insert()`. It accepts two arguments: the index where you wish to insert the new item, and the item itself.

```python
numbers = [1, 2, 3, 4, 5]
numbers.insert(2, 2.5)

print(numbers) # [1, 2, 2.5, 3, 4, 5]
```

## Removing Elements from a List
The `remove()` method takes the *value* of the element to remove as an argument. It only removes the **first occurrence** of that item.

```python
numbers = [10, 20, 30, 40, 50, 50]
numbers.remove(50)
print(numbers) # [10, 20, 30, 40, 50]
```

To remove an element at a *specific index*, use the `pop()` method. If you don't specify an index, it removes the last element.

```python
numbers = [1, 2, 3, 4, 5]
numbers.pop(1) # The number 2 is returned
print(numbers) # [1, 3, 4, 5]

numbers.pop() # The number 5 is returned
print(numbers) # [1, 3, 4]
```

## Clearing a List
If you need to empty the list, use the `clear()` method:

```python
numbers = [1, 2, 3, 4, 5]
numbers.clear()
print(numbers) # []
```

## Sorting a List
The `sort()` method sorts the elements **in place** (it modifies the original list).

```python
numbers = [19, 2, 35, 1, 67, 41]
numbers.sort()
print(numbers) # [1, 2, 19, 35, 41, 67]
```

In contrast, the `sorted()` function works for any iterable and returns a **new sorted list** instead of modifying the original.

```python
numbers = [19, 2, 35, 1, 67, 41]
sorted_numbers = sorted(numbers)

print(numbers)        # [19, 2, 35, 1, 67, 41] (Original is unchanged)
print(sorted_numbers) # [1, 2, 19, 35, 41, 67]
```

## Reversing a List
The `reverse()` method reverses the elements in place.

```python
numbers = [6, 5, 4, 3, 2, 1]
numbers.reverse()
print(numbers) # [1, 2, 3, 4, 5, 6]
```

## Finding the Index of an Element
The `index()` method finds the first index where an element can be found. If the element is not found, it throws a `ValueError`.

```python
programming_languages = ['Rust', 'Java', 'Python', 'C++']
print(programming_languages.index('Java')) # 1
```
