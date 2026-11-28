# 17 – Python Basics Review

## Overview

This module reviews the fundamental Python concepts covered throughout the Python Basics course.

It reinforces variables, data types, strings, mathematical operations, conditional statements, Boolean logic, functions, scope, and input validation.

---

## 1. Introduction to Python

Python is a general-purpose programming language known for its readability and simplicity.

### Common Use Cases

- Data Science
- Machine Learning
- Web Development
- Cybersecurity
- Scripting and Automation
- Embedded Systems and IoT
- Raspberry Pi and MicroPython-compatible devices

---

## 2. Variables and Naming Conventions

Variables store values that can be referenced and reused throughout a program.

```python
name = 'John Doe'
age = 25
is_student = True
```

### Variable Naming Rules

1. Names must start with a letter or underscore (`_`).
2. Names can contain letters, numbers, and underscores.
3. Names are case-sensitive.
4. Reserved keywords such as `if`, `class`, and `def` cannot be used.
5. Use `snake_case` for multiple words.
6. Choose descriptive variable names.

```python
user_age = 22
account_balance = 1500
```

### Comments

Single-line comments begin with `#`.

```python
# This is a comment
name = 'Alice'
```

Multiple lines can be commented out using `#` on each line.

---

## 3. Printing and Data Types

### print()

The `print()` function displays information in the terminal.

```python
print('Hello world!')
print('Hello', 'world!')
```

Multiple arguments are separated by spaces by default.

### Common Data Types

| Data Type | Description | Example |
|---|---|---|
| `int` | Whole numbers | `10` |
| `float` | Decimal numbers | `4.50` |
| `str` | Text | `'hello'` |
| `bool` | True or False | `True` |
| `NoneType` | Absence of a value | `None` |

Python is dynamically typed, meaning variables do not require explicit type declarations.

### Checking Data Types

```python
age = 22
name = 'Alice'

print(type(age))  # <class 'int'>
print(type(name)) # <class 'str'>
```

### isinstance()

Checks whether a value belongs to a specific data type.

```python
print(isinstance('hello', str))  # True
print(isinstance(25, int))      # True
print(isinstance(25, str))      # False
```

Multiple accepted types can be checked using a tuple:

```python
balance = 12

print(isinstance(balance, (int, float)))  # True
```

---

## 4. Working with Strings

Strings are sequences of characters enclosed in single or double quotes.

```python
developer = 'Jessica'
city = "Los Angeles"
```

### Multiline Strings

Triple quotes allow strings to span multiple lines.

```python
message = """Hello
world!"""

print(message)
```

### Escape Sequences

| Escape Sequence | Meaning |
|---|---|
| `\n` | New line |
| `\t` | Tab |
| `\\` | Backslash |
| `\'` | Single quotation mark |
| `\"` | Double quotation mark |

### String Operators

**Concatenation (`+`)**

```python
first_name = 'John'
last_name = 'Doe'

print(first_name + ' ' + last_name)
```

**Repetition (`*`)**

```python
print('ha' * 3)  # hahaha
```

**Membership (`in`)**

```python
message = 'Hello world'

print('Hello' in message)  # True
print('Python' in message) # False
```

### String Length

The `len()` function returns the number of characters.

```python
name = 'Jessica'

print(len(name))  # 7
```

### String Indexing

Characters can be accessed using bracket notation.

```python
message = 'Hello world'

print(message[0])   # H
print(message[6])   # w
print(message[-1])  # d
print(message[-2])  # l
```

Python uses zero-based indexing.

Negative indexing starts from the end of the string.

### String Immutability

Strings are immutable, meaning their individual characters cannot be modified directly.

```python
greeting = 'hi'

# greeting[0] = 'H'  # TypeError

greeting = 'hello'
```

Reassignment creates a new string value rather than modifying the original string.

### String Slicing

Basic syntax:

```python
string[start:stop:step]
```

The stop index is excluded.

```python
message = 'Python is fun!'

print(message[0:6])  # Python
print(message[:6])   # Python
print(message[7:])   # is fun!
print(message[::2])  # Pto sfn
print(message[::-1]) # !nuf si nohtyP
```

---

## 5. Common String Methods

| Method | Purpose |
|---|---|
| `.upper()` | Converts characters to uppercase |
| `.lower()` | Converts characters to lowercase |
| `.strip()` | Removes leading and trailing whitespace by default |
| `.replace()` | Replaces occurrences of a substring |
| `.split()` | Splits a string into a list |
| `.join()` | Joins strings using a separator |
| `.startswith()` | Checks the beginning of a string |
| `.endswith()` | Checks the ending of a string |
| `.find()` | Returns the index of a substring, or `-1` |
| `.count()` | Counts non-overlapping occurrences |
| `.capitalize()` | Capitalizes the first character and lowercases the rest |
| `.title()` | Capitalizes the first letter of each word |
| `.isupper()` | Checks whether cased characters are uppercase |
| `.islower()` | Checks whether cased characters are lowercase |

### Examples

```python
developer = 'Jessica'

print(developer.upper())  # JESSICA
print(developer.lower())  # jessica
print(developer.startswith('J'))  # True
print(developer.endswith('a'))    # True
print(developer.find('s'))        # 2
print(developer.count('s'))       # 2
```

### strip()

```python
greeting = '  hello world  '

print(greeting.strip())  # hello world
```

### replace()

```python
greeting = 'hello world'

print(greeting.replace('hello', 'hi'))  # hi world
```

### split()

```python
name = 'example-dashed-name'

print(name.split('-'))
# ['example', 'dashed', 'name']
```

### join()

```python
words = ['example', 'dashed', 'name']

print(' '.join(words))
# example dashed name
```

### Method Chaining

Multiple string methods can be called in sequence.

```python
name = '  jANE dOE  '

print(name.strip().title())  # Jane Doe
```

### f-Strings

Formatted string literals allow variables and expressions inside strings.

```python
developer = 'Jessica'

greeting = f'My name is {developer}.'

print(greeting)
```

Expressions can also be included:

```python
num_1 = 5
num_2 = 10

print(f'The sum is {num_1 + num_2}')
```

---

## 6. Numbers and Mathematical Operations

### Arithmetic Operators

| Operator | Operation | Example |
|---|---|---|
| `+` | Addition | `5 + 3` |
| `-` | Subtraction | `5 - 3` |
| `*` | Multiplication | `5 * 3` |
| `/` | Division | `5 / 3` |
| `%` | Modulo | `5 % 3` |
| `//` | Floor division | `5 // 3` |
| `**` | Exponentiation | `5 ** 3` |

Examples:

```python
print(10 + 5)  # 15
print(10 - 5)  # 5
print(10 * 5)  # 50
print(10 / 5)  # 2.0
print(10 % 3)  # 1
print(10 // 3) # 3
print(2 ** 3)  # 8
```

### Integer and Float Operations

When an integer and a float are combined, the result is generally a float.

```python
print(10 + 2.5)  # 12.5
```

### Floating-Point Precision

Some decimal numbers cannot be represented exactly in binary.

```python
print(0.1 + 0.2)
# 0.30000000000000004
```

### Common Numeric Functions

| Function | Purpose |
|---|---|
| `int()` | Converts a compatible value to an integer |
| `float()` | Converts a compatible value to a float |
| `round()` | Rounds a number |
| `abs()` | Returns the absolute value |
| `pow()` | Raises a number to a power |

Examples:

```python
print(int(3.14))       # 3
print(float(4))        # 4.0
print(round(3.14159, 2)) # 3.14
print(abs(-13))        # 13
print(pow(2, 3))       # 8
print(pow(2, 3, 5))    # 3
```

### Augmented Assignment Operators

These operators perform an operation and assign the result back to the variable.

```python
number = 10

number += 5   # 15
number -= 3   # 12
number *= 2   # 24
number /= 4   # 6.0
number //= 2  # 3.0
number %= 2   # 1.0
number **= 3  # 1.0
```

---

## 7. Comparison Operators

Comparison operators evaluate relationships between values and return Boolean results.

| Operator | Meaning |
|---|---|
| `==` | Equal |
| `!=` | Not equal |
| `>` | Greater than |
| `<` | Less than |
| `>=` | Greater than or equal |
| `<=` | Less than or equal |

```python
print(5 == 5)  # True
print(5 != 3)  # True
print(5 > 3)   # True
print(5 < 3)   # False
print(5 >= 5)  # True
print(5 <= 3)  # False
```

---

## 8. Conditional Statements

Conditional statements allow programs to make decisions.

### if

Executes a block when its condition is true.

```python
age = 18

if age >= 18:
    print('You are an adult')
```

### else

Executes when the preceding condition is false.

```python
age = 12

if age >= 18:
    print('You are an adult')
else:
    print('You are not an adult yet')
```

### elif

Checks another condition when previous conditions are false.

```python
age = 16

if age >= 18:
    print('Adult')
elif age >= 13:
    print('Teenager')
else:
    print('Child')
```

### Nested Conditionals

An `if` statement can exist inside another conditional.

```python
is_citizen = True
age = 25

if is_citizen:
    if age >= 18:
        print('Eligible to vote')
```

### Indentation

Python uses indentation to define code blocks.

The standard convention is four spaces per indentation level.

### pass

The `pass` statement does nothing. It acts as a placeholder when a statement is syntactically required.

```python
if age >= 18:
    pass
```

---

## 9. Booleans and Truthy/Falsy Values

Booleans represent two possible values:

```python
True
False
```

### Truthy and Falsy Values

Falsy values include:

- `False`
- `None`
- `0`
- `0.0`
- `''` (empty string)

Most nonzero numbers and nonempty strings are truthy.

### bool()

Converts a value into its Boolean equivalent.

```python
print(bool(0))       # False
print(bool(''))      # False
print(bool(False))   # False

print(bool(1))       # True
print(bool('Hello')) # True
print(bool(True))    # True
```

### Boolean Operators

**and**

Both conditions must be truthy for the combined condition to be truthy.

```python
age = 25
is_citizen = True

if age >= 18 and is_citizen:
    print('Eligible to vote')
```

**or**

At least one condition must be truthy.

```python
age = 19
is_student = True

if age < 18 or is_student:
    print('Eligible for a student discount')
```

**not**

Reverses the Boolean value.

```python
is_admin = False

if not is_admin:
    print('Access denied')
```

### Short-Circuiting

Python evaluates `and` and `or` expressions from left to right and may stop once the result is determined.

- `and` stops when it encounters a falsy operand.
- `or` stops when it encounters a truthy operand.

These operators can return an operand itself, not necessarily a Boolean.

### Operator Precedence

`and` has higher precedence than `or`.

```python
print(True or False and False)
# True

print((True or False) and False)
# False
```

Parentheses can change the order of evaluation.

---

## 10. Identity Operators

Python provides two identity operators:

- `is`
- `is not`

They check whether two references point to the same object.

They are different from equality operators:

- `==` compares values.
- `is` compares object identity.

### None

`None` represents the absence of a value.

Use identity comparisons when checking for `None`.

```python
response = None

print(response is None)      # True
print(response is not None)  # False
```

`True`, `False`, and `None` are singleton objects.

Avoid using `is` to compare ordinary strings or numbers.

---

## 11. Built-in Functions and User Input

### input()

The `input()` function receives text entered by the user.

```python
name = input('What is your name? ')

print('Hello', name)
```

The returned value is a string.

### int()

Converts compatible values into integers.

```python
print(int(3.14))   # 3
print(int('42'))   # 42
print(int(True))   # 1
print(int(False))  # 0
```

A decimal string such as `'3.14'` cannot be converted directly using `int()`.

It raises a `ValueError`.

---

## 12. Functions

Functions are reusable blocks of code that perform specific tasks.

### Defining a Function

```python
def get_sum(num_1, num_2):
    return num_1 + num_2
```

### Calling a Function

```python
result = get_sum(3, 4)

print(result)  # 7
```

### Parameters and Arguments

- Parameters are variables listed in the function definition.
- Arguments are actual values passed when calling the function.

### Positional Arguments

Arguments are assigned according to their position.

```python
def introduce(name, age):
    print(f'My name is {name} and I am {age} years old.')

introduce('Alice', 25)
```

### Keyword Arguments

Arguments are assigned using parameter names.

```python
introduce(age=25, name='Alice')
```

### Combining Arguments

Positional arguments must come before keyword arguments.

```python
introduce('Alice', age=25)
```

### return

Returns a value from a function and immediately ends its execution.

```python
def get_sum(a, b):
    return a + b
```

A function without an explicit return statement implicitly returns `None`.

```python
def greet():
    print('hello')

result = greet()

print(result)  # None
```

---

## 13. Scope in Python

Scope determines where a variable can be accessed.

### Global Scope

A variable defined outside a function is in the global scope.

```python
tax = 0.70

def get_total(subtotal):
    return subtotal + (subtotal * tax)

print(get_total(100))  # 170.0
```

### Local Scope

A variable created inside a function belongs to its local scope.

```python
def my_func():
    number = 10
    print(number)
```

The variable `number` cannot normally be accessed outside that function.

### Parameter Reassignment

Python passes arguments by assignment. A function parameter initially refers to the object passed to it.

Reassigning a local parameter does not reassign the caller's variable.

```python
def double_number(number):
    number = number * 2

original = 10

double_number(original)

print(original)  # 10
```

### Name Shadowing

A local variable or parameter can have the same name as a global variable.

The local name takes precedence inside that function.

```python
available_eggs = 5

def use_eggs(available_eggs, eggs_to_use):
    available_eggs -= eggs_to_use
    return available_eggs

print(use_eggs(available_eggs, 1))  # 4
print(available_eggs)               # 5
```

### Early Returns

An early return exits a function as soon as a condition is satisfied.

```python
def use_eggs(available_eggs, eggs_to_use):
    if eggs_to_use > available_eggs:
        return available_eggs

    return available_eggs - eggs_to_use
```

### Calling Functions from Other Functions

Functions can call other functions to reuse their functionality.

```python
def use_eggs(available_eggs, eggs_to_use):
    return available_eggs - eggs_to_use

def make_fried_egg(available_eggs):
    return use_eggs(available_eggs, 1)

print(make_fried_egg(3))  # 2
```

### Assigning Returned Values

Returning a value does not automatically update the original variable.

Assign the returned value to update it.

```python
available_eggs = use_eggs(available_eggs, 1)
```

---

## 14. String Translation

### str.maketrans()

Creates a character translation table.

The two-string form maps characters from the first string to corresponding characters in the second string.

Both strings must have equal lengths.

```python
trans_table = str.maketrans('abc', '123')

print(trans_table)
```

### translate()

Applies the translation table to a string.

```python
result = 'abcabc!'.translate(trans_table)

print(result)  # 123123!
```

Characters that are not included in the translation table remain unchanged.

---

## 15. Validating Integer Arguments

Python treats Boolean values as a subclass of integers.

```python
print(isinstance(True, int))   # True
print(isinstance(False, int))  # True
```

If a program needs an integer but should reject Boolean values, use:

```python
value = 5

if isinstance(value, int) and not isinstance(value, bool):
    print('Valid integer')
```

This is particularly useful when validating user input in functions.

---

## 16. Default Parameter Values

Default parameters provide a value when an argument is omitted.

```python
def get_sum(num_1, num_2=2):
    return num_1 + num_2

print(get_sum(3))     # 5
print(get_sum(3, 4))  # 7
```

Parameters with default values must follow parameters without default values.

---

## Important Concepts to Remember

| Concept | Remember |
|---|---|
| `print()` | Displays output |
| `input()` | Receives user input as a string |
| `type()` | Returns an object's type |
| `isinstance()` | Checks an object's type |
| `len()` | Returns the length |
| `str()` | Converts compatible values to strings |
| `int()` | Converts compatible values to integers |
| `float()` | Converts compatible values to floats |
| `bool()` | Converts values to Boolean |
| `round()` | Rounds numbers |
| `abs()` | Returns absolute values |
| `pow()` | Performs exponentiation |
| `sum()` | Adds iterable values |
| `all()` | Checks whether all elements satisfy a condition |
| `any()` | Checks whether at least one element satisfies a condition |
| `return` | Returns a value and exits a function |
| `pass` | Acts as a placeholder |
| `is` | Checks object identity |
| `==` | Checks value equality |

## Review Takeaways

The Python Basics course introduced the fundamental building blocks needed to create Python applications.

The most important lesson is understanding how to combine variables, data types, strings, mathematical operations, conditions, and functions to solve practical problems.

These concepts will serve as the foundation for more advanced Python topics, automation, scripting, and application development.