"""Sum of divisors sigma(X) for up to 128 integers below 2^62.

Small factors come out by trial division with the primes below 1000,
leftover primes are proved by a deterministic Miller-Rabin test for
numbers below 2^64, and leftover composites are split with Pollard's
rho in Brent's form (retrying with the next constant whenever a walk
closes without a factor). sigma is then the product over prime powers
of (p^(e+1) - 1) / (p - 1), in exact integer arithmetic.
"""

import os
import sys
from math import gcd, isqrt


def small_primes(limit=1000):
    sieve = bytearray(b"\x01") * limit
    sieve[0:2] = b"\x00\x00"
    for i in range(2, isqrt(limit) + 1):
        if sieve[i]:
            sieve[i * i :: i] = b"\x00" * len(sieve[i * i :: i])
    return [i for i, v in enumerate(sieve) if v]


SMALL = small_primes()
# Bases that decide primality for every n < 2^64.
BASES = (2, 325, 9375, 28178, 450775, 9780504, 1795265022)


def is_prime(n):
    if n < 2:
        return False
    d = n - 1
    s = (d & -d).bit_length() - 1
    d >>= s
    for a in BASES:
        a %= n
        if a == 0:
            continue
        x = pow(a, d, n)
        if x == 1 or x == n - 1:
            continue
        for _ in range(s - 1):
            x = x * x % n
            if x == n - 1:
                break
        else:
            return False
    return True


def rho(n):
    """A nontrivial factor of composite n, by Brent's cycle search."""
    if n % 2 == 0:
        return 2
    c = 1
    while True:
        y, r, q, g = 2, 1, 1, 1
        while g == 1:
            x = y
            for _ in range(r):
                y = (y * y + c) % n
            k = 0
            while k < r and g == 1:
                ys = y
                for _ in range(min(256, r - k)):
                    y = (y * y + c) % n
                    q = q * (x - y) % n
                g = gcd(q, n)
                k += 256
            r *= 2
        if g == n:
            g = 1
            while g == 1:
                ys = (ys * ys + c) % n
                g = gcd(x - ys, n)
        if g != n:
            return g
        c += 1  # this walk closed with no factor; try x^2 + c again


def collect(n, mult, fac):
    """Add the prime factors of n to fac, exponents scaled by mult."""
    if n == 1:
        return
    root = isqrt(n)
    if root * root == n:
        collect(root, mult * 2, fac)
        return
    if is_prime(n):
        fac[n] = fac.get(n, 0) + mult
        return
    d = rho(n)
    collect(d, mult, fac)
    collect(n // d, mult, fac)


def sigma(x):
    fac = {}
    for p in SMALL:
        if p * p > x:
            break
        if x % p == 0:
            e = 0
            while x % p == 0:
                x //= p
                e += 1
            fac[p] = e
            if x == 1:
                break
    if x > 1:
        collect(x, 1, fac)
    total = 1
    for p, e in fac.items():
        total *= (pow(p, e + 1) - 1) // (p - 1)
    return total


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    try:
        names = sorted(f for f in os.listdir(in_dir) if f.endswith(".in"))
    except OSError:
        names = []
    out_path = None
    if names:
        with open(os.path.join(in_dir, names[0]), "rb") as fh:
            data = fh.read()
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        out_path = os.path.join(out_dir, names[0][:-3] + ".out")
    else:
        data = sys.stdin.buffer.read()
    nums = list(map(int, data.split()))
    if not nums:
        return
    cache = {}
    lines = []
    for x in nums[1 : 1 + nums[0]]:
        if x not in cache:
            cache[x] = str(sigma(x))
        lines.append(cache[x])
    text = "\n".join(lines) + "\n"
    if out_path:
        os.makedirs(os.path.dirname(out_path), exist_ok=True)
        with open(out_path, "w") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
