"""
A module providing a robust palindrome checker.

The `isPalindrome` function accepts only non-empty, non-whitespace‑only strings,
removes all whitespace (including Unicode whitespace), and performs a
case‑insensitive comparison of the resulting string against its reverse.
All other characters—including punctuation and Unicode symbols—are treated
as part of the test.
"""

def isPalindrome(s: str) -> bool:
    """
    Determine whether the given string is a palindrome.

    Parameters
    ----------
    s : str
        The string to test. Must be non-empty and not consist solely of
        whitespace characters.

    Returns
    -------
    bool
        True if `s` is a palindrome according to the rules described in the
        module docstring, False otherwise.

    Raises
    ------
    TypeError
        If `s` is not a string, is empty, or contains only whitespace.
    """
    # Validate type
    if not isinstance(s, str):
        raise TypeError("Input must be a string")

    # Ensure the string is not empty or whitespace-only
    if not s or s.strip() == "":
        raise TypeError("Input string must be non-empty and not whitespace only")

    # Remove all whitespace characters (including Unicode whitespace)
    cleaned = "".join(ch for ch in s if not ch.isspace())

    # Compare in a case‑insensitive manner
    cleaned_lower = cleaned.lower()
    return cleaned_lower == cleaned_lower[::-1]
