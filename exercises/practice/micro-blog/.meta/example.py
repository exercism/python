from itertools import islice
from unicodedata import bidirectional, iter_graphemes


def truncate(phrase):
    phrase = ''.join(str(item) for item in islice(iter_graphemes(phrase), 5))

    if any(bidirectional(codepoint) in {'R', 'AL'} for codepoint in phrase):
        return phrase.lstrip()

    return phrase.rstrip()
