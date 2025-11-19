def primes_upto(n):
    """
    Return a list of all prime numbers <= n using the Sieve of Eratosthenes.
    """
    if n < 2:
        return []
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    p = 2
    while p * p <= n:
        if sieve[p]:
            # mark multiples of p as non-prime
            for multiple in range(p * p, n + 1, p):
                sieve[multiple] = False
        p += 1
    return [i for i, is_prime in enumerate(sieve) if is_prime]

if __name__ == "__main__":
    try:
        N = int(input("Input: ").strip())
    except ValueError:
        print("Please enter a valid integer.")
        exit(1)

    primes = primes_upto(N)
    if primes:
        print("Output:", ", ".join(map(str, primes)))
    else:
        print("There are no primes ≤", N)
