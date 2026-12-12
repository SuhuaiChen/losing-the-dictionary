"""Two-sided Fisher exact test for a 2x2 table (plain Python, no SciPy)."""
from math import comb


def fisher_exact(t):
    (a, b), (c, d) = t
    n1, n2, k = a + b, c + d, a + c
    pr = lambda x: comb(n1, x) * comb(n2, k - x) / comb(n1 + n2, k)
    p0 = pr(a)
    return None, sum(pr(x) for x in range(max(0, k - n2), min(k, n1) + 1) if pr(x) <= p0 * (1 + 1e-9))


def ft(a, n1, b, n2):
    """p for a/n1 vs b/n2."""
    return fisher_exact([[a, n1 - a], [b, n2 - b]])[1]
