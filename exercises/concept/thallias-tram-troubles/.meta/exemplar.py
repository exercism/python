"""Shared route-information tools for the tram company."""

STATION_SIGNS = (
    "D: Depot",
    "M: Museum",
    "R: Market",
    "H: Harbor",
    "P: Park",
)


def get_stop(route, position):
    """Return the route element at a valid positive or negative position.

    :param route: list, tuple, or str - stop names or station codes.
    :param position: int - position of the required element.
    :return: the selected element, unchanged.
    """
    return route[position]


def get_stop_position(route, stop):
    """Return the first index of a stop without changing the route.

    :param route: list, tuple, or str - stop names or station codes.
    :param stop: str - a stop name or single station code present in the route.
    :return: int - the zero-based index of the first matching stop.
    """
    return route.index(stop)


def get_affected_stops(route, start, stop):
    """Return the route section affected by maintenance without changing the input.

    :param route: list, tuple, or str - stop names or station codes.
    :param start: int - inclusive start boundary, which may be negative.
    :param stop: int - exclusive stop boundary, which may be negative.
    :return: list, tuple, or str - the selected section, matching the input type.
    """
    return route[start:stop]


def get_promotion_stops(route):
    """Return the first and every other stop, working forward through the route.

    :param route: list, tuple, or str - stop names or codes without duplicates.
    :return: list, tuple, or str - promotional stops, matching the input type.

    Leave the input unchanged and retain the selected stops' original order.
    """
    return route[::2]


def get_return_route(route):
    """Return the recorded journey in reverse order without changing the input.

    :param route: list, tuple, or str - outward stops or station codes.
    :return: list, tuple, or str - the return route, matching the input type.
    """
    return route[::-1]


def get_station_signs(transmission):
    """Return the upcoming-stop labels for the transmitted station IDs.

    :param transmission: bytes - valid integer indexes into STATION_SIGNS.
    :return: list[str] - labels in transmission order, retaining repeated IDs.

    An empty transmission returns an empty list.
    """
    signs = []
    for station_id in transmission:
        signs.append(STATION_SIGNS[station_id])
    return signs
