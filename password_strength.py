#!/usr/bin/env python3
"""Password strength analyzer — entropy, pattern detection, scoring."""
import sys, math, re, string

def entropy(pw):
    charset = 0
    if any(c in string.ascii_lowercase for c in pw): charset += 26
    if any(c in string.ascii_uppercase for c in pw): charset += 26
    if any(c in string.digits for c in pw): charset += 10
    if any(c in string.punctuation for c in pw): charset += 32
    return len(pw) * math.log2(charset) if charset else 0

def patterns(pw):
    issues = []
    if len(pw) < 8: issues.append("Too short (<8)")
    if pw.lower() in {"password","123456","qwerty","admin","letmein","welcome"}: issues.append("Common password")
    if re.match(r"^(.)+$", pw): issues.append("All same character")
    if re.search(r"(012|123|234|345|456|567|678|789|890)", pw): issues.append("Sequential digits")
    if re.search(r"(abc|bcd|cde|def|efg|fgh|ghi|hij|ijk|jkl|klm|lmn|mno|nop|opq|pqr|qrs|rst|stu|tuv|uvw|vwx|wxy|xyz)", pw.lower()): issues.append("Sequential letters")
    if not any(c in string.ascii_uppercase for c in pw): issues.append("No uppercase")
    if not any(c in string.digits for c in pw): issues.append("No digits")
    if not any(c in string.punctuation for c in pw): issues.append("No symbols")
    return issues

def score(pw):
    e = entropy(pw); issues = patterns(pw)
    s = min(100, int(e * 1.5))
    s -= len(issues) * 10
    return max(0, min(100, s))

def cli():
    pw = sys.argv[1] if len(sys.argv) > 1 else input("Password: ")
    e = entropy(pw); s = score(pw); p = patterns(pw)
    strength = "Very Weak" if s<20 else "Weak" if s<40 else "Fair" if s<60 else "Strong" if s<80 else "Very Strong"
    bar = "█" * (s//5) + "░" * (20-s//5)
    print(f"  Score: {s}/100 [{bar}] {strength}")
    print(f"  Entropy: {e:.1f} bits"); print(f"  Length: {len(pw)}")
    if p: print(f"  Issues: {', '.join(p)}")

if __name__ == "__main__": cli()
