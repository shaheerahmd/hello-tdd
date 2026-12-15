"""Tests for ``fizzbuzz(n)`` as specified in SPEC.md.

Each test group maps to an acceptance criterion in SPEC.md. These tests were
written before the implementation exists (TDD red phase); the ``fizzbuzz``
function is expected to live in ``fizzbuzz.py`` at the project root.
"""

import pytest

from fizzbuzz import fizzbuzz


# --- AC1: multiples of 3 (not 5) return "Fizz" ---------------------------------
@pytest.mark.parametrize("n", [3, 6, 9])
def test_multiples_of_3_return_fizz(n):
    assert fizzbuzz(n) == "Fizz"


# --- AC2: multiples of 5 (not 3) return "Buzz" ---------------------------------
@pytest.mark.parametrize("n", [5, 10, 20])
def test_multiples_of_5_return_buzz(n):
    assert fizzbuzz(n) == "Buzz"


# --- AC3: multiples of both 3 and 5 return "FizzBuzz", taking precedence -------
@pytest.mark.parametrize("n", [15, 30, 45])
def test_multiples_of_both_return_fizzbuzz(n):
    assert fizzbuzz(n) == "FizzBuzz"


def test_fizzbuzz_precedence_over_individual_words():
    # 15 is divisible by both 3 and 5; "FizzBuzz" must win over "Fizz"/"Buzz".
    assert fizzbuzz(15) == "FizzBuzz"
    # And the individual checks must still fire on their own for the same n values.
    assert fizzbuzz(3) == "Fizz"
    assert fizzbuzz(5) == "Buzz"


# --- AC4: non-multiples return the number as a string --------------------------
@pytest.mark.parametrize("n,expected", [(1, "1"), (2, "2"), (4, "4"), (7, "7")])
def test_non_multiples_return_number_as_string(n, expected):
    result = fizzbuzz(n)
    assert result == expected
    assert isinstance(result, str)


# --- AC5: return value is always a str for valid input -------------------------
@pytest.mark.parametrize("n", [1, 2, 3, 5, 7, 15, 100])
def test_return_type_is_always_str(n):
    assert isinstance(fizzbuzz(n), str)


# --- AC6: 0 is rejected (below valid range) ------------------------------------
def test_zero_is_rejected():
    with pytest.raises(ValueError):
        fizzbuzz(0)


# --- AC7: negatives are rejected -----------------------------------------------
@pytest.mark.parametrize("n", [-1, -3, -5, -15, -100])
def test_negative_inputs_are_rejected(n):
    with pytest.raises(ValueError):
        fizzbuzz(n)


# --- AC8: rejection is a typed error whose message states input must be >= 1 ---
@pytest.mark.parametrize("n", [0, -1, -7])
def test_invalid_range_raises_valueerror_with_constraint_message(n):
    with pytest.raises(ValueError) as excinfo:
        fizzbuzz(n)
    msg = str(excinfo.value).lower()
    assert msg, "error message must not be empty"
    assert "1" in msg, "message must reference the >= 1 constraint"
    assert (
        ">=" in msg
        or "at least" in msg
        or "greater than or equal" in msg
        or "must be" in msg
    ), "message must state the input must be >= 1"


# --- AC9: non-integer input is rejected with TypeError, not coerced ------------
@pytest.mark.parametrize("bad", [1.5, "3", None])
def test_non_integer_input_is_rejected(bad):
    with pytest.raises(TypeError):
        fizzbuzz(bad)


# --- AC10: booleans are rejected explicitly (bool subclasses int) --------------
@pytest.mark.parametrize("bad", [True, False])
def test_boolean_input_raises_typeerror(bad):
    with pytest.raises(TypeError):
        fizzbuzz(bad)


# --- AC11: the function is pure ------------------------------------------------
@pytest.mark.parametrize("n", [1, 3, 5, 15, 7])
def test_repeated_calls_are_equal(n):
    assert fizzbuzz(n) == fizzbuzz(n)


def test_no_cross_call_state_leakage():
    first = fizzbuzz(3)
    for n in range(1, 30):
        fizzbuzz(n)
    assert fizzbuzz(3) == first == "Fizz"
