# --- Basic Function ---
def add_one(num):
    return num + 1

print(add_one(66))  # 67

# --- List Comprehension ---
even_numbers = [num for num in range(21) if num % 2 == 0]
print(even_numbers)  # [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20]

numbers = [num for num in range(1, 6)]
print(numbers)  # [1, 2, 3, 4, 5]

# --- Filtering with a Named Function ---
def is_even(num):
    return num % 2 == 0

even_nums = list(filter(is_even, numbers))
print(even_nums)  # [2, 4]

# --- Simple Function to Square a Number ---
def square(num):
    return num ** 2

print(square(4))  # 16

# --- Using Lambda Instead of a Named Function ---
numbers = [1, 2, 3, 4, 5]

# x is the lambda parameter, applied to each item in numbers
even_numbers = list(filter(lambda x: x % 2 == 0, numbers))
print(even_numbers)  # [2, 4]

brands = ['Toyota', 'Mitsubishi', 'Honda', 'Mitsubishi', 'Nissan']
its_mitsubishi = list(filter(lambda x: x == 'Mitsubishi', brands))
print(its_mitsubishi)  # ['Mitsubishi', 'Mitsubishi']