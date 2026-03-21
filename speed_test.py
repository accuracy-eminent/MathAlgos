import timeit as tm

def test_speed(xs, funcs, control=None, iterations=100):
    for x in xs:
        print("---")
        print(f"Test input: {x}")
        for desc, func in funcs:
            global test_func
            test_func = func
            print(f"Function to test: {desc} ({func.__name__})")
            elapsed = tm.timeit(
                f"{test_func.__name__}({x})",
                f"from __main__ import {test_func.__name__}",
                number = iterations
            )
            print(f"Completed in time {elapsed:.5f}")
            out = func(x)
            print(f"Output: {out}")
            # Do comparison to control
            if control:
                control_out = control(x)
                print(f"Control value: {control_out}, difference: {100*(control_out-out)/out:.2f}%")