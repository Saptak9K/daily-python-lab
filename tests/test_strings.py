from strings.valid_anagram import is_anagram
from strings.valid_parentheses import is_valid


def test_anagram_true():
    assert is_anagram("anagram", "nagaram")


def test_anagram_false():
    assert not is_anagram("rat", "car")


def test_anagram_length_mismatch():
    assert not is_anagram("a", "ab")


def test_anagram_empty():
    assert is_anagram("", "")


def test_parentheses_valid():
    assert is_valid("()[]{}")
    assert is_valid("{[]}")
    assert is_valid("")


def test_parentheses_invalid():
    assert not is_valid("(]")
    assert not is_valid("([)]")
    assert not is_valid("(")
    assert not is_valid(")")
