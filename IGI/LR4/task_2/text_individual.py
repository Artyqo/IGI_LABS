# ╔═══════════════════════════════════════════════════════════╗
# ║  Program: Individual text tasks for variant 4.            ║
# ║  LR4: Files, classes, serializers, regex, std libraries.  ║
# ║  Version: 1.0                                             ║
# ║  Developer: Borisov A.V.                                  ║
# ║  Date: 2026-05-06                                         ║
# ╚═══════════════════════════════════════════════════════════╝

import re


# ─────────────────────────────────────────────
#  Task 1 — Replace spaces with a given character
# ─────────────────────────────────────────────

def replace_spaces(text: str, char: str) -> str:
    """
    Return the text with every space character replaced by the given char.

    Args:
        text: Original input text.
        char: Single character to substitute for each space.

    Returns:
        str: Modified text with spaces replaced.

    Raises:
        ValueError: If char is not exactly one character.
    """
    if len(char) != 1:
        raise ValueError("Replacement must be exactly one character.")
    return text.replace(" ", char)


# ─────────────────────────────────────────────
#  Task 2 — GUID validation
# ─────────────────────────────────────────────

def is_valid_guid(s: str) -> bool:
    """
    Check whether the given string is a valid GUID (with or without braces).

    A GUID consists of 8-4-4-4-12 hexadecimal digits separated by hyphens.
    Optionally wrapped in curly braces: {xxxxxxxx-xxxx-xxxx-xxxx-xxxxxxxxxxxx}.

    Valid examples  : e02fd0e4-00fd-090A-ca30-0d00a0038ba0
                      {e02fd0e4-00fd-090A-ca30-0d00a0038ba0}
    Invalid examples: e02fd0e400fd090Aca300d00a0038ba0
                      {e02fd0e4-00fd-090A-ca30-0d00a0038ba0
                      e02fd0e4-00fd-090A-ca30-0d00a0038ba0}

    Args:
        s: String to validate.

    Returns:
        bool: True if the string is a valid GUID, False otherwise.
    """
    pattern = (
        r'^(\{)?'
        r'[0-9A-Fa-f]{8}-'
        r'[0-9A-Fa-f]{4}-'
        r'[0-9A-Fa-f]{4}-'
        r'[0-9A-Fa-f]{4}-'
        r'[0-9A-Fa-f]{12}'
        r'(?(1)\})$'
    )

    return bool(re.match(pattern, s.strip()))


# ─────────────────────────────────────────────
#  Task 3 — Count uppercase and lowercase letters
# ─────────────────────────────────────────────

def count_letter_cases(text: str) -> dict:
    """
    Count the number of uppercase and lowercase letters in the text.

    All alphabetic Unicode characters are counted.
    Digits, punctuation, and whitespace are ignored.

    Args:
        text: Input text string.

    Returns:
        dict: Keys 'uppercase' and 'lowercase' with integer counts.
    """
    uppercase = sum(1 for ch in text if ch.isupper())
    lowercase = sum(1 for ch in text if ch.islower())
    return {"uppercase": uppercase, "lowercase": lowercase}


# ─────────────────────────────────────────────
#  Task 4 — Find first word containing 'z'
# ─────────────────────────────────────────────

def find_first_word_with_letter(text: str, letter: str = 'z') -> dict:
    """
    Find the first word in the text that contains the specified letter.

    The search is case-insensitive.

    Args:
        text:   Input text string.
        letter: Single letter to search for (default 'z').

    Returns:
        dict: Keys 'word' (str or None) and 'position' (1-based int or None).
              Both values are None if no matching word is found.
    """
    words = re.findall(r'[A-Za-zА-Яа-яЁё]+', text)
    target = letter.lower()
    for idx, word in enumerate(words, start=1):
        if target in word.lower():
            return {"word": word, "position": idx}
    return {"word": None, "position": None}


# ─────────────────────────────────────────────
#  Task 5 — Remove words starting with 'a'
# ─────────────────────────────────────────────

def remove_words_starting_with(text: str, letter: str = 'a') -> str:
    """
    Return the text with all words starting with the given letter removed.

    The match is case-insensitive. Surrounding whitespace is normalised
    after removal so double spaces do not appear.

    Args:
        text:   Input text string.
        letter: Starting letter of words to remove (default 'a').

    Returns:
        str: Text with matching words removed and whitespace normalised.
    """
    # Pattern: word boundary + target letter (any case) + remaining letters
    pattern = rf'\b[{letter.upper()}{letter.lower()}][A-Za-zА-Яа-яЁё]*\b'
    result = re.sub(pattern, '', text)
    # Collapse multiple spaces into one and strip leading/trailing whitespace
    result = re.sub(r' {2,}', ' ', result).strip()
    return result


# ─────────────────────────────────────────────
#  Results formatter
# ─────────────────────────────────────────────

def build_individual_report(text: str, replace_char: str, guid_string: str) -> str:
    """
    Build a formatted report for all individual tasks of variant 4.

    Args:
        text:         The source text to analyse.
        replace_char: Character to substitute for spaces (task 1).
        guid_string:  String to validate as GUID (task 2).

    Returns:
        str: Multi-line report string ready for printing or saving.
    """
    replaced   = replace_spaces(text, replace_char)
    guid_valid = is_valid_guid(guid_string)
    cases      = count_letter_cases(text)
    z_result   = find_first_word_with_letter(text, 'z')
    no_a       = remove_words_starting_with(text, 'a')

    lines = [
        "=" * 60,
        "  INDIVIDUAL ANALYSIS — VARIANT 4",
        "=" * 60,
        "",
        f"  [1] Text with spaces replaced by '{replace_char}':",
        f"  {replaced}",
        "",
        f"  [2] GUID validation for: '{guid_string}'",
        f"      Result: {'✔ Valid GUID' if guid_valid else '✘ Not a valid GUID'}",
        "",
        f"  [3] Letter case count:",
        f"      Uppercase letters : {cases['uppercase']}",
        f"      Lowercase letters : {cases['lowercase']}",
        "",
        f"  [4] First word containing 'z':",
    ]

    if z_result["word"]:
        lines.append(f"      Word: '{z_result['word']}'  at position #{z_result['position']}")
    else:
        lines.append("      No word containing 'z' found.")

    lines += [
        "",
        f"  [5] Text without words starting with 'a':",
        f"  {no_a}",
        "",
        "=" * 60,
    ]
    return "\n".join(lines)