from itertools import islice
from unicodedata import iter_graphemes


def truncate(phrase):
    return ''.join(str(item) for item in islice(iter_graphemes(phrase), 5)).strip()
