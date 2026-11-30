# Sieve of Eratosthenes - find all primes up to N
def sieve(n):
    is_prime = [True] * (n + 1)
    is_prime[0] = is_prime[1] = False
    for i in range(2, int(n**0.5) + 1):
        if is_prime[i]:
            for j in range(i*i, n+1, i):
                is_prime[j] = False
    return [x for x in range(2, n+1) if is_prime[x]]

primes = sieve(100)
print(f"Primes up to 100: {primes}")
print(f"Count: {len(primes)}")
print(f"Largest: {primes[-1]}")
