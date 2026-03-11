#!/usr/bin/env python3
"""Format byte sizes to human-readable strings and back."""
import sys, re

UNITS = ['B','KB','MB','GB','TB','PB','EB']

def fmt(n, binary=False):
    base = 1024 if binary else 1000
    for u in UNITS:
        if abs(n) < base: return f"{n:.1f}{u}" if n != int(n) else f"{int(n)}{u}"
        n /= base
    return f"{n:.1f}EB"

def parse(s):
    m = re.match(r'([\d.]+)\s*([KMGTPE]?[i]?B?)', s.strip(), re.I)
    if not m: return None
    n, u = float(m.group(1)), m.group(2).upper().rstrip('B')
    mult = {'': 1, 'K': 1024, 'KI': 1024, 'M': 1048576, 'MI': 1048576,
            'G': 2**30, 'GI': 2**30, 'T': 2**40, 'TI': 2**40, 'P': 2**50, 'E': 2**60}
    return int(n * mult.get(u, 1))

if __name__ == '__main__':
    for a in sys.argv[1:] or [l.strip() for l in sys.stdin]:
        p = parse(a)
        print(fmt(p) if p else fmt(int(a)) if a.isdigit() else f"?{a}")
