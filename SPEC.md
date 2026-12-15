# Spec: `fizzbuzz(n)`

## Goal
Implement a `fizzbuzz(n)` function in the `~/projects/hello-tdd` project that maps an
integer `n` to the classic FizzBuzz string: `"Fizz"` for multiples of 3, `"Buzz"` for
multiples of 5, `"FizzBuzz"` for multiples of both, and the decimal representation of
`n` otherwise. Inputs below 1 are invalid and must be rejected.

## Acceptance criteria
1. `fizzbuzz(3)` returns `"Fizz"`; `fizzbuzz(6)` and `fizzbuzz(9)` also return `"Fizz"` (multiples of 3 not divisible by 5).
2. `fizzbuzz(5)` returns `"Buzz"`; `fizzbuzz(10)` and `fizzbuzz(20)` also return `"Buzz"` (multiples of 5 not divisible by 3).
3. `fizzbuzz(15)` returns `"FizzBuzz"`; `fizzbuzz(30)` and `fizzbuzz(45)` also return `"FizzBuzz"` (multiples of both 3 and 5). The `"FizzBuzz"` check takes precedence over the individual `"Fizz"`/`"Buzz"` checks.
4. `fizzbuzz(1)` returns `"1"`, `fizzbuzz(2)` returns `"2"`, `fizzbuzz(4)` returns `"4"`, `fizzbuzz(7)` returns `"7"` — non-multiples return the number as a string, not an int.
5. The return value is always a `str` for every valid input.
6. `fizzbuzz(0)` is rejected (raises an error) — 0 is below the valid range.
7. `fizzbuzz(-1)` and any other negative `n` are rejected (raise an error).
8. Rejection uses a clear, typed error (e.g. `ValueError` in Python) whose message states the input must be >= 1; the function must not silently return a value for invalid input.
9. Non-integer input (e.g. `1.5`, `"3"`, `None`) is rejected with a clear error rather than producing a coerced or misleading result.
10. The function is pure: calling `fizzbuzz(n)` twice with the same `n` returns equal results and has no side effects.

## Out of scope
- Printing or looping over a range (no `fizzbuzz_range`/CLI output in this task).
- Handling inputs above `Number.MAX_SAFE_INTEGER` / arbitrary-precision bignum concerns.
- Localization, custom words, or configurable divisors.
- Performance optimization beyond straightforward modulo checks.
