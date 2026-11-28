# 16 – Build an RPG Character

## Overview

In this project, I practiced Python fundamentals by building a function that generates a character profile for an RPG (Role-Playing Game).

The program accepts a character name and three character attributes:

- Strength (STR)
- Intelligence (INT)
- Charisma (CHA)

It validates the supplied information and generates a character profile with visual stat bars.

## Learning Objectives

- Creating reusable functions.
- Working with function parameters and arguments.
- Validating data types using `isinstance()`.
- Using conditional statements for input validation.
- Working with tuples and built-in functions.
- Using `all()` and `any()` for validation.
- Performing calculations with string multiplication.
- Formatting output using f-strings.
- Using `return` and early returns.

## 1. Creating the Function

The project requires a function named `create_character`.

```python
def create_character(name, strength, intelligence, charisma):
    pass
```

The function accepts four parameters in this order:

1. `name` – Character name.
2. `strength` – Strength stat.
3. `intelligence` – Intelligence stat.
4. `charisma` – Charisma stat.

## 2. Validating the Character Name

The character name must satisfy the following conditions:

| Condition | Expected message |
|---|---|
| Name is not a string | The character name should be a string |
| Name is empty | The character should have a name |
| Name exceeds 10 characters | The character name is too long |
| Name contains spaces | The character name should not contain spaces |

Example:

```python
if not isinstance(name, str):
    return 'The character name should be a string'

if name == '':
    return 'The character should have a name'

if len(name) > 10:
    return 'The character name is too long'

if ' ' in name:
    return 'The character name should not contain spaces'
```

### Concepts Used

- `isinstance()` checks whether a value belongs to a particular data type.
- `len()` returns the number of characters in a string.
- `in` checks whether a character or substring exists in a string.
- `not` reverses a Boolean condition.
- `return` immediately ends the function and returns a value.

## 3. Validating Character Stats

The three stats must follow these rules:

| Condition | Expected message |
|---|---|
| One or more stats are not integers | All stats should be integers |
| One or more stats are below 1 | All stats should be no less than 1. |
| One or more stats exceed 4 | All stats should be no more than 4 |

Example:

```python
stats = (strength, intelligence, charisma)

if not all(isinstance(stat, int) and not isinstance(stat, bool) for stat in stats):
    return 'All stats should be integers'

if any(stat < 1 for stat in stats):
    return 'All stats should be no less than 1.'

if any(stat > 4 for stat in stats):
    return 'All stats should be no more than 4'
```

### Concepts Used

**Tuples**

A tuple groups multiple values into a single variable.

```python
stats = (strength, intelligence, charisma)
```

**all()**

Returns `True` when every element in an iterable satisfies the condition.

**any()**

Returns `True` when at least one element satisfies the condition.

**isinstance() and bool**

Python treats Boolean values as a subclass of integers.

```python
isinstance(True, int)  # True
isinstance(False, int) # True
```

To ensure a stat is an integer but not a Boolean:

```python
isinstance(stat, int) and not isinstance(stat, bool)
```

## 4. Validating the Total Starting Points

The character must have exactly 7 starting points across all three stats.

```python
if sum(stats) != 7:
    return 'The character should start with 7 points'
```

The `sum()` function adds all numerical values in an iterable.

Example:

```python
stats = (4, 2, 1)

print(sum(stats))  # 7
```

Valid character combinations must satisfy:

- Each stat must be at least 1.
- Each stat must not exceed 4.
- The total must equal 7.

## 5. Generating the Stat Bars

The project uses two Unicode characters:

```python
full_dot = '●'
empty_dot = '○'
```

Each stat bar contains 10 dots.

- Full dots represent the character's stat value.
- Empty dots represent the remaining points.

Example:

```python
strength_bar = full_dot * strength + empty_dot * (10 - strength)
```

If strength is 4:

```text
●●●●○○○○○○
```

Python allows strings to be multiplied by integers.

```python
print('A' * 3)  # AAA
print('○' * 5)  # ○○○○○
```

## 6. Returning the Character Profile

The final output uses an f-string and newline characters.

```python
return (
    f'{name}\n'
    f'STR {strength_bar}\n'
    f'INT {intelligence_bar}\n'
    f'CHA {charisma_bar}'
)
```

The `\n` escape sequence creates a new line.

## 7. Example Usage

```python
print(create_character('ren', 4, 2, 1))
```

Expected output:

```text
ren
STR ●●●●○○○○○○
INT ●●○○○○○○○○
CHA ●○○○○○○○○○
```

## Key Takeaways

This project helped me understand how to combine multiple Python fundamentals into one practical application.

The most important lessons were:

1. Validate inputs before processing them.
2. Use early returns to handle invalid inputs.
3. Group related values using tuples.
4. Use `all()` and `any()` to simplify validation.
5. Use `sum()` for calculating totals.
6. Use string multiplication to generate repeated characters.
7. Use f-strings and `\n` to format multiline output.

## Project Status

- [x] Create the `create_character()` function.
- [x] Validate the character name.
- [x] Validate all three stats.
- [x] Validate the 7-point starting requirement.
- [x] Generate the character stat bars.
- [x] Format the final character profile.