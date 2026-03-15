#!/usr/bin/env python3
import timeit as tm
import math

# Calculates e^x with Maclaurin series
def expm(x):
    iterations = 5
    total = 1
    for _ in range(iterations):
        total += x / math.factorial(x)
    return x

def test_speed():
    xs = [x for x in range(0, 5)]
    funcs = [
        ("Maclaurin series:", "expm")
    ]
    iterations = 10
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
test_speed()