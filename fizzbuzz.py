def fizzbuzz(n) -> str:
    """Return the FizzBuzz string for an integer ``n`` >= 1."""
    # bool is a subclass of int, so it has to be rejected explicitly.
    if not isinstance(n, int) or isinstance(n, bool):
        raise TypeError(f"n must be an integer >= 1, got {n!r}")
    if n < 1:
        raise ValueError(f"n must be >= 1, got {n}")
    if n % 15 == 0:
        return "FizzBuzz"
    if n % 3 == 0:
        return "Fizz"
    if n % 5 == 0:
        return "Buzz"
    return str(n)


def fizzbuzz_range(n) -> list:
    """Return ``[fizzbuzz(1), ..., fizzbuzz(n)]`` for an integer ``n`` >= 1."""
    fizzbuzz(n)  # reuse its validation: raises TypeError/ValueError on bad input
    return [fizzbuzz(i) for i in range(1, n + 1)]
