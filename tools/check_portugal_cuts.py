#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Guard of the Portuguese fork's permanent cuts (decision of the owner, 2025-12-19):
cricket, prayer times, bible verse and Diyanet-specific content were REMOVED from the
Portuguese version and must NEVER come back — not even when merging future upstream
releases. In the Portuguese version they can never be active: nobody here wants them.

This script scans the Java sources and fails the build if any of the forbidden
identifiers reappear. When a future upstream merge reintroduces them, the merge is
incomplete: excise the feature again (see AGENTS.md, «Cortes permanentes»).

Runs in CI before the build, like check_pt_formal.py. Exit 1 with the list of
offending lines when anything forbidden is found.
"""
import io, os, re, sys

SRC = os.path.join(os.path.dirname(__file__), '..', 'src')

# Forbidden identifiers, case-insensitive, word-boundary where alphanumeric.
# Each entry: (pattern, why it is forbidden)
FORBIDDEN = [
    (r'cricket', 'cricket widget — irrelevant for Portugal, removed'),
    (r'prayer', 'prayer times — removed from the Portuguese version'),
    (r'aladhan', 'api.aladhan.com — the prayer times service, removed'),
    (r'diyanet', 'Diyanet — Turkish religious authority, never applicable here'),
    (r'bible', 'bible verse widget — cut from the fork (TV-2)'),
    (r'beyazperde', 'beyazperde.com — Turkish cinema site'),
]

# Lines matching these are allowed even if they hit a pattern (documented exceptions,
# keyed by the exact constant text — e.g. this script's own documentation does not
# live in src/, so exceptions should almost never be needed).
ALLOW = []

def scan_file(path, patterns):
    hits = []
    try:
        text = io.open(path, encoding='utf-8').read()
    except (UnicodeDecodeError, IOError):
        return hits
    for n, line in enumerate(text.splitlines(), 1):
        if any(a in line for a in ALLOW):
            continue
        for rx, why in patterns:
            if rx.search(line):
                hits.append((path, n, line.strip()[:100], why))
    return hits

def main():
    patterns = [(re.compile(r'\b' + p + r'\b', re.IGNORECASE), why) for p, why in FORBIDDEN]
    all_hits = []
    for root, _dirs, files in os.walk(SRC):
        for f in files:
            if f.endswith('.java'):
                all_hits.extend(scan_file(os.path.join(root, f), patterns))
    if all_hits:
        print('FORBIDDEN FEATURE RESURFACED — these cuts are permanent in the Portuguese version:')
        for path, n, line, why in all_hits:
            print('  %s:%d: %s   <-- %s' % (path, n, line, why))
        print()
        print('If this came from an upstream merge, the merge is incomplete: excise the')
        print('feature again. See AGENTS.md, «Cortes permanentes da versão portuguesa».')
        return 1
    print('portugal cuts: clean (no cricket, prayer, aladhan, diyanet, bible, beyazperde)')
    return 0

if __name__ == '__main__':
    sys.exit(main())
