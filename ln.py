import math
from speed_test import test_speed

# Calculate ln(x) with Taylor series
# ln(x+1) = infinite sum from n=1 of (-1)^(n-1) * (x^n)/n
def ln_a(x):
	iter = (int(x) * 5) + 20
	sum = 0
	sign = 1
	# The domain of the series is (-1,1] so we need to find
	# -ln(1/x) if x>1
	if x > 1:
		x = 1/x
		sign = -1
	# Subtract one because the series finds ln(x+1)
	x -= 1
	for i in range(1, iter):
		s = (-1) ** (i-1)
		sum += s * (x**i / i)
	return sign * sum

# Calculate ln(x) with trapezoidal rule
# ln(x) defined as def. integral 1 to x of (1/t)dt
def ln_b(x):
	n = 1000
	# Changing to 1/x isn't needed to trapezoidal rule, but
	# it improves accuracy
	sign = 1
	if x > 1:
		x = 1/x
		sign = -1
	dx = (x-1)/n
	sum = 1
	for i in range(2, n):
		x_i = 1 + i*dx
		sum += 2*(1/x_i)
	i+=1
	# Last element in sum
	sum += 1/(1 + i*dx)
	sum *= dx/2
	return sign * sum

xs = [5, math.e, 360, 0.5, 500, 1.5]
funcs = [
	("Taylor series:", ln_a),
	("Trapezoid rule:", ln_b)
]
test_speed(xs, funcs, math.log, 100)