# --- 1. Basic range(stop) ---
print("--- Basic range(5) ---")
for num in range(5):
    print(num)
# Output: 0, 1, 2, 3, 4 (5 is not included because the stop argument is non-inclusive)

# --- 2. Using the start argument ---
print("\n--- Using range(2, 5) ---")
for num in range(2, 5):
    print(num)
# Output: 2, 3, 4 (Default start argument is 0, but we changed it to 2)

# --- 3. Using the step argument ---
print("\n--- Using range(3, 16, 3) ---")
for num in range(3, 16, 3):
    print(num)
# Start at 3 (included), stop at 16 (not included), step by 3
# Output: 3, 6, 9, 12, 15

# --- 4. Decrementing order (negative step) ---
print("\n--- Using range(15, 0, -3) ---")
for num in range(15, 0, -3):
    print(num)
# Output: 15, 12, 9, 6, 3

# --- 5. Converting a range to a list ---
print("\n--- Creating a list from range ---")
numbers = list(range(3, 16, 3))
print(numbers)
# Output: [3, 6, 9, 12, 15]