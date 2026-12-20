# Build a PIN Extractor

In this workshop, we built a function that extracts a PIN from a multi-line poem. Each digit of the PIN is hidden in one line of the poem.

## The Rule
The **nth digit** of the PIN is the **length of the nth word in the nth line**.

Example:
```
Stars and the moon      →  word[0] = "Stars" → length 5 → digit '5'
shine in the sky        →  word[1] = "in"    → length 2 → digit '2'
white and               →  word[2] missing   → '0'
until the end of the night → word[3] = "of"  → length 2 → digit '2'
```

PIN: `5202`

## Building the Extractor

### 1. Function skeleton
Start with a function and a `pass` placeholder:
```python
def pin_extractor(poem):
    pass
```

### 2. Prepare variables and a test poem
Use a multi-line string (`'''...'''`) for the poem. Inside the function, create an empty string to collect digits:
```python
secret_code = ''
```

### 3. Split the poem into lines
```python
lines = poem.split('\n')
```
`split('\n')` breaks the string at every newline.

### 4. Loop over lines with their index
Use `enumerate()` so we have both the line and its position:
```python
for line_index, line in enumerate(lines):
    words = line.split()
```

### 5. Grab the nth word of the nth line
```python
if len(words) > line_index:
    secret_code += str(len(words[line_index]))
```
- `len(words) > line_index` checks the line is long enough.
- `str(len(words[line_index]))` converts the word's length to a digit.
- `+=` appends it to the growing PIN.

### 6. Handle short lines (edge case)
If a line has too few words, its digit should be `'0'`:
```python
else:
    secret_code += '0'
```

### 7. Return the result
```python
return secret_code
```

## Scaling to Multiple Poems

Instead of one poem at a time, accept a **list** of poems:
- Wrap the body in a `for poem in poems:` loop.
- Use a list `secret_codes = []` to collect each PIN.
- Append each `secret_code` at the end of its inner loop.
- Return `secret_codes` (a list of strings).

```python
def pin_extractor(poems):
    secret_codes = []
    for poem in poems:
        secret_code = ''
        lines = poem.split('\n')
        for line_index, line in enumerate(lines):
            words = line.split()
            if len(words) > line_index:
                secret_code += str(len(words[line_index]))
            else:
                secret_code += '0'
        secret_codes.append(secret_code)
    return secret_codes
```

## Key Concepts Practiced
- `def` function with parameters and `return`.
- `pass` as a temporary placeholder inside a function.
- Multi-line strings with `'''` or `"""`.
- `str.split('\n')` for line breaks, `str.split()` for word breaks.
- `enumerate()` to track line indices.
- `+=` for string concatenation.
- `str()` to convert an int to a string for concatenation.
- `append()` to build a result list.
- Handling edge cases (lines shorter than expected).