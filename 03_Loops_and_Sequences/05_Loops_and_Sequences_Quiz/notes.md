# Loops and Sequences Quiz

**Score:** 20 / 20 (100%) — Passed ✅
**Passing requirement:** 18 / 20

This quiz covered lists, tuples, loops, ranges, `enumerate()`, `zip()`, list comprehensions, and `lambda` functions.

---

## Questions & Correct Answers

### 1. Correct syntax for a list
```python
cities = ['Los Angeles', 'London', 'Tokyo']
```
Lists use **square brackets**. Curly braces `{}` create a set, and `< >` is invalid syntax.

---

### 2. What will this print?
```python
cities = ['Los Angeles', 'London', 'Tokyo']
print(cities[-1])
```
**Answer:** `Tokyo`
`-1` is negative indexing — it refers to the last element.

---

### 3. What is an iterable?
**Answer:** *It is a special type of object that can be looped over one item at a time.*

Examples: strings, lists, tuples, ranges, dictionaries.

---

### 4. What will this print?
```python
developer = 'Jessica'
print(list(developer))
```
**Answer:** `['J', 'e', 's', 's', 'i', 'c', 'a']`
`list()` converts an iterable into a list of its elements (here, characters).

---

### 5. How do you get the number of elements in a list?
**Answer:** `len()`
```python
len([1, 2, 3, 4, 5])   # 5
```

---

### 6. What happens with an out-of-bounds index?
**Answer:** `IndexError`
Applies to both positive indices beyond the length and negative indices past the start.

```python
numbers = [1, 2, 3]
numbers[10]   # IndexError: list index out of range
```

---

### 7. What will this print?
```python
desserts = ['Cake', 'Cookies', 'Ice Cream', 'Pie']
print(desserts[1:3])
```
**Answer:** `['Cookies', 'Ice Cream']`
Slicing is `start` **inclusive**, `stop` **exclusive**.

---

### 8. Which method adds an item to the end of a list?
**Answer:** `append()`

---

### 9. What will this print?
```python
numbers = [1, 2, 3, 4, 5]
even_numbers = [6, 8, 10]

numbers.extend(even_numbers)
print(numbers)
```
**Answer:** `[1, 2, 3, 4, 5, 6, 8, 10]`
`extend()` adds each element of the other list (flattens it). Contrast with `append()`, which would nest the whole list.

---

### 10. Which method inserts at a specific index?
**Answer:** `insert()`
```python
numbers.insert(2, 2.5)   # [1, 2, 2.5, 3, 4, 5]
```

---

### 11. What will this print?
```python
numbers = [1, 2, 3, 4, 5, 5, 5]
numbers.remove(5)

print(numbers)
```
**Answer:** `[1, 2, 3, 4, 5, 5]`
`remove()` removes only the **first** occurrence.

---

### 12. Which method empties a list?
**Answer:** `clear()`

---

### 13. What is a tuple?
**Answer:** *It is an immutable ordered sequence of values.*

---

### 14. Correct way to unpack a tuple?
```python
developer = ('Alice', 34, 'Rust Developer')
name, age, job = developer
```
The left-hand side is a comma-separated list of variables.

---

### 15. What will this do?
```python
developer = ('Jane Doe', 23, 'Python Developer')
del developer[1]
```
**Answer:** `TypeError`
Tuples are immutable — items cannot be deleted.

---

### 16. What will this return?
```python
programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust', 'Python')
programming_languages.index('Python', 3)
```
**Answer:** `5`
The second argument `3` is a **start index**. Python starts searching at index 3, so it skips `'Python'` at index 2 and finds the next one at index 5.

---

### 17. Which function creates a new sorted list?
**Answer:** `sorted()`
- `sorted(x)` → **returns a new list**.
- `list.sort()` → sorts **in place** and returns `None`.

---

### 18. Correct `for` loop syntax?
```python
programming_languages = ['Rust', 'Java', 'Python', 'C++']

for language in programming_languages:
    print(language)
```
Python uses `in` and a colon `:` with an indented body. No `{}` or `of` keywords.

---

### 19. Which function generates a sequence of integers?
**Answer:** `range()`
```python
for num in range(5):
    print(num)   # 0, 1, 2, 3, 4
```

---

### 20. Which function iterates over multiple iterables in parallel?
**Answer:** `zip()`
```python
for name, id in zip(developers, ids):
    print(name, id)
```

---

## Key Takeaways from the Quiz

| Concept | Remember |
|---|---|
| List syntax | Square brackets `[ ]` |
| Negative indexing | `-1` = last item |
| Iterable | Anything you can loop over |
| `len()` | Count items |
| Out-of-bounds index | `IndexError` |
| Slicing | `start` inclusive, `stop` exclusive |
| `append()` vs `extend()` | `append` adds one item, `extend` adds each item of another iterable |
| `remove()` | Only removes the first match |
| `insert(index, item)` | Insert at a specific index |
| `clear()` | Empty the list |
| Tuple | Immutable, ordered, commas create it |
| Tuple indexing | `del tuple[i]` → `TypeError` |
| `index(x, start)` | Optional start (and stop) index |
| `sorted()` | New sorted list |
| `for ... in ...:` | No braces, use a colon |
| `range(stop)` | Stop is **excluded** |
| `zip()` | Pairs multiple iterables in parallel |
