def number_pattern(n):
    # 1. Type check first — must be an int
    if not isinstance(n, int):
        return 'Argument must be an integer value.'

    # 2. Range check — must be at least 1
    if n < 1:
        return 'Argument must be an integer greater than 0.'

    # 3. Build the pattern string
    numbers = ''
    for number in range(1, n + 1):
        # Last number has no trailing space
        if number == n:
            numbers += f'{number}'
        else:
            numbers += f'{number} '
    return numbers


# --- Test cases ---
print(number_pattern(4))    # '1 2 3 4'
print(number_pattern(1))    # '1'
print(number_pattern('a'))  # 'Argument must be an integer value.'
print(number_pattern(2.5))  # 'Argument must be an integer value.'
print(number_pattern(0))    # 'Argument must be an integer greater than 0.'
print(number_pattern(-5))   # 'Argument must be an integer greater than 0.'