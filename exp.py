#!/usr/bin/env python3
import math
from speed_test import test_speed

# Calculates e^x with Maclaurin series
def exp_a(x):
    iterations = 10
    total = 0
    for i in range(iterations):
        total += x**i / math.factorial(i)
    return total

# Calculates e^x using exponentiation for the integer part, and Maclaurin series for the fractional part
def exp_b(x):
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

# Calculates e^x using a limit definition
def exp_c(x):
    n = 1000
    return (1 + x/n) ** n

xs = [x*0.5 for x in range(0, 10, 1)]
funcs = [
    ("Maclaurin series:", exp_a),
    ("Mulitplication and Maclaurin:", exp_b),
    ("Limit:", exp_c)
]
test_speed(xs, funcs, math.exp, 10000)