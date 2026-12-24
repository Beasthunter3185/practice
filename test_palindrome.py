import pytest
from palindrome import isPalindrome


def test_valid_palindrome_simple():
    assert isPalindrome("Madam") is True


def test_valid_palindrome_with_whitespace():
    # Whitespace removed; punctuation remains, so this phrase is a palindrome
    assert isPalindrome("Able was I ere I saw Elba") is True


def test_non_palindrome():
    assert isPalindrome("Hello world") is False


def test_punctuation_included():
    # Punctuation is part of the test, so this is not a palindrome
    assert isPalindrome("Madam, I'm Adam") is False


def test_whitespace_only_strings():
    with pytest.raises(TypeError):
        isPalindrome("")
    with pytest.raises(TypeError):
        isPalindrome("   ")
    with pytest.raises(TypeError):
        isPalindrome("\n\t")


def test_non_string_inputs():
    with pytest.raises(TypeError):
        isPalindrome(None)
    with pytest.raises(TypeError):
        isPalindrome(123)


def test_unicode_whitespace_removal():
    # Contains NBSP (U+00A0) and EM SPACE (U+2003), both treated as whitespace
    s = "A\u00A0B\u2003B\u00A0A"
    assert isPalindrome(s) is True


def test_unicode_palindrome():
    # Unicode emoji characters
    assert isPalindrome("😀😃😄😃😀") is True


def test_case_insensitivity():
    assert isPalindrome("Madam") is True
    assert isPalindrome("Madam ") is True
