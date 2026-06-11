"""."""

a = [1, 2, 34, 5]
n = iter(a)
while 1:
    try:
        print(next(n))
    except StopIteration:
        print("Iteration complete")
        break