from unicodedata import iter_graphemes


def reverse(text):
    return "".join([str(item) for item in iter_graphemes(text)][::-1]).rstrip()
