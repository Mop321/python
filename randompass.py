def generator(length=12):
    """Generate a random password of given length."""
    import random
    import string

    if length < 4:
        raise ValueError("Password length should be at least 4 characters.")

    # Ensure the password has at least one lowercase, one uppercase, one digit, and one special character
    lowercase = random.choice(string.ascii_lowercase)
    uppercase = random.choice(string.ascii_uppercase)
    digit = random.choice(string.digits)
    special = random.choice(string.punctuation)

    # Fill the rest of the password length with a mix of all character types
    all_characters = string.ascii_letters + string.digits + string.punctuation
    remaining_length = length - 4
    remaining_characters = ''.join(random.choices(all_characters, k=remaining_length))

    # Combine all characters and shuffle them to ensure randomness
    password_list = list(lowercase + uppercase + digit + special + remaining_characters)
    random.shuffle(password_list)

    return ''.join(password_list)


print(generator(12))