"""
Wiegand Number Converter

Utility for converting and hashing badge numbers used in Wiegand-based
access control systems. Supports SHA-256 hashing with modulo mapping
for badge number translation.

Usage:
    python wiegand_converter.py
"""

import hashlib


def hash_badge_number(number: int, modulo: int = 38580) -> int:
    """
    Hash a badge number using SHA-256 and map it to a target range.

    Args:
        number: The original badge/card number.
        modulo: The target range upper bound.

    Returns:
        The hashed number within [0, modulo).
    """
    number_bytes = str(number).encode()
    digest = hashlib.sha256(number_bytes).hexdigest()
    return int(digest, 16) % modulo


def transform_number(number: int, factor: int = 12345, modulo: int = 38580) -> int:
    """
    Simple linear transformation for badge number mapping.

    Args:
        number: The original badge/card number.
        factor: Multiplication factor.
        modulo: The target range upper bound.

    Returns:
        The transformed number within [0, modulo).
    """
    return (number * factor) % modulo


if __name__ == "__main__":
    test_number = 230784
    print(f"Original number : {test_number}")
    print(f"SHA-256 hash    : {hash_badge_number(test_number)}")
    print(f"Linear transform: {transform_number(test_number)}")
