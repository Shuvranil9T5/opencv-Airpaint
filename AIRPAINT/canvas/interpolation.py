import math


def interpolate_points(
    x1,
    y1,
    x2,
    y2
):

    distance = int(
        math.hypot(
            x2 - x1,
            y2 - y1
        )
    )

    if distance == 0:
        return [(x1, y1)]

    points = []

    for i in range(distance + 1):

        t = i / distance

        x = int(
            x1 + (x2 - x1) * t
        )

        y = int(
            y1 + (y2 - y1) * t
        )

        points.append((x, y))

    return points