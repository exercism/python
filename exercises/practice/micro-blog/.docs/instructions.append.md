# Instructions append


## How this Exercise is Implemented in Python

Microblog asks you to truncate input strings to 5 characters.
But there is a [difference between what human readers _interpret_ as 5 characters, and what computers interpret as the elements of a string][how-unicode-actually-works].
In this version, we ask that you truncate the input string into 5 **_user perceived_** characters, and trim any trailing whitespace.
However, spaces _between words_ should count toward the character limit, and whether whitespace is considered "trailing" depends on how it is displayed (i.e., it differs based on whether the language is left-to-right or right-to-left).


This exercise uses features introduced in [`Python 3.15.2`][whats-new-in-3.15.2].
In particular, changes to the [unicodedata module][unicodedata] and the Unicode database included with core Python.
For additional information, see:

- [Short Introduction to Unicode and UTF-8][short-intro-to-unicode-utf8]
- [Unicode Facts You Should Know][unicode-facts]
- [Unicode How-To from the Python Docs][how-to-unicode]
- [Unicode 17 (_version used in Python 3.15.2_)][unicode-17]
- [Unicode DB][unicode-db]


While it is _possible_ to solve this in earlier versions of Python, it is very  difficult to do so without a third party library.

Should you want to take on the challenge of manual parsing without using 3rd-party libraries or Python `3.15.2`, the following resources might be helpful:

- [Unicode Text Segmentation][unicode-text-segmentation]
- [Let's Stop Ascribing Meaning to Code Points][no-meaning-codepoints]
- [Breaking Our Latin-1 Assumptions][assuming-latin-1]
- [The Dark Corners of Unicode][unicode-dark]
- [String Length Differs Between Programming Languages][unicode-string-length]
- [Unicode Characters, Code Points, and Graphemes in Regular Expressions][regex-unicode]
- [Unicode Boundaries in Regex][unicode-boundaries-in-regex]
- [Grapheme Clusters and Terminal Emulators][graphemes-and-terminals]


[assuming-latin-1]: https://manishearth.github.io/blog/2017/01/15/breaking-our-latin-1-assumptions/
[graphemes-and-terminals]: https://mitchellh.com/writing/grapheme-clusters-in-terminals
[how-to-unicode]: https://docs.python.org/3/howto/unicode.html#unicode-howto
[how-unicode-actually-works]: https://dev.to/neuraldownload/how-unicode-actually-works-jdf
[no-meaning-codepoints]: https://manishearth.github.io/blog/2017/01/14/stop-ascribing-meaning-to-unicode-code-points/
[regex-unicode]: https://www.regular-expressions.info/unicodechars.html
[short-intro-to-unicode-utf8]: https://adamadam.blog/2025/03/28/short-introduction-to-unicode-and-utf-8/
[unicode-17]: https://www.unicode.org/versions/Unicode17.0.0/
[unicode-boundaries-in-regex]: https://www.regular-expressions.info/unicodeboundaries.html
[unicode-dark]: https://eev.ee/blog/2015/09/12/dark-corners-of-unicode/
[unicode-db]: https://www.unicode.org/Public/17.0.0/ucd/
[unicode-facts]: https://adamadam.blog/2025/04/22/unicode-facts-you-should-know/
[unicode-string-length]: https://adamadam.blog/2025/04/23/string-length-differs-between-programming-languages/
[unicode-text-segmentation]: https://www.unicode.org/reports/tr29/
[unicodedata]: https://docs.python.org/3/library/unicodedata.html
[whats-new-in-3.15.2]: https://docs.python.org/3/whatsnew/3.15.html
