# ╔════════════════════════════════════════════════════════════╗
# ║  Program: General text analysis functions (all variants).  ║
# ║  LR4: Files, classes, serializers, regex, std libraries.   ║
# ║  Version: 1.0                                              ║
# ║  Developer: Borisov A.V.                                   ║
# ║  Date: 2026-05-06                                          ║
# ╚════════════════════════════════════════════════════════════╝

import re


# ─────────────────────────────────────────────
#  Sentence analysis
# ─────────────────────────────────────────────

def split_into_sentences(text: str) -> list:
    """
    Split text into individual sentences using punctuation as delimiters.

    A sentence ends with '.', '!', or '?'. The delimiter is kept attached
    to the sentence for type classification.

    Args:
        text: Raw input text string.

    Returns:
        list: List of non-empty sentence strings.
    """
    # Split keeping the terminating punctuation with the sentence
    sentences = re.split(r'(?<=[.!?])\s+', text.strip())
    return [s.strip() for s in sentences if s.strip()]


def count_sentences(text: str) -> dict:
    """
    Count total sentences and break them down by type.

    Types:
        declarative  — ends with '.'
        interrogative — ends with '?'
        exclamatory  — ends with '!'

    Args:
        text: Raw input text string.

    Returns:
        dict: Keys 'total', 'declarative', 'interrogative', 'exclamatory'.
    """
    sentences = split_into_sentences(text)
    declarative   = sum(1 for s in sentences if s.endswith('.'))
    interrogative = sum(1 for s in sentences if s.endswith('?'))
    exclamatory   = sum(1 for s in sentences if s.endswith('!'))
    return {
        "total":         len(sentences),
        "declarative":   declarative,
        "interrogative": interrogative,
        "exclamatory":   exclamatory,
    }


def avg_sentence_length(text: str) -> float:
    """
    Calculate average sentence length in characters (words only, no spaces).

    Only alphabetic characters within each sentence are counted — punctuation
    and whitespace are excluded.

    Args:
        text: Raw input text string.

    Returns:
        float: Average character count per sentence, or 0.0 if no sentences.
    """
    sentences = split_into_sentences(text)
    if not sentences:
        return 0.0
    lengths = []
    for sentence in sentences:
        # Extract words (sequences of letters only)
        words = re.findall(r'[A-Za-zА-Яа-яЁё]+', sentence)
        lengths.append(sum(len(w) for w in words))
    return sum(lengths) / len(lengths)


# ─────────────────────────────────────────────
#  Word analysis
# ─────────────────────────────────────────────

def extract_words(text: str) -> list:
    """
    Extract all words (sequences of letters) from the text.

    Args:
        text: Raw input text string.

    Returns:
        list: List of word strings (punctuation stripped).
    """
    return re.findall(r'[A-Za-zА-Яа-яЁё]+', text)


def avg_word_length(text: str) -> float:
    """
    Calculate the average word length in characters across the entire text.

    Args:
        text: Raw input text string.

    Returns:
        float: Average number of characters per word, or 0.0 if no words.
    """
    words = extract_words(text)
    if not words:
        return 0.0
    return sum(len(w) for w in words) / len(words)


# ─────────────────────────────────────────────
#  Smiley detection
# ─────────────────────────────────────────────

def count_smileys(text: str) -> int:
    """
    Count the number of smileys in the text according to the lab definition.

    A smiley satisfies ALL of the following rules:
        1. Starts with exactly one ':' or ';'.
        2. Followed by zero or more '-' characters.
        3. Ends with one or more identical bracket characters from: ( ) [ ]
        4. No other characters appear inside the smiley.

    Valid examples  : :)   ;--)   :---[[[   ;((
    Invalid examples: ]    ;--    :         )

    Args:
        text: Raw input text string.

    Returns:
        int: Total count of smiley occurrences found.
    """
    pattern = r'[:;]-*(\(+|\)+|\[+|\]+)'
    matches = re.findall(pattern, text)
    return len(matches)


# ─────────────────────────────────────────────
#  Results formatter
# ─────────────────────────────────────────────

def build_general_report(text: str) -> str:
    """
    Build a formatted string containing all general text statistics.

    Includes: sentence counts by type, average sentence length,
    average word length, and smiley count.

    Args:
        text: Raw input text string.

    Returns:
        str: Multi-line report string ready for printing or saving.
    """
    sc  = count_sentences(text)
    asl = avg_sentence_length(text)
    awl = avg_word_length(text)
    sm  = count_smileys(text)

    lines = [
        "=" * 60,
        "  GENERAL TEXT ANALYSIS",
        "=" * 60,
        f"  Total sentences       : {sc['total']}",
        f"    Declarative  (.)    : {sc['declarative']}",
        f"    Interrogative (?)   : {sc['interrogative']}",
        f"    Exclamatory  (!)    : {sc['exclamatory']}",
        f"  Avg sentence length   : {asl:.2f} chars (letters only)",
        f"  Avg word length       : {awl:.2f} chars",
        f"  Smileys found         : {sm}",
        "=" * 60,
    ]
    return "\n".join(lines)
