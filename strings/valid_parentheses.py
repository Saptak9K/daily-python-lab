"""Valid Parentheses.

Problem: given a string of ()[]{} characters, return True if every bracket is
closed by the same type in the correct order.

Approach: stack. Push openers; on a closer, the top of the stack must be its
matching opener.

Complexity: O(n) time, O(n) space.
"""

PAIRS = {")": "(", "]": "[", "}": "{"}


def is_valid(s: str) -> bool:
    stack: list[str] = []
    for ch in s:
        if ch in PAIRS:
            if not stack or stack.pop() != PAIRS[ch]:
                return False
        else:
            stack.append(ch)
    return not stack
