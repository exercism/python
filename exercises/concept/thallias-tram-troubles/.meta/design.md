# Design

## Goal

Teach students to recognize the shared interface of Python's sequence types and use it to write functions that work across several representations of the same data.
Consolidate earlier work with strings, lists, and tuples rather than introduce each type again.

## Story

Thallia is an intern helping a tram company improve information for passengers and staff.
Her tools support customer service, maintenance notices, promotional stops, return journeys, and station signs.
Different systems represent routes differently — some use lists or tuples of stop names, while the maintenance system uses strings of station codes.
An incoming signage transmission supplies numeric station IDs as bytes.
These representations give shared sequence operations a practical purpose without requiring route-planning algorithms.

## Learning Objectives

- Recognize indexing, slicing, and iteration as interfaces shared across sequence types.
- Use positive and negative indexes to retrieve elements.
- Find a stop's position using the shared `.index()` method.
- Distinguish an element from a subsequence containing that element.
- Select a contiguous section using inclusive start and exclusive stop boundaries.
- Use a positive step to select alternating elements.
- Reverse a sequence using a negative step.
- Reuse an implementation across lists, tuples, and strings where their operations fit the task.
- Recognize that indexing or iterating over bytes supplies integers.
- Use those integers to index a supplied lookup tuple and build a list of display labels.
- Respect the return-type and input-preservation contracts of each task.

## Tasks

### 1. Find a Stop

Agreed signatures: `get_stop(route, position)` and `get_stop_position(route, stop)`.
Route examples use lists or tuples of stop names and strings of station codes.
The supplied position always identifies an existing element, and a stop supplied for lookup is always present.
For string routes, the lookup value is a single station code.
The position lookup returns the first matching zero-based index without changing the route.
Neither function requires error handling for absent stops.

Help customer service retrieve a stop by position or find the position of a known stop.
Support positions counted from the beginning and from the end.
Return the selected element itself, including a nested element if supplied, rather than wrapping or flattening it.
Use the same implementation for the supported input representations.

### 2. Identify Stops Affected by Maintenance

Agreed signature: `get_affected_stops(route, start, stop)`.
Accept lists, tuples, and strings with positive or negative integer slice boundaries.
Boundaries may extend beyond the route, and an empty selection returns an empty sequence of the input type.

Select the contiguous section affected by scheduled maintenance using supplied start and stop boundaries.
The maintenance scheduling system uses strings of station codes, giving string slicing a natural role.
The same operation should also work with route lists or tuples where specified.
Return a subsequence of the input's type without changing the input.

### 3. Find Promotional Stops

Agreed signature: `get_promotion_stops(route)`.
Accept lists, tuples, and strings without duplicate stops.
Selection is forward only, with empty and singleton routes supported.
Do not require deduplication or backward variants.

A discount promotion is available at alternating stops along a route.
Select the first stop and every other stop afterward — positions `0`, `2`, `4`, and so on.
Return a subsequence of the input's type without changing the input.
State the starting position explicitly rather than relying on an ambiguous phrase such as "every second stop."

### 4. Plan the Return Journey

Agreed signature: `get_return_route(route)`.
Accept lists, tuples, and strings, including empty and singleton routes.
Return all elements in reverse order while preserving the input type and leaving the input unchanged.

A passenger has recorded the stops on an outward journey and wants to travel back the same way.
Show that recorded journey in reverse order for the customer-service agent.
Establish that this service visits the same stops in both directions.
Return a reversed subsequence of the input's type without changing the input.
The input is the recorded journey, not a location requiring nearest-station lookup.

### 5. Prepare Station Signs from a Transmission

Agreed signature: `get_station_signs(transmission)`.
The onboard upcoming-stops sign receives compact station IDs over a dedicated radio link.
Supply the five-entry `STATION_SIGNS` tuple in both the stub and exemplar, with valid IDs from `0` through `4`.
An empty message returns an empty list.

Read numeric station IDs from a bytes transmission and produce a list of readable signs.
Supply a tuple of signs that combines each station's symbol and label.
Each byte is an integer index into that tuple, so iteration and indexing work together to translate the message into signs.
Return a list of labels in transmission order, including repeated IDs.
Explain the message format and supply the lookup and byte-literal examples in the exercise material.
No encoding or decoding knowledge is required.

## Teaching Boundaries

The first four tasks demonstrate shared operations across multiple representations.
They need not each cover every sequence type.
The signage task gives bytes a focused role and deliberately returns a different type from its input.

The full concept document covers more than this exercise needs, including slice assignment, string reconstruction, and shared references.
Do not add an exercise task merely to cover every section of that document.
Keep the detour/reconstruction task for a possible follow-on rather than adding a sixth task here.
Review the concept document's summary example against the final tasks before publication so it does not inadvertently supply an exercise answer.

## Prerequisites and Scaffolding

The current registration lists `strings`, `lists`, and `tuples` as prerequisites.
Basic functions, numbers, and loops are already available through their prerequisite chains.
Use existing knowledge without adding a prerequisite for every operation mentioned in the full concept document.

Provide a small introduction to the bytes behavior needed for signage: integer elements, supplied station IDs, and the lookup tuple.
Avoid dictionary lookups, comprehensions, classes, or a separate binary-data prerequisite for this task.
The exercise introduction should explain only what the agreed tasks require, with examples appropriate to their specific contracts.
Leave the concept document's current examples unchanged while designing the exercise.

## Testing and Hints

Stub and exemplar functions use matching descriptive docstrings with explicit parameter and return types instead of type annotations.

Use behavioral tests to check values, ordering, return types, and unchanged inputs where specified.
For shared operations, choose representative lists, tuples, and strings rather than duplicate every case across every type.
Use subtests where several inputs demonstrate the same behavior, but prefer separate methods when they make distinct cases clearer.
For subtests, follow the track convention: enumerate variants from `1` and pass `f"variation #{variant}"` as the subtest message, retaining useful named input and expected-value details.
The draft subtests follow this convention, with final label and case-detail review still required before publication.
Group tests by task using the track's existing task markers.

Cover negative indexes, empty and singleton subsequences, odd and even route lengths for promotions, and empty return journeys where the task contracts permit them.
Vary station names and include six- and seven-stop routes across the first four tasks.
For signage, cover ordering, repeated station IDs, all five lookup entries, an empty transmission, and a message longer than the lookup tuple.
Settle valid-input guarantees before adding tests for invalid indexes, unsupported types, or unknown station IDs.
Do not require a particular implementation through source inspection.

Task-aligned hints are required because concept-exercise tests are hidden in the online interface.
Instructions must state each function's inputs, expected result, boundary rules, and mutation behavior without relying on the tests to disclose requirements.
Hints should address likely misunderstandings, including stop exclusion, the first promotional position, reverse traversal, and integer elements from bytes.
Develop the instructions, hints, exemplar, and tests together after agreeing the function contracts.

## Out of Scope

- Fastest routes, transfer optimization, or searching a transport network.
- Nearest-station calculations or timetable arithmetic.
- Unicode grapheme handling, text encoding, or decoding.
- In-place route updates, slice assignment, or deep-copy exercises.
- Generic iterable support, generators, custom sequence classes, or formal protocols.
- Mandatory comprehensions, advanced type annotations, or syntax-analysis tooling.

## Review and Follow-On Work

All five task contracts now have matching stub/exemplar functions, instruction examples, hints, and draft tests.
Review the task prose and coverage together.
The tests use numbered variations and named failure messages for returned values, return types, and changed list inputs.
Three small message-building helpers centralize repeated wording while each test retains its own inputs, expectations, and assertions.
The exercise introduction provides focused reminders and a short bytes illustration without giving the task implementations.
Metadata blurbs and the displayed title now match the exercise.
Review the complete exercise and contributor attribution before publication.
A practice follow-on can combine these tools into a larger route-information workflow without adding a sixth task here.

## Tooling and Attribution

No exercise-specific analyzer or representer behavior is planned.
The exercise is registered as beta, with the five tasks aligned across the documents, exemplar, stub, and tests.
Preserve the original contributor credits from [PR #3220][original-proposal] while replacing its unfinished task design.
The historical `thallias-tram-troubles` slug and filenames are retained, with the displayed title "Thallia's Tram Troubles" matching the character in the instructions.

[original-proposal]: https://github.com/exercism/python/pull/3220
