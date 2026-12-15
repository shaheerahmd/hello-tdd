# Spec: `fizzbuzz(n)` and `fizzbuzz_range(n)`

**Language:** Python 3. **Test framework:** pytest (tests live in `tests/`, e.g. `tests/test_fizzbuzz.py`).

## Goal
Implement `fizzbuzz(n)` in the `~/projects/hello-tdd` project that maps an integer `n >= 1`
to the classic FizzBuzz string: `"Fizz"` for multiples of 3, `"Buzz"` for multiples of 5,
`"FizzBuzz"` for multiples of both, and the decimal representation of `n` otherwise.
Add `fizzbuzz_range(n)`, which returns the list `[fizzbuzz(1), fizzbuzz(2), ..., fizzbuzz(n)]`
for a valid integer `n`, applying the same input validation as `fizzbuzz`. Invalid inputs
(below 1, non-integer, or boolean) must be rejected with a clear, typed error.

## Acceptance criteria

### `fizzbuzz(n)`
1. `fizzbuzz(3)` returns `"Fizz"`; `fizzbuzz(6)` and `fizzbuzz(9)` also return `"Fizz"` (multiples of 3 not divisible by 5).
2. `fizzbuzz(5)` returns `"Buzz"`; `fizzbuzz(10)` and `fizzbuzz(20)` also return `"Buzz"` (multiples of 5 not divisible by 3).
3. `fizzbuzz(15)` returns `"FizzBuzz"`; `fizzbuzz(30)` and `fizzbuzz(45)` also return `"FizzBuzz"` (multiples of both 3 and 5). The `"FizzBuzz"` check takes precedence over the individual `"Fizz"`/`"Buzz"` checks.
4. `fizzbuzz(1)` returns `"1"`, `fizzbuzz(2)` returns `"2"`, `fizzbuzz(4)` returns `"4"`, `fizzbuzz(7)` returns `"7"` — non-multiples return the number as a string, not an int.
5. The return value is always a `str` for every valid input.
6. `fizzbuzz(0)` is rejected (raises an error) — 0 is below the valid range.
7. `fizzbuzz(-1)` and any other negative `n` are rejected (raise an error).
8. Rejection of out-of-range input uses `ValueError` whose message states the input must be `>= 1`; the function must not silently return a value for invalid input.
9. Non-integer input (e.g. `1.5`, `"3"`, `None`) is rejected with `TypeError` rather than producing a coerced or misleading result.
10. Booleans are rejected explicitly: `fizzbuzz(True)` and `fizzbuzz(False)` each raise `TypeError`. (In Python `bool` is a subclass of `int`, so this must be checked before the integer/range logic — `True` must not be treated as `1`, and `False` must not be treated as `0` or `>= 1`.)
11. The function is pure: calling `fizzbuzz(n)` twice with the same `n` returns equal results and has no side effects.

### `fizzbuzz_range(n)`
12. `fizzbuzz_range(1)` returns `["1"]` (a `list` of length 1).
13. `fizzbuzz_range(3)` returns `["1", "2", "Fizz"]`.
14. `fizzbuzz_range(5)` returns `["1", "2", "Fizz", "4", "Buzz"]`.
15. `fizzbuzz_range(15)` returns a `list` of length 15 whose 15th (last) element is `"FizzBuzz"`; more generally `fizzbuzz_range(n)` equals `[fizzbuzz(i) for i in range(1, n + 1)]` for every valid `n` (verified at least for `n` in `{1, 3, 5, 15, 16}`).
16. The return value is a `list`, and every element is a `str`.
17. `fizzbuzz_range(n)` applies the same validation as `fizzbuzz`: `fizzbuzz_range(0)`, `fizzbuzz_range(-1)` and other `n < 1` raise `ValueError` with a message stating the input must be `>= 1`.
18. Non-integer input (`1.5`, `"3"`, `None`) raises `TypeError`; booleans (`fizzbuzz_range(True)`, `fizzbuzz_range(False)`) also raise `TypeError`.
19. `fizzbuzz_range` is pure and non-destructive: calling it twice with the same `n` returns equal lists, it does not mutate its input, and it does not share/return a cached list whose later mutation would affect a subsequent call.

## Out of scope
- Printing or CLI output, custom ranges/step values, or generators/iterators (a plain `list` is required).
- Handling inputs above `Number.MAX_SAFE_INTEGER` / arbitrary-precision bignum concerns.
- Localization, custom words, or configurable divisors.
- Performance optimization beyond straightforward modulo checks and list construction.
