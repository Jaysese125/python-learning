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


poem = '''Stars and the moon
shine in the sky
white and
until the end of the night'''

poem2 = '''The grass is green
here and there
hoping for rain
before it turns yellow'''

poem3 = '''There
once
was
a
dragon'''

print(pin_extractor([poem, poem2, poem3]))


def get_words_from_pins(poems, pins):
    # Make an empty list to store extracted words for all poems
    all_extracted_words = []

    # Pair each poem with its PIN using zip()
    for poem, pin in zip(poems, pins):
        # List to hold recovered words for the current poem
        poem_words = []

        # Split the poem into lines
        lines = poem.split('\n')

        # Loop over the PIN digits with their indices.
        # Each digit corresponds to a line index in the poem.
        for line_index, digit in enumerate(pin):
            # Skip '0' digits (means no word at that position)
            # and skip if the poem has fewer lines than the PIN
            if digit != '0' and line_index < len(lines):
                # Split the current line into words
                words = lines[line_index].split()

                # Check:
                # 1. The line has a word at line_index
                # 2. That word's length matches the PIN digit
                if len(words) > line_index and len(words[line_index]) == int(digit):
                    # Add the matching word to the list
                    poem_words.append(words[line_index])

        # After processing this poem, add its recovered words
        # to the overall results list
        all_extracted_words.append(poem_words)

    return all_extracted_words


poems = [poem, poem2, poem3]
pins = pin_extractor(poems)
print(get_words_from_pins(poems, pins))