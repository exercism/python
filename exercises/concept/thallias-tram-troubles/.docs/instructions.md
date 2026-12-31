# Instructions

Your classmate Thallia has just won an internship with the city's premier tram company.
Her goal for the term of the internship is to improve communications with the ridership and promote special services.
She's decided to focus on writing several apps that can run on station platforms, the tram website, and rider's phones.
Since writing all these apps is a big task, she's asked that the tram company recruit you to help with the project.

## 1. Find a stop

The company's website, mobile displays, and customer-service tools all need to retrieve stops from a route.
Some systems supply lists or tuples of stop names, while others supply strings of station codes.
Thallia wants small shared functions that work across these formats, so each system can use the results in its own display.

Implement `get_stop(route, position)` to return the element at the supplied position.
Positions start at `0`, and negative positions count from the end, starting at `-1`.
The position will always identify an existing element.
Return that element unchanged, and leave the route unchanged.

```python
>>> get_stop(["Depot", "Museum", "Market", "Harbor"], 1)
'Museum'
>>> get_stop(("Depot", "Museum", "Market", "Harbor"), -1)
'Harbor'
>>> get_stop("DMRH", 1)
'M'
```

Sometimes an agent knows the stop's name or code and needs its position in the route instead.
Implement `get_stop_position(route, stop)` to return its zero-based index without changing the route.
The stop will always be present.
For a string route, `stop` will be a single station code.
If the stop occurs more than once, return the first matching position.

```python
>>> get_stop_position(["Depot", "Museum", "Market", "Harbor"], "Depot")
0
>>> get_stop_position(("Depot", "Museum", "Market", "Harbor"), "Harbor")
3
>>> get_stop_position("DMRH", "R")
2
```

## 2. Identify stops affected by maintenance

The maintenance crew's scheduling tool stores routes as strings of station codes.
When track maintenance affects a section of a route, the customer-service team needs to know which stops belong in the notice.
Other systems supply lists or tuples of stop names, so Thallia wants this tool to work with those formats too.

Implement `get_affected_stops(route, start, stop)` to return the affected section.
Include the element at `start` and exclude the element at `stop` — it marks the first unaffected stop after the section.
Both boundaries are integers and may be negative, counting from the end of the route.

```python
>>> get_affected_stops("DMRH", 1, 3)
'MR'
>>> get_affected_stops(("Depot", "Museum", "Market", "Harbor"), 1, -1)
('Museum', 'Market')
```

Here, "Museum" and "Market" are affected, while "Harbor" is the first unaffected stop after the section.
The function should leave the input unchanged and return a sequence of the same type: a string for a string, a tuple for a tuple, or a list for a list.

Boundaries can extend beyond the route — include only the available elements.
If the section selects no elements, return an empty sequence of the same type.

```python
>>> get_affected_stops(["Depot", "Museum", "Market", "Harbor"], 2, 10)
['Market', 'Harbor']
>>> get_affected_stops("DMRH", 3, 1)
''
```

## 3. Find promotional stops

The tram company is running a discount promotion at alternating stops along each route.
Thallia needs to identify the participating stops for passenger notices.

Implement `get_promotion_stops(route)` to select the first stop and every other stop afterward — positions `0`, `2`, `4`, and so on.
Work forward through the route, keeping the selected stops in their original order.
Routes may be lists or tuples of stop names, or strings of station codes, and will not contain duplicate stops.
Return a sequence of the same type as the input without changing the original route.

```python
>>> get_promotion_stops(["Depot", "Museum", "Market", "Harbor", "Park"])
['Depot', 'Market', 'Park']
>>> get_promotion_stops("DMRH")
'DR'
```

An empty route returns an empty sequence of the same type.
A route with just one stop includes that stop in the promotion.

## 4. Plan the return journey

A passenger has saved the stops from their outward journey and asks customer service for help getting back.
This tram service visits the same stops in both directions, so the return journey follows those stops in reverse order.
Thallia needs a function the agent can use with any of the route formats.

Implement `get_return_route(route)` to return every element in reverse order.
The route may be a list or tuple of stop names, or a string of station codes.
Preserve the input's sequence type and leave the original route unchanged.

```python
>>> get_return_route(["Depot", "Museum", "Market", "Harbor"])
['Harbor', 'Market', 'Museum', 'Depot']
>>> get_return_route("DMRH")
'HRMD'
```

An empty route returns an empty sequence of the same type.
A journey with just one stop returns a sequence containing that stop.

## 5. Prepare the upcoming-stops sign

The trams receive upcoming-stop information over a dedicated radio link rather than an internet connection.
Each message is a bytes sequence of numeric station IDs.
Thallia needs to turn those IDs into readable labels for the onboard sign.

The supplied `STATION_SIGNS` tuple contains the station symbols and names:

```python
STATION_SIGNS = (
    "D: Depot",
    "M: Museum",
    "R: Market",
    "H: Harbor",
    "P: Park",
)
```

Each station ID is a zero-based index into this tuple: `0` identifies "D: Depot", `1` identifies "M: Museum", and so on.
All transmitted IDs will be valid indexes into the supplied tuple.

Implement `get_station_signs(transmission)` to return a list of the corresponding labels in transmission order.
Keep repeated IDs — a journey can revisit a station, and the sign must show the upcoming stops as transmitted.
An empty transmission returns an empty list.

In the following example, `bytes([2, 3, 2])` constructs a message containing the integer IDs `2`, `3`, and `2`.
Iterating over that message gives those integers directly:

```python
>>> get_station_signs(bytes([2, 3, 2]))
['R: Market', 'H: Harbor', 'R: Market']
>>> get_station_signs(b"")
[]
```

The lookup tuple is already provided in your solution file.
Your function only needs to turn the received station IDs into labels — it does not need to communicate with the radio system.
The received bytes already contain station IDs — no text encoding or decoding is needed.
