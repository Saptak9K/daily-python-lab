"""Valid Anagram.

Problem: return True if two strings contain exactly the same characters with
the same counts.

Approach: compare character frequency counters.

Complexity: O(n) time, O(k) space where k is the number of distinct characters.
"""

from collections import Counter


def is_anagram(a: str, b: str) -> bool:
    return len(a) == len(b) and Counter(a) == Counter(b)
