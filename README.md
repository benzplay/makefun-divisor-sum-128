# 128 Big Numbers Divisor Sum: Fastest Python

[![make.fun](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) [![rank](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/benzplay/makefun-divisor-sum-128/rank.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063) [![reward](https://make.fun/badge/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063/benzplay/makefun-divisor-sum-128/reward.svg)](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)

A pure-Python divisor-sum solver entered in the make.fun bounty
[128 Big Numbers Divisor Sum: Fastest Python](https://make.fun/bounty/u-anhtan7d123-128-big-numbers-divisor-sum-fastest-2c5e1063)
($2.01 pool across the top 3 places, entry fee: null, free; opened
2026-12-15T11:22:54Z, deadline 2026-12-20T05:00:00Z). It reads up to
128 integers, each between 2 and 2^62 - 1, and writes sigma(X), the
sum of all positive divisors of X, one exact integer per line, inside
the 0.75 second per-case cap.

Small factors come out by trial division with the primes below 1000,
perfect squares split instantly with `math.isqrt`, leftover primes
are proved by the deterministic Miller-Rabin bases for numbers below
2^64, and leftover composites are split with Pollard's rho in Brent's
form (a gcd every 256 steps, retrying with the next constant whenever
a walk closes without a factor). Sigma is the product over prime
powers of (p^(e+1) - 1) / (p - 1) in exact integer arithmetic, so
sums past 2^64 stay exact. All four public kit examples match the
reference output byte for byte.

## Run

Python 3 standard library only, nothing to install. The grader mounts
one case at `/input/<id>.in` and reads `/output/<id>.out`
(`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR` override those
directories):

```sh
python3 -P -s main.py
```

With no input file it reads the sample format from stdin instead:

```sh
printf '3\n12\n999999937\n1000000016000000063\n' | python3 -P -s main.py
# 28
# 999999938
# 1000000018000000080
```

MIT license, see `LICENSE`.
