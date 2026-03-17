#!/usr/bin/env python3
import timeit as tm
import math

# Calculates e^x with Maclaurin series
def expm(x):
    iterations = 10
    total = 0
    for i in range(iterations):
        total += x**i / math.factorial(i)
    return total

def test_speed():
    xs = [x for x in range(0, 5)]
    funcs = [
        ("Maclaurin series:", "expm")
    ]
    iterations = 100
    for x in xs:
        print("---")
        print(f"Test input: {x}")
        for func in funcs:
            print(f"Function to test: {func[0]} ({func[1]})")
            elapsed = tm.timeit(
                f"{func[1]}({x})",
                f"from __main__ import {func[1]}",
                number = iterations
            )
            print(f"Completed in time {elapsed:.5f}")
            out = eval(f"{func[1]}({x})")
            print(f"Output: {out}")
test_speed()