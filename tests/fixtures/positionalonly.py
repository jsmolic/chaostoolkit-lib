__all__ = ["concat"]


def concat(first: str, second: str = "-", third: str = "", /, suffix=""):
    """
    Positional-only parameters, some with default values.
    """
    return first + second + third + suffix
