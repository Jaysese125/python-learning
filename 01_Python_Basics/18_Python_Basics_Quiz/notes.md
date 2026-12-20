# 18 – Python Basics Quiz

## Overview

This module evaluates my understanding of the Python Basics course through a 20-question assessment.

**Passing requirement:** At least 18 correct answers out of 20.

**My result:** 19/20 (95%)

**Status:** PASSED

---

## Quiz Answer Key and Explanations

### 1. Which function checks if a variable matches a specific data type?

**Answer: `isinstance()`**

It checks whether an object belongs to a particular data type.

```python
isinstance('hello', str)  # True
```

### 2. Which of the following is NOT a form of string concatenation?

**Answer:**

```python
greeting = x'My name is {developer}.'
```

The syntax is invalid. An f-string must start with `f`, not `x`.

Correct syntax:

```python
greeting = f'My name is {developer}.'
```

### 3. Which function returns the number of characters in a string?

**Answer: `len()`**

```python
len('Python')  # 6
```

### 4. What does `developer.endswith('N')` return?

**Answer: `False`**

```python
developer = 'Naomi'

print(developer.endswith('N'))  # False
```

The string ends with `i`, not `N`.

### 5. What happens when you add a float and an integer?

**Answer: The result will be a float.**

```python
print(5 + 2.5)  # 7.5
```

### 6. Which is the correct way to define a function?

**Answer:**

```python
def get_sum(num_1, num_2):
    return num_1 + num_2
```

Functions are defined using the `def` keyword.

### 7. What does a function containing only `pass` return?

**Answer: `None`**

```python
def greet():
    pass

print(greet())  # None
```

### 8. Which statement about variable naming is false?

**Answer: Variable names must be no longer than 10 characters.**

Python does not impose this 10-character naming limit.

### 9. Which is NOT a built-in Python data type?

**Answer: `Generic`**

Common built-in types include `int`, `float`, `str`, and `bool`.

### 10. Which method converts all characters in a string to uppercase?

**Answer: `.upper()`**

```python
developer = 'Jessica'

print(developer.upper())  # JESSICA
```

### 11. Which function receives input from a user?

**Answer: `input()`**

```python
name = input('Enter your name: ')
```

### 12. What does `message[0:6]` return?

**Answer: `Python`**

```python
message = 'Python is fun!'

print(message[0:6])  # Python
```

The ending index is excluded.

### 13. What does the `split()` method do?

**Answer: Splits a string into a list of substrings.**

```python
name = 'John-Doe'

print(name.split('-'))
# ['John', 'Doe']
```

### 14. What does the `join()` method do?

**Answer: Joins a collection of strings using a separator.**

```python
example_list = ['example', 'dashed', 'name']

joined_str = ' '.join(example_list)

print(joined_str)
# example dashed name
```

### 15. Which method creates a character translation table?

**Answer: `str.maketrans()`**

```python
trans_table = str.maketrans('abc', '123')
```

### 16. What is the result of `4 ** 2`?

**Answer: `16`**

The `**` operator performs exponentiation.

```python
print(4 ** 2)  # 16
```

### 17. What does `find()` return when a substring is not found?

**Correct answer: `-1`**

This was my only incorrect answer.

The `find()` method returns the index of the first occurrence of a substring. If the substring cannot be found, it returns `-1`.

```python
developer = 'Naomi'

print(developer.find('N'))  # 0
print(developer.find('x'))  # -1
```

Important distinction:

- `0` means the substring was found at the first position.
- `-1` means the substring was not found.

### 18. Which method counts how many times a substring appears?

**Answer: `.count()`**

```python
city = 'Los Angeles'

print(city.count('e'))  # 2
```

### 19. What does floor division do?

**Answer: Divides two numbers and rounds down to the nearest whole number.**

```python
print(56 // 12)  # 4
```

### 20. Which function rounds a number to the nearest whole integer?

**Answer: `round()`**

```python
print(round(3.4))  # 3
print(round(7.7))  # 8
```

---

## Quiz Results

| Question | Result |
|---|---|
| 1–16 | Correct |
| 17 | Incorrect |
| 18–20 | Correct |
| Total | 19/20 |

**Score: 95%**

The passing requirement was 18 correct answers.

I successfully passed the Python Basics Quiz.

---

## Topics to Review

Although I passed the assessment, I should continue practicing the following concepts:

- String methods, especially `find()`, `count()`, `split()`, and `join()`.
- String indexing and slicing.
- Function definitions and return values.
- Data type validation using `isinstance()`.
- Mathematical operators and their differences.
- Conditional statements and Boolean logic.

## Key Takeaway

The quiz demonstrated that I understand most of the fundamental Python concepts covered in the course.

My main mistake was confusing the return value of `find()` when a substring does not exist.

I should remember:

```python
'Python'.find('P')  # 0
'Python'.find('x')  # -1
```

Passing the quiz is an important milestone toward completing the freeCodeCamp Python Certification.