# January 2, 2026

__author__ = "Your Name"
__version__ = "1.0.0"
__description__ = "Fibonacci number calculator"

__all__ = ["nth_fibonacci", "fibonacci"]

def nth_fibonacci(n):

    if n <= 1:
        return n

    sequences = [0,1]

    for i in range(n-2):
        sequences.append(sum(sequences[-2:]))

    return sequences[-1]

def fibonacci(n):
    """
    Calculate the nth Fibonacci number using an iterative approach to optimize space complexity.

    This reduces the space complexity from O(n) to O(1).

    :param n:
    :return: fibonacci number
    """

    if n <= 1:
        return n

    a, b = 0, 1
    for i in range(n-2):
        a,b = b, a+b

    return b


if __name__ == "__main__":
    print(nth_fibonacci(4))
    print(nth_fibonacci(10))
    print(nth_fibonacci(15))
    print(nth_fibonacci(40))
    print(nth_fibonacci(75))
