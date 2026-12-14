#!/usr/bin/env python3
"""Exact check of a matrix multiplication scheme certificate of this folder. Standard library only, integer arithmetic.

Certificate: {"shape": [a, b, c], "rank": m, "terms": [[d, U, V, W], ...]} with m terms. U, V, W are lists of [index, integer]
pairs. U indexes A (a x b) row-major (i*b + j), V indexes B (b x c) row-major (j*c + k), W indexes C = A B (a x c) row-major
(i*c + k). Term t computes (sum U_t A) (sum V_t B) and adds W_t divided by d to C.
The scheme is correct when, for all index triples, sum_t U_t[i,j] V_t[j2,k] W_t[i2,k2] / d_t = 1 if j == j2, k == k2 and i == i2,
and 0 otherwise (the Brent equations). Every term is scaled by L / d_t, L the least common multiple of the d_t, so the sums are integers.
usage: python3 check_certificate.py CERTIFICATE.json [...]
prints per file: name, shape, terms, the rank field matches, equations that must be 1, nonzero entries, failing entries, PASS or FAIL"""
import json, sys, math
from collections import defaultdict

def check(path):
    d = json.load(open(path))
    a, b, c = d['shape']; terms = d['terms']
    L = 1
    for t in terms: L = math.lcm(L, int(t[0]))
    T = defaultdict(int)
    for den, U, V, W in terms:
        s = L // int(den)
        for x, ux in U:
            if not ux: continue
            for y, vy in V:
                if not vy: continue
                uv = ux * vy * s
                for z, wz in W:
                    if wz: T[(x, y, z)] += uv * wz
    bad = 0; ones = 0
    for i in range(a):
        for j in range(b):
            for k in range(c):
                ones += 1
                if T.pop((i * b + j, j * c + k, i * c + k), 0) != L: bad += 1
    bad += sum(1 for v in T.values() if v)
    ok = bad == 0 and len(terms) == d.get('rank', len(terms))
    return a, b, c, len(terms), len(terms) == d.get('rank'), ones, bad, ok

if __name__ == '__main__':
    allok = True
    for p in sys.argv[1:]:
        a, b, c, m, rk, ones, bad, ok = check(p)
        allok &= ok
        print('%s\t%dx%dx%d\tterms %d\trank field matches %s\tequations equal to 1: %d\tfailing entries: %d\t%s' % (p.split('/')[-1], a, b, c, m, rk, ones, bad, 'PASS' if ok else 'FAIL'), flush=True)
    sys.exit(0 if allok else 1)
