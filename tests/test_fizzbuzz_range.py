"""Tests for ``fizzbuzz_range(n)`` as specified in SPEC.md (AC12-AC19).

Written before ``fizzbuzz_range`` exists in ``fizzbuzz.py`` (TDD red phase).
``fizzbuzz_range(n)`` must return ``[fizzbuzz(1), fizzbuzz(2), ..., fizzbuzz(n)]``
as a plain ``list`` for a valid integer ``n``, applying the same validation as
``fizzbuzz``.
"""

import pytest

from fizzbuzz import fizzbuzz, fizzbuzz_range


# --- AC12: fizzbuzz_range(1) is a length-1 list holding "1" --------------------
def test_range_of_1_is_length_one_list_with_string_one():
    result = fizzbuzz_range(1)
    assert result == ["1"]
    assert isinstance(result, list)
    assert len(result) == 1


# --- AC13: fizzbuzz_range(3) == ["1", "2", "Fizz"] -----------------------------
def test_range_of_3():
    assert fizzbuzz_range(3) == ["1", "2", "Fizz"]


# --- AC14: fizzbuzz_range(5) == ["1", "2", "Fizz", "4", "Buzz"] ----------------
def test_range_of_5():
    assert fizzbuzz_range(5) == ["1", "2", "Fizz", "4", "Buzz"]


# --- AC15: length and last element for n=15, and general equality --------------
def test_range_of_15_is_length_15_ending_in_fizzbuzz():
    result = fizzbuzz_range(15)
    assert isinstance(result, list)
    assert len(result) == 15
    assert result[-1] == "FizzBuzz"


@pytest.mark.parametrize("n", [1, 3, 5, 15, 16])
def test_range_matches_list_comprehension_of_fizzbuzz(n):
    assert fizzbuzz_range(n) == [fizzbuzz(i) for i in range(1, n + 1)]


# --- AC16: return value is a list and every element is a str -------------------
@pytest.mark.parametrize("n", [1, 3, 5, 15, 16, 30])
def test_range_returns_list_of_str(n):
    result = fizzbuzz_range(n)
    assert isinstance(result, list)
    assert all(isinstance(item, str) for item in result)


# --- AC17: same range validation as fizzbuzz -> ValueError with >= 1 message ---
@pytest.mark.parametrize("n", [0, -1, -15])
def test_range_below_one_raises_valueerror(n):
    with pytest.raises(ValueError) as excinfo:
        fizzbuzz_range(n)
    msg = str(excinfo.value).lower()
    assert msg, "error message must not be empty"
    assert "1" in msg, "message must reference the >= 1 constraint"
    assert (
        ">=" in msg
        or "at least" in msg
        or "greater than or equal" in msg
        or "must be" in msg
    ), "message must state the input must be >= 1"


# --- AC18: non-integer and boolean inputs raise TypeError ----------------------
@pytest.mark.parametrize("bad", [1.5, "3", None])
def test_range_non_integer_raises_typeerror(bad):
    with pytest.raises(TypeError):
        fizzbuzz_range(bad)


@pytest.mark.parametrize("bad", [True, False])
def test_range_boolean_raises_typeerror(bad):
    with pytest.raises(TypeError):
        fizzbuzz_range(bad)


# --- AC19: purity / non-destructive --------------------------------------------
@pytest.mark.parametrize("n", [1, 3, 5, 15, 16])
def test_range_repeated_calls_are_equal(n):
    assert fizzbuzz_range(n) == fizzbuzz_range(n)


def test_range_returns_fresh_list_not_shared_cache():
    first = fizzbuzz_range(5)
    # Mutating the returned list must not affect a subsequent independent call.
    first.append("MUTATED")
    assert fizzbuzz_range(5) == ["1", "2", "Fizz", "4", "Buzz"]
