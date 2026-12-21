def calculate_average(numbers):
    """Return the average of numbers, or 0 for an empty/None input."""
    if not numbers:
        return 0
    total = 0
    for num in numbers:
        total += num
    return total / len(numbers)


def get_user_name(user):
    """Return the user's name uppercased, or "" if it is unavailable."""
    if not user:
        return ""
    name = user.get("name")
    if not isinstance(name, str):
        return ""
    return name.upper()
