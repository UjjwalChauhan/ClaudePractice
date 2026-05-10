import sys
import math


def is_prime(n):
    if n < 2:
        return False
    if n < 4:
        return True
    if n % 2 == 0 or n % 3 == 0:
        return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0:
            return False
        i += 6
    return True


def is_fibonacci(n):
    # n is Fibonacci if and only if one of 5n²+4 or 5n²-4 is a perfect square
    def is_perfect_square(x):
        s = int(math.isqrt(x))
        return s * s == x
    return is_perfect_square(5 * n * n + 4) or is_perfect_square(5 * n * n - 4)


def is_perfect_square(n):
    if n < 0:
        return False
    s = int(math.isqrt(n))
    return s * s == n


def main():
    if len(sys.argv) < 2:
        print("Error: No number provided.")
        print("Usage: python number_facts.py <number>")
        sys.exit(1)

    try:
        n = int(sys.argv[1])
    except ValueError:
        print(f"Error: '{sys.argv[1]}' is not a valid integer.")
        sys.exit(1)

    print(f"\n  Number Facts for {n}")
    print("  " + "-" * 30)
    print(f"  Prime:          {'Yes' if is_prime(n) else 'No'}")
    print(f"  Fibonacci:      {'Yes' if is_fibonacci(n) else 'No'}")
    print(f"  Perfect Square: {'Yes' if is_perfect_square(n) else 'No'}")
    print()


if __name__ == "__main__":
    main()
