from datetime import datetime, timedelta
from random import randrange

def shared_birthday(birthdates):
    seen = set()

    for birthdate in birthdates:
        if isinstance(birthdate, str):
            birthdate = datetime.fromisoformat(birthdate)

        birthday = (birthdate.month, birthdate.day)
        if birthday in seen: return True
        seen.add(birthday)
    return False


def random_birthdates(number):
    start = datetime(2001, 1, 1)
    return [start + timedelta(days=randrange(365)) for _ in range(number)]


def estimated_probability_of_shared_birthday(number):
    match number:
        case number if number <= 1:
            return 0.0
        case number if number > 365:
            return 100
    probability_all_different = 1.0

    for people_present in range(number):
        probability_all_different *= (365 - people_present)/365
    return round((1-probability_all_different) * 100, 6)
