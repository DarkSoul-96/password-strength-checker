"""Estimate password strength locally. Nothing is sent anywhere.

Usage:
    python password_strength.py            # prompts without echoing
    python password_strength.py --demo     # checks a few example passwords
"""

from __future__ import annotations

import argparse
import getpass
import math
import re
import string

COMMON = {
    "password", "123456", "123456789", "qwerty", "abc123", "111111",
    "123123", "admin", "letmein", "welcome", "monkey", "dragon",
    "football", "iloveyou", "sunshine", "princess", "password1",
}

SEQUENCES = ["abcdefghijklmnopqrstuvwxyz", "0123456789", "qwertyuiop", "asdfghjkl"]


def _pool_size(password: str) -> int:
    pool = 0
    if any(c.islower() for c in password):
        pool += 26
    if any(c.isupper() for c in password):
        pool += 26
    if any(c.isdigit() for c in password):
        pool += 10
    if any(c in string.punctuation for c in password):
        pool += len(string.punctuation)
    if any(ord(c) > 127 for c in password):
        pool += 100
    return pool


def _penalties(password: str) -> list[str]:
    notes = []
    lowered = password.lower()
    if lowered in COMMON or any(word in lowered for word in COMMON if len(word) > 5):
        notes.append("contains a very common password or word")
    if re.search(r"(.)\1{2,}", password):
        notes.append("repeats the same character many times")
    for seq in SEQUENCES:
        for i in range(len(seq) - 3):
            if seq[i:i + 4] in lowered or seq[i:i + 4][::-1] in lowered:
                notes.append("contains a keyboard/alphabet sequence")
                return notes
    if re.search(r"(19|20)\d{2}", password):
        notes.append("contains what looks like a year")
    return notes


def check_password(password: str) -> dict:
    """Return score (0-4), label, estimated entropy bits, and advice."""
    if not password:
        return {"score": 0, "label": "empty", "entropy_bits": 0, "advice": ["enter a password"]}

    pool = _pool_size(password)
    entropy = len(password) * math.log2(pool) if pool else 0
    notes = _penalties(password)
    entropy -= 15 * len(notes)
    if len(password) < 8:
        entropy -= 20
    entropy = max(0, round(entropy))

    if entropy < 28:
        score, label = 0, "very weak"
    elif entropy < 40:
        score, label = 1, "weak"
    elif entropy < 60:
        score, label = 2, "fair"
    elif entropy < 80:
        score, label = 3, "strong"
    else:
        score, label = 4, "very strong"

    advice = list(notes)
    if len(password) < 12:
        advice.append("use at least 12 characters; a passphrase of random words works well")
    if not any(c.isupper() for c in password):
        advice.append("add uppercase letters")
    if not any(c.isdigit() for c in password):
        advice.append("add digits")
    if not any(c in string.punctuation for c in password):
        advice.append("add symbols")
    if not advice:
        advice.append("looks good; still use a unique password per site and enable 2FA")

    return {"score": score, "label": label, "entropy_bits": entropy, "advice": advice}


def main() -> int:
    parser = argparse.ArgumentParser(description="Check password strength locally.")
    parser.add_argument("--demo", action="store_true", help="Check example passwords.")
    args = parser.parse_args()

    samples = ["password", "Tr0ub4dor&3", "correct horse battery staple"] if args.demo else [getpass.getpass("Password: ")]
    for sample in samples:
        result = check_password(sample)
        shown = sample if args.demo else "(hidden)"
        print(f"{shown}: {result['label']} (score {result['score']}/4, ~{result['entropy_bits']} bits)")
        for tip in result["advice"]:
            print(f"  - {tip}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
