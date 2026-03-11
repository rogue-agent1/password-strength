#!/usr/bin/env python3
"""Password strength checker — entropy calculation and feedback."""
import sys, math, re, string
def check(pw):
    pool = 0
    if re.search(r'[a-z]', pw): pool += 26
    if re.search(r'[A-Z]', pw): pool += 26
    if re.search(r'\d', pw): pool += 10
    if re.search(r'[^a-zA-Z0-9]', pw): pool += 33
    entropy = len(pw) * math.log2(pool) if pool else 0
    issues = []
    if len(pw) < 8: issues.append("too short (<8)")
    if not re.search(r'[A-Z]', pw): issues.append("no uppercase")
    if not re.search(r'\d', pw): issues.append("no digits")
    if not re.search(r'[^a-zA-Z0-9]', pw): issues.append("no symbols")
    if len(set(pw)) < len(pw) * 0.5: issues.append("too repetitive")
    strength = "weak" if entropy < 28 else "fair" if entropy < 36 else "good" if entropy < 60 else "strong" if entropy < 80 else "excellent"
    return {"entropy": round(entropy, 1), "strength": strength, "pool": pool, "issues": issues}
if __name__ == "__main__":
    pw = sys.argv[1] if len(sys.argv) > 1 else "P@ssw0rd"
    r = check(pw)
    meter = "█" * int(r["entropy"] / 5)
    print(f"Password: {'*' * len(pw)} ({len(pw)} chars)")
    print(f"Entropy:  {r['entropy']} bits {meter}")
    print(f"Strength: {r['strength'].upper()}")
    if r['issues']: print(f"Issues:   {', '.join(r['issues'])}")
