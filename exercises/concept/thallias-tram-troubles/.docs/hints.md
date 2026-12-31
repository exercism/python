# Hints

## 1. Find a stop

- Lists, tuples, and strings all support positional indexing with square brackets.
- A negative index selects from the end — no separate calculation or reversal is needed.
- Return the selected element directly, rather than wrapping it in another collection or converting it.
- The `.index()` method finds the first position matching a supplied value.
- That method works on lists, tuples, and strings, and already returns a zero-based index.

## 2. Identify stops affected by maintenance

- A slice selects a section and returns the corresponding sequence type.
- A slice start boundary is included, while its stop boundary is excluded.
- Slicing already handles negative boundaries, boundaries beyond the route, and empty results.
- Remember: you do not need to convert the route or write a separate branch for each input type.

## 3. Find promotional stops

- A slice can select regularly spaced elements using a step.
- The first promotional stop is at position `0`, followed by positions `2`, `4`, and so on.
- Use the same forward selection for every supported sequence type.
- An empty or one-stop route does not need a separate branch when using slicing.

## 4. Plan the return journey

- A negative slice step moves backward through a sequence.
- Omitting both boundaries with a step of `-1` includes every element, from last to first.
- Slicing returns the corresponding sequence type without changing the input.
- The list method `.reverse()` changes its input in place and is not available on every supported type.

## 5. Prepare the upcoming-stops sign

- Iterating over a bytes object supplies integer values, one for each byte.
- Each station ID can be used directly as an index into `STATION_SIGNS`.
- Start with an empty list and collect one label per transmitted ID, keeping the same order.
- Do not remove repeated IDs or sort the message.
