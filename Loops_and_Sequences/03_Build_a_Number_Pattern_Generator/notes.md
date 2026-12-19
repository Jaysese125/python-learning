# Build a Number Pattern Generator

In this lab, you build a function that returns a space-separated number pattern from `1` to `n`.

## Requirements (User Stories)

1. Define `number_pattern(n)` — takes one parameter, a positive integer `n`.
2. The function must use a `for` loop.
3. Return a string containing all integers `1` through `n` inclusive, separated by spaces.
   - Example: `number_pattern(4)` → `'1 2 3 4'`
4. If `n` is not an integer → return `'Argument must be an integer value.'`
5. If `n < 1` → return `'Argument must be an integer greater than 0.'`

## Approach

### Step 1 — Validate the argument type
Use `isinstance(n, int)` to make sure `n` is actually an integer.

```python
if not isinstance(n, int):
    return 'Argument must be an integer value.'
```

### Step 2 — Validate the range
Reject anything less than 1 (0, negatives).

```python
if n < 1:
    return 'Argument must be an integer greater than 0.'
```

### Step 3 — Build the string with a `for` loop
Start with an empty string. Loop through `range(1, n + 1)` and append each number.
Add a space after every number **except the last one**, so the result has no trailing space.

```python
numbers = ''
for number in range(1, n + 1):
    if number == n:
        numbers += f'{number}'
    else:
        numbers += f'{number} '
return numbers
```

### Why `range(1, n + 1)`?
`range(start, stop)` is **non-inclusive on `stop`**.
So `range(1, n + 1)` produces `1, 2, 3, ..., n`.

## Full Solution

```python
def number_pattern(n):
    if not isinstance(n, int):
        return 'Argument must be an integer value.'
    if n < 1:
        return 'Argument must be an integer greater than 0.'

    numbers = ''
    for number in range(1, n + 1):
        if number == n:
            numbers += f'{number}'
        else:
            numbers += f'{number} '
    return numbers
```

## First Version vs. Cleaner Version

### First attempt (using `enumerate`)
```python
def number_pattern(n):
    numbers = ''
    if not isinstance(n, int):
        return 'Argument must be an integer value.'
    if n < 1:
        return 'Argument must be an integer greater than 0.'
    else:
        for index, number in enumerate(range(1, n+1)):
            if index == n-1:
                numbers += f'{number}'
            else:
                numbers += f'{number} '
    return numbers
```

### What changed in the cleaner version
1. **`numbers = ''` moved after the validation checks** — clearer flow: validate first, then build.
2. **Removed `enumerate()`** — we don't actually need the index. Checking `number == n` is equivalent to `index == n - 1`, but `number == n` reads more directly.
3. **Removed the unnecessary `else` around the loop** — after validation we always return from the function, so the loop doesn't need to be wrapped.
4. **Simpler variable name** (`number` instead of `index, number`) — less noise.

## Key Concepts Practiced

- `isinstance(value, int)` for type validation.
- `range(1, n + 1)` — remember `stop` is excluded.
- `for` loop that builds a string with `+=`.
- f-strings to convert `int` → `str`.
- Avoiding trailing whitespace by handling the last item differently.
- **Early return** for validation errors.

## Edge Cases

| Input | Expected Output |
|---|---|
| `number_pattern(4)` | `'1 2 3 4'` |
| `number_pattern(1)` | `'1'` |
| `number_pattern('a')` | `'Argument must be an integer value.'` |
| `number_pattern(2.5)` | `'Argument must be an integer value.'` |
| `number_pattern(0)` | `'Argument must be an integer greater than 0.'` |
| `number_pattern(-5)` | `'Argument must be an integer greater than 0.'` |



