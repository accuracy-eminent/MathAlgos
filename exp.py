#!/usr/bin/env python3
import math
from speed_test import test_speed

# Calculates e^x with Maclaurin series
def expa(x):
    iterations = 10
    total = 0
    for i in range(iterations):
        total += x**i / math.factorial(i)
    return total

def expb(x):
    whole = math.floor(x)
    fract = x - whole
    result = 1
    for i in range(whole):
        result *= math.e
    if fract == 0.0:
        return result
    iterations = 6
    total = 0
    for i in range(iterations):
        total += fract**i / math.factorial(i)
    return result * total

xs = [x*0.5 for x in range(0, 10, 1)]
funcs = [
    ("Maclaurin series:", expa),
    ("Mulitplication and Maclaurin:", expb)
]
test_speed(xs, funcs, math.exp, 100)