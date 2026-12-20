
full_dot = '●'
empty_dot = '○'


def create_character(name, strength, intelligence, charisma):

    # Validate character name
    if not isinstance(name, str):
        return 'The character name should be a string'

    if name == '':
        return 'The character should have a name'

    if len(name) > 10:
        return 'The character name is too long'

    if ' ' in name:
        return 'The character name should not contain spaces'

    # Validate character stats
    stats = (strength, intelligence, charisma)

    if not all(isinstance(stat, int) and not isinstance(stat, bool) for stat in stats):
        return 'All stats should be integers'

    if any(stat < 1 for stat in stats):
        return 'All stats should be no less than 1.'

    if any(stat > 4 for stat in stats):
        return 'All stats should be no more than 4'

    # Validate total starting points
    if sum(stats) != 7:
        return 'The character should start with 7 points'

    # Generate character stat bars
    strength_bar = full_dot * strength + empty_dot * (10 - strength)
    intelligence_bar = full_dot * intelligence + empty_dot * (10 - intelligence)
    charisma_bar = full_dot * charisma + empty_dot * (10 - charisma)

    return (
        f'{name}\n'
        f'STR {strength_bar}\n'
        f'INT {intelligence_bar}\n'
        f'CHA {charisma_bar}'
    )


# Example usage
if __name__ == '__main__':
    print(create_character('ren', 4, 2, 1))
