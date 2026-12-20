# How Do Loops Work?

Loops are used to repeat a block of code. In this lesson, you will learn how to work with different types of loops in Python.

## Using `for` Loops
The `for` loop is used to iterate over a sequence (like a list, string, or tuple). 

```python
programming_languages = ['Rust', 'Java', 'Python', 'C++']

for language in programming_languages:
    print(language)
```
*Note: The `print` statement must be indented inside the loop. Without indentation, you will get an `IndentationError`.*

## Looping through Other Iterables
You can use a `for` loop to iterate through other iterables, like a string. This will loop through each character:

```python
for char in 'code':
    print(char)
# Output: c, o, d, e
```

## Nesting `for` Loops
You can nest `for` loops inside each other. The outer loop runs once for every iteration of the inner loop.

```python
categories = ['Fruit', 'Vegetable']
foods = ['Apple', 'Carrot', 'Banana']

for category in categories:
    for food in foods:
        print(category, food)
```
*(This will print "Fruit Apple", "Fruit Carrot", etc., then "Vegetable Apple", etc.)*

## Using `while` Loops
A `while` loop repeats a block of code *as long as* a condition remains `True`. 

```python
secret_number = 3
guess = 0

while guess != secret_number:
    guess = int(input('Guess the number (1-5): '))
    if guess != secret_number:
        print('Wrong! Try again.')

print('You got it!')
```
The loop keeps prompting the user until they guess the correct number.

## Using `break` and `continue`
Python supports the `break` and `continue` statements to control loop flow.

### The `break` statement
Stops the execution of the loop entirely.
```python
developer_names = ['Jess', 'Naomi', 'Tom']

for developer in developer_names:
    if developer == 'Naomi':
        break
    print(developer)
# Output: Jess (The loop stops completely when it hits Naomi)
```

### The `continue` statement
Skips the current iteration and moves to the next one.
```python
for developer in developer_names:
    if developer == 'Naomi':
        continue
    print(developer)
# Output: Jess, Tom (It skips Naomi but continues the loop)
```

## Adding an `else` Clause to a Loop
Both `for` and `while` loops can be combined with an `else` clause. The `else` block is executed **only if the loop completes normally** (i.e., it is *not* terminated by a `break` statement).

```python
words = ['sky', 'apple', 'rhythm', 'fly', 'orange']

for word in words:
    for letter in word:
        if letter.lower() in 'aeiou':
            print(f"'{word}' contains the vowel '{letter}'")
            break
    else:
        # This runs if the inner 'for' loop finishes without breaking (no vowels found)
        print(f"'{word}' has no vowels")
```
