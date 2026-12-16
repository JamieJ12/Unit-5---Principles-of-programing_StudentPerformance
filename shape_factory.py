from circle import Circle
from square import Square
from triangle import Triangle


def create_shape(mark):
    """Pick the shape for a mark that is already validated."""
    if mark >= 80:
        return Circle()
    if mark >= 50:
        return Square()
    return Triangle()
