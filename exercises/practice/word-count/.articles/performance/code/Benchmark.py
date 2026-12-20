#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Script for timing Word Count solutions.

Creates a timing table for multiple approaches to the Word Count problem in Python.

Created Dec 2026
@authors: yrahcaz7, bethanygarcia, colinleach
"""

import timeit
import numpy as np
import pandas as pd

import re
from collections import Counter, defaultdict
from itertools import chain
from string import punctuation


FINDITER_CONDITIONS = re.compile(r"[^_\s,:]+")
FINDALL_CONDITIONS = re.compile(r"[a-z0-9]+(?:'[a-z]+)?")
SUB_AND_SPLIT_CONDITIONS = re.compile(r'[\s_,"]+')


#region Functions to Time


def count_words_iteration_and_concatenation(phrase):
    phrase = phrase.lower() + '\n' # Lowercase the phrase and add a line feed to it.
    word_counts = {}
    new_word = ''

    for pos, value in enumerate(phrase): # enumerate() hands back both index and value
        if value.isalpha() or value.isdigit():
            new_word += value
        elif new_word and value == "'" and phrase[pos + 1].isalpha():
            new_word += value
        elif new_word:
            word_counts[new_word] = word_counts.get(new_word, 0) + 1
            new_word = ''

    return word_counts


def count_words_iteration_and_slicing(phrase):
    phrase = phrase.lower()
    word_counts = {}
    word_start_pos = 0

    for pos, value in enumerate(chain(phrase, ' ')):
        if value.isalnum():
            continue

        if pos > word_start_pos:
            if value == "'" and phrase[min(pos + 1, len(phrase) - 1)].isalpha():
                continue
            new_word = phrase[word_start_pos : pos]
            word_counts[new_word] = word_counts.get(new_word, 0) + 1

        word_start_pos = pos + 1

    return word_counts


def count_words_replace_and_dictionary(phrase):
    words = (phrase.replace(',', ' ')
                   .replace('_', ' ')
                   .lower()
                   .split()) # Returns a list, ready for further processing.

    counts = {} # <-- note this is a mutable dict.

    for word in words:
        word = word.strip(punctuation)
        if word:
            counts[word] = counts.get(word, 0) + 1

    return counts


def count_words_replace_and_comprehensions(phrase):
    cleaned = [word.strip(punctuation) for word in
               phrase.replace(',', ' ')
                     .replace('_', ' ')
                     .lower()
                     .split() if word]

    return {word : cleaned.count(word) for word in cleaned}


def count_words_replace_and_counter(phrase):
    words = (word.strip(punctuation)
             for word in phrase
             .replace(',', ' ')
             .replace('_', ' ')
             .lower().split()
             if word)

    return Counter(words)


def count_words_replace_and_defaultdict(phrase):
    words = (word.strip(punctuation)
             for word in phrase
             .replace(',', ' ')
             .replace('_', ' ')
             .lower().split()
             if word)

    counts = defaultdict(int)

    for word in words:
        counts[word] += 1

    return counts


def count_words_finditer_and_counter(phrase):
    return Counter(match.group().strip(punctuation) for match in
                   re.finditer(FINDITER_CONDITIONS, phrase.lower()))


def count_words_findall_and_counter(phrase):
    return Counter(FINDALL_CONDITIONS.findall(phrase.lower()))


def count_words_sub_and_split_and_counter(sentence):
    words = (re.sub(r'\A\W+', '', re.sub(r'\W+\Z', '', word))
             for word in SUB_AND_SPLIT_CONDITIONS.split(sentence.lower()) if word)

    return Counter(words)


def count_words_translate_and_counter(phrase):
    cleaner = phrase.maketrans({key: ' ' for key in ".,:-_!@$%^&"})
    cleaned = phrase.translate(cleaner).lower().split()
    results = Counter(stripped for word in cleaned
              if (stripped := word.strip("\"'")))

    return results


def count_words_filter_and_counter(sentence):
    words = filter(None, (
        word.strip(punctuation)
        for word in sentence
            .lower()
            .replace("_", " ")
            .replace(",", " ")
            .split()
    ))
    return Counter(words)


#endregion


#region Timing Code


# Input data setup
inputs = [
    "one of each",
    "one fish two fish red fish blue fish",
    "one of each \n one fish two fish red fish blue fish \n rah rah ah ah ah	roma roma ma	ga ga oh la la	want your bad romance",
    "word  one of each  one fish two fish red fish blue fish  one,two,three  one,\ntwo,\nthree  car: carpet as java: javascript!!&@$%^&  testing, 1, 2 testing  go Go GO Stop stop  'First: don't laugh. Then: don't cry. You're getting it.'  Joe can't tell between 'large' and large.  Joe can't tell between app, apple and a.   multiple   whitespaces  ,\n,one,\n ,two \n 'three'  can, can't, 'can't'  rah rah ah ah ah	roma roma ma	ga ga oh la la	want your bad romance  hey,my_spacebar_is_broken  ''hey''",
    "word  one of each  one fish two fish red fish blue fish  one,two,three  one,\ntwo,\nthree  car: carpet as java: javascript!!&@$%^&  testing, 1, 2 testing  go Go GO Stop stop  'First: don't laugh. Then: don't cry. You're getting it.'  Joe can't tell between 'large' and large.  Joe can't tell between app, apple and a.   multiple   whitespaces  ,\n,one,\n ,two \n 'three'  can, can't, 'can't'  rah rah ah ah ah	roma roma ma	ga ga oh la la	want your bad romance  hey,my_spacebar_is_broken  ''hey''  " * 5,
]


# Set up columns and rows for Pandas dataframe
col_headers = [f"Length: {len(item)}" for item in inputs]

row_headers = [
    "String iteration and concatenation with `dict.get()`",
    "String iteration and slicing with `dict.get()`",
    "`str.replace()` with `dict.get()`",
    "`str.replace()` with comprehensions",
    "`str.replace()` and `collections.Counter()`",
    "`str.replace()` and `collections.defaultdict()`",
    "`re.finditer()` with `collections.Counter()`",
    "`re.findall()` with `collections.Counter()`",
    "`re.sub()` and `re.split()` with `collections.Counter()`",
    "`str.translate()` with `collections.Counter()`",
    "`filter()` with `collections.Counter()`",
]

# Empty dataframe will be filled in one cell at a time later.
df = pd.DataFrame(np.nan, index=row_headers, columns=col_headers)

# Function list to call when timing.
functions = [
    count_words_iteration_and_concatenation,
    count_words_iteration_and_slicing,
    count_words_replace_and_dictionary,
    count_words_replace_and_comprehensions,
    count_words_replace_and_counter,
    count_words_replace_and_defaultdict,
    count_words_finditer_and_counter,
    count_words_findall_and_counter,
    count_words_sub_and_split_and_counter,
    count_words_translate_and_counter,
    count_words_filter_and_counter,
]

# Run timings using timeit.autorange(). Run each set 3 times.
for function, title in zip(functions, row_headers):
    timings = [
        [
            timeit.Timer(lambda: function(data), globals=globals()).autorange()[1]
            / timeit.Timer(lambda: function(data), globals=globals()).autorange()[0]
            for data in inputs
        ]
        for rounds in range(3)
    ]

    # Only the fastest cycle counts.
    timing_result = min(timings)

    # Print results.
    print(title, f"timings: {timing_result}")

    # Insert results into the dataframe.
    df.loc[title, "Length: 11":"Length: 2460"] = timing_result

# The next bit is useful for updating `content.md` with new results.
pd.options.display.float_format = "{:,.2e}".format
print("\nDataframe in Markdown format:\n")
print(df.to_markdown(floatfmt=".2e", numalign="center"))


#endregion
