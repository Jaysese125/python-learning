# Loops and Sequences Review

A summary of everything covered in the Loops and Sequences section.

---

## 1. Lists

A **list** is an ordered sequence of elements (strings, numbers, or even other lists). Lists are **mutable** and use **zero-based indexing**.

```python
cities = ['Los Angeles', 'London', 'Tokyo']
cities[0]    # 'Los Angeles'
cities[-1]   # 'Tokyo'   (negative indexing starts from the end)
```

### Creating and checking lists
- Convert any iterable to a list with `list()`:

```python
developer = 'Jessica'
print(list(developer))  # ['J', 'e', 's', 's', 'i', 'c', 'a']
```

- Length: `len(numbers)` returns the number of elements.
- Membership: `'Rust' in programming_languages` returns `True` or `False`.

### Updating and removing elements
```python
programming_languages = ['Python', 'Java', 'C++', 'Rust']
programming_languages[0] = 'JavaScript'  # update by index

del programming_languages[0]             # delete by index
```
An out-of-range index raises `IndexError`.

### Nested lists
```python
developer = ['Alice', 25, ['Python', 'Rust', 'C++']]
developer[2]     # ['Python', 'Rust', 'C++']
developer[2][1]  # 'Rust'
```

### Unpacking
```python
developer = ['Alice', 34, 'Rust Developer']
name, age, job = developer          # exact match required, else ValueError

name, *rest = developer             # collect remaining items into a list
```

### Slicing
`list[start:stop]` — `start` inclusive, `stop` exclusive.

```python
desserts = ['Cake', 'Cookies', 'Ice Cream', 'Pie']
desserts[1:3]   # ['Cookies', 'Ice Cream']

numbers = [1, 2, 3, 4, 5, 6]
numbers[1::2]   # [2, 4, 6]  (start:stop:step)
```

---

## 2. List Methods

| Method | Purpose | Example |
|---|---|---|
| `append(x)` | Add one item to the end | `numbers.append(6)` |
| `append(list)` | Add another list **as one nested list** | `numbers.append([6, 8, 10])` |
| `extend(list)` | Add multiple items (flattens) | `numbers.extend([6, 8, 10])` |
| `insert(i, x)` | Insert at index `i` | `numbers.insert(2, 2.5)` |
| `remove(x)` | Remove first occurrence of `x` | `numbers.remove(5)` |
| `pop(i)` | Remove & return item at index `i` | `numbers.pop(1)` |
| `pop()` | Remove & return last item | `numbers.pop()` |
| `clear()` | Remove all items | `numbers.clear()` |
| `sort()` | Sort **in place** | `numbers.sort()` |
| `sorted(list)` | Return a **new** sorted list | `sorted(numbers)` |
| `reverse()` | Reverse **in place** | `numbers.reverse()` |
| `index(x)` | Return first index of `x` (else `ValueError`) | `nums.index('Java')` |

---

## 3. Tuples

A **tuple** is an ordered sequence of values. It is **immutable** (cannot be changed after creation).

```python
developer = ('Alice', 34, 'Rust Developer')
coordinates = 10, 20          # parentheses optional
single_value = (5,)           # single element needs a trailing comma
empty_tuple = ()              # empty tuple
```

### Accessing and checking
```python
developer[1]      # 34
numbers = (1, 2, 3, 4, 5)
numbers[-2]       # 4
numbers[7]        # IndexError
'Rust' in programming_languages   # True / False
```

### Creating with the constructor
```python
developer = 'Jessica'
tuple(developer)  # ('J', 'e', 's', 's', 'i', 'c', 'a')
```

### Unpacking and simultaneous assignment
```python
name, age, job = developer
name, *rest = developer

first, second = 10, 20
first, second = second, first      # swap without a temporary variable
```

### Returning tuples from functions
```python
def get_coordinates():
    first = 10
    second = 20
    return first, second

x, y = get_coordinates()
```

### Slicing and comparison
```python
desserts = ('cake', 'pie', 'cookies', 'ice cream')
desserts[1:3]     # ('pie', 'cookies')
```
Tuples are compared **lexicographically** — the first unequal pair decides the result.

```python
(1, 9) < (2, 0)     # True
(1, 3) < (1, 5)     # True
(1, 2) < (1, 2, 3)  # True (shorter tuple is smaller)
(1, 2) == (1, 2)    # True
```
If the first unequal pair contains values that cannot be ordered (e.g. `int` vs `str`), Python raises `TypeError`. Later elements are skipped once an earlier pair determines the result.

### Deleting
`del tuple[1]` raises `TypeError` — tuples are immutable.

### Tuple vs List
- **List** → dynamic collection (add, remove, update).
- **Tuple** → fixed, immutable collection of data.

---

## 4. Common Tuple Methods

### `count()`
```python
programming_languages = ('Rust', 'Java', 'Python', 'C++', 'Rust')
programming_languages.count('Rust')        # 2
programming_languages.count('JavaScript')  # 0
```
No argument → `TypeError`.

### `index()`
```python
programming_languages.index('Java')          # 1
programming_languages.index('Python', 3)     # 5   (start index)
programming_languages.index('Python', 2, 5)  # 2   (start, stop)
```
Not found → `ValueError`.

### `sorted()`
Returns a **new sorted list** from any iterable.

```python
numbers = (13, 2, 78, 3, 45, 67, 18, 7)
sorted(numbers)                              # [2, 3, 7, 13, 18, 45, 67, 78]

sorted(languages, key=len)                   # sort by length
sorted(languages, reverse=True)              # descending
```

---

## 5. Loops

### `for` loop
Iterates over any sequence (list, tuple, string).

```python
for language in ['Rust', 'Java', 'Python', 'C++']:
    print(language)

for char in 'code':
    print(char)
```

Nested `for` loops:
```python
categories = ['Fruit', 'Vegetable']
foods = ['Apple', 'Carrot', 'Banana']

for category in categories:
    for food in foods:
        print(category, food)
```

### `while` loop
Repeats while a condition is `True`.

```python
secret_number = 3
guess = 0

while guess != secret_number:
    guess = int(input('Guess the number (1-5): '))
    if guess != secret_number:
        print('Wrong! Try again.')

print('You got it!')
```

### `break`, `continue`, and `else`
- **`break`** → stop the loop immediately.
- **`continue`** → skip the current iteration, go to the next.
- **`else`** → runs only if the loop finished **without** `break`.

```python
for developer in developer_names:
    if developer == 'Naomi':
        break
    print(developer)

for developer in developer_names:
    if developer == 'Naomi':
        continue
    print(developer)

words = ['sky', 'apple', 'rhythm', 'fly', 'orange']

for word in words:
    for letter in word:
        if letter.lower() in 'aeiou':
            print(f"'{word}' contains the vowel '{letter}'")
            break
    else:
        print(f"'{word}' has no vowels")
```

---

## 6. `range()`

Generate a sequence of integers: `range(start, stop, step)`.

- `stop` is required and **non-inclusive**.
- `start` defaults to `0`.
- `step` defaults to `1`.

```python
range(3)             # 0, 1, 2
range(2, 11, 2)      # 2, 4, 6, 8, 10
range(40, 0, -10)    # 40, 30, 20, 10   (negative step)
list(range(2, 11, 2))  # [2, 4, 6, 8, 10]
```
- No arguments → `TypeError`.
- Floats → `TypeError` (`range()` only accepts integers).
- A `range` object is **immutable**.

---

## 7. `enumerate()` and `zip()`

### `enumerate(iterable, start=0)`
Keeps track of index while looping.

```python
languages = ['Spanish', 'English', 'Russian', 'Chinese']

for index, language in enumerate(languages):
    print(f'Index {index} and language {language}')

print(list(enumerate(languages)))
# [(0, 'Spanish'), (1, 'English'), (2, 'Russian'), (3, 'Chinese')]
```

### `zip(iterable1, iterable2, ...)`
Iterates over multiple iterables in parallel.

```python
developers = ['Naomi', 'Dario', 'Jessica', 'Tom']
ids = [1, 2, 3, 4]

for name, dev_id in zip(developers, ids):
    print(f'Name: {name}')
    print(f'ID: {dev_id}')
```

---

## 8. List Comprehensions

One-line list creation: `[expression for item in iterable if condition]`

```python
even_numbers = [num for num in range(21) if num % 2 == 0]
```

### Conditional expressions vs. filtering
- `if` at the **end** → filter items out.
- `if ... else` **before** the `for` → transform items.

```python
numbers = [1, 2, 3, 4, 5]
result = [(num, 'Even') if num % 2 == 0 else (num, 'Odd') for num in numbers]
print(result)  # [(1, 'Odd'), (2, 'Even'), (3, 'Odd'), (4, 'Even'), (5, 'Odd')]
```

---

## 9. Iterable Functions: `filter()`, `map()`, `sum()`

### `filter(function, iterable)`
Keeps items where the function returns `True`.

```python
words = ['tree', 'sky', 'mountain', 'river', 'cloud', 'sun']

def is_long_word(word):
    return len(word) > 4

long_words = list(filter(is_long_word, words))
print(long_words)  # ['mountain', 'river', 'cloud']
```

### `map(function, iterable)`
Applies the function to **every** item.

```python
celsius = [0, 10, 20, 30, 40]

def to_fahrenheit(temp):
    return (temp * 9/5) + 32

fahrenheit = list(map(to_fahrenheit, celsius))
print(fahrenheit)  # [32.0, 50.0, 68.0, 86.0, 104.0]
```

### `sum(iterable, start=0)`
Adds all numbers in an iterable.

```python
numbers = [5, 10, 15, 20]
sum(numbers)            # 50
sum(numbers, 10)        # 60   (positional start)
sum(numbers, start=10)  # 60   (keyword start)
```

---

## 10. Lambda Functions

An **anonymous** (unnamed) one-expression function: `lambda parameters: expression`.

```python
numbers = [1, 2, 3, 4, 5]
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # [2, 4]
```

### Best practices
- ✅ Use for **short, one-off** functions passed to `map()`, `filter()`, `sorted()`.
- ❌ Don't assign a lambda to a variable — use `def` if you need a name.
- ❌ Don't write complex lambdas — move logic into a named `def` function.

---

## Quick Cheat Sheet

| Concept | Key rule |
|---|---|
| List | Mutable, ordered, zero-based |
| Tuple | Immutable, ordered, commas create it |
| `range(stop)` | `stop` is **excluded** |
| `append` vs `extend` | `append` nests a list, `extend` flattens it |
| `sort` vs `sorted` | `sort` in-place, `sorted` new list |
| `is` vs `==` | `is` = same object, `==` = same value |
| `break` vs `continue` | `break` exits, `continue` skips |
| `for ... else` | `else` runs only if no `break` |
| `filter` vs `map` | `filter` keeps, `map` transforms |