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
                # Print the accuracy
                control_out = control(x)
                p_diff = (control_out-out)/out
                print(f"Control value: {control_out}, difference: {100*p_diff:.2f}%")
                # Calculate a score of accuracy to time
                # Acurracy has a maximum value of 1
                accuracy = 1 - abs(p_diff)
                elapsed_us = elapsed * 1e6
                elapsed_per_iter = elapsed_us / iterations
                score = (accuracy * 100)/elapsed_per_iter
                print(f"Accuracy: {accuracy*100:.5f}, elapsed/iter {elapsed_per_iter:.5f} us, accuracy/elapsed: {score:.5f} pp/us")