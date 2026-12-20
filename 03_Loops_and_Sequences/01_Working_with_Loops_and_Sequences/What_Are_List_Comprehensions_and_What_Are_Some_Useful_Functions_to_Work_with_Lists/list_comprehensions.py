even_numbers = []
# empty list
for num in range(21):
    # every integer in range 0-20
    if num % 2 == 0:
        # if integer modulo to 2 = 0 meaning integer is even
        even_numbers.append(num)
            # add the num to even_number list
print(even_numbers)
# prints the lists


# List Comprehesion
# Putting the code in the list
even_numbers = [num for num in range(21) if num % 2 == 0]
print(even_numbers)

# List comprehension with conditional expression
numbers = [num for num in range(1, 6)]
print(numbers)
result = [(num, 'Even') if num % 2 == 0 else (num, 'Odd') for num in numbers]
print(result)


# Filtering lists
brands = ['Toyota', 'Mitsubishi', 'Honda', 'Mitsubishi', 'Nissan']
def is_mitsubishi(brand):
    return brand == 'Mitsubishi'
its_mitsubishi = list(filter(is_mitsubishi, brands))
print(its_mitsubishi)

words = ['tree', 'sky', 'mountain', 'river', 'cloud', 'sun']
def is_long_word(word):
    return len(word) > 4
long_words = list(filter(is_long_word, words))
print(long_words)
# ['mountain', 'river', 'cloud']

# Map Function
numbers = [num for num in range(1, 6)]
# making a list 1-5
def to_addone(num):
    # making function
    return num + 1
        # if a number passed to this function
        # it will return the number plus one
sum = list(map(to_addone, numbers))
# every number in numbers list passed to the function
# with the help of map function
# then the result will go to the sum list
print(sum)

# FILTER VS MAP
numbers = [num for num in range(1, 6)]
def to_addone(num):
    return num < 3
result = list(filter(to_addone, numbers))
print(result)
# [1, 2]

numbers = [num for num in range(1, 6)]
def to_addone(num):
    return num < 3
result = list(map(to_addone, numbers))
print(result)
# [True, True, False, False, False]


# Adding up values with sum()

#    total = sum(numbers)
#TypeError: 'list' object is not callable
#This happened because we used sum as a variable name
# so we need to use del

del sum
numbers = [num for num in range(1, 6)]
total = sum(numbers)
print(total) # 15

# With start argument
total = sum(numbers, 2)
# Adds 2 in the total
print(total) # 17

# Another version
total = sum(numbers, start = 10)
# Adds 10 in the total
print(total) # 25