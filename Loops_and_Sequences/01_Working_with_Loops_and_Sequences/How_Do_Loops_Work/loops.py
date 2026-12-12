# --- 1. Basic For Loop ---
cars = ['Galant', 'Sentra', 'Lancer']

# Print each element in the list
for model in cars:
    print(model)
# Output: Galant, Sentra, Lancer

print("\n--- 2. Looping through Strings ---")
# Loop through the letters of a specific string
for letter in cars[0]:
    print(letter) 
# Output: G, a, l, a, n, t

print("\n--- 3. Nested For Loops ---")
models = cars
brands = ['Mitsubishi', 'Mazda']

for model in models:
    for brand in brands:
        print(brand, model)
# Output will be:
# Mitsubishi Galant
# Mazda Galant
# Mitsubishi Sentra
# Mazda Sentra
# Mitsubishi Lancer
# Mazda Lancer

print("\n--- 4. While Loop (Guessing Game) ---")
num_to_guess = 3
guess = 0

# We need a function that returns the guess so the while loop can check it
def guessnum():
    user_guess = int(input('Enter Your Guess (1-5): '))
    if user_guess != num_to_guess:
        print('Try Again')
    return user_guess

while guess != num_to_guess:
    guess = guessnum() # Update the global 'guess' variable

print('You got It!')

print("\n--- 5. Break and Continue ---")
# Break stops the loop entirely
for car in cars:
    if car == 'Sentra':
        break
    print(car)
# Output: Galant

# Continue skips the current iteration and moves to the next
for car in cars:
    if car == 'Sentra':
        continue
    print(car)
# Output: Galant, Lancer

print("\n--- 6. Else Clause with Loops ---")
# The 'else' block belongs to the 'for' loop, not the 'if' statement.
# It runs only if the loop finishes completely without hitting a 'break'.
words = ['sky', 'apple', 'rhythm', 'fly']

for word in words:
    for letter in word:
        if letter.lower() in 'aeiou':
            print(f"'{word}' contains the vowel '{letter}'")
            break # Stops the inner loop if a vowel is found
    else:
        # This 'else' belongs to the inner 'for' loop!
        # It runs if the inner loop finishes without breaking (meaning no vowels)
        print(f"'{word}' has no vowels")