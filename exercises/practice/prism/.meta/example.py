from math import atan2, degrees, hypot


def find_sequence(start, prisms):
    tolerance, sequence = 0.01, []

    def trace(x_coordinate, y_coordinate, angle):
        nearest, nearest_distance = None, float("inf")

        for prism in prisms:
            new_x = prism["x"] - x_coordinate
            new_y = prism["y"] - y_coordinate
            distance = hypot(new_x, new_y)

            if distance == 0: continue

            bearing = degrees(atan2(new_y, new_x))
            difference = (bearing - angle + 180) % 360 -180

            if (abs(difference) <= tolerance) and (distance < nearest_distance):
                nearest, nearest_distance = prism, distance

        if nearest is None: return

        sequence.append(nearest["id"])
        trace(nearest["x"], nearest["y"], (angle + nearest["angle"] % 360))

    trace(start["x"], start["y"], start["angle"] % 360)
    return sequence
