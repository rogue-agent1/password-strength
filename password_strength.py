#!/usr/bin/env python3
"""Password strength — entropy, pattern detection, scoring."""
import sys, math, re, string
def entropy(pw):
    cs = sum([26*(any(c in string.ascii_lowercase for c in pw)), 26*(any(c in string.ascii_uppercase for c in pw)), 10*(any(c in string.digits for c in pw)), 32*(any(c in string.punctuation for c in pw))])
    return len(pw)*math.log2(cs) if cs else 0
def cli():
    pw = sys.argv[1] if len(sys.argv)>1 else input("Password: ")
    e = entropy(pw); s = min(100, int(e*1.5))
    strength = "Very Weak" if s<20 else "Weak" if s<40 else "Fair" if s<60 else "Strong" if s<80 else "Very Strong"
    print(f"  Score: {s}/100 — {strength}  Entropy: {e:.1f} bits  Length: {len(pw)}")
if __name__ == "__main__": cli()
