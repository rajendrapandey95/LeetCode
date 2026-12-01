from math import lcm
from bisect import bisect_left

class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab, bc, ac = lcm(a, b), lcm(b, c), lcm(a, c)
        abc = lcm(a, b, c)

        def count(x):
            return x // a + x // b + x // c - x // ab - x // bc - x // ac + x // abc

        lo = max(0, (n - 3) * abc // count(abc)) + 1
        hi = min(n * min(a, b, c), 2 * 10**9) + 1

        return lo + bisect_left(range(lo, hi), n, key=count)
