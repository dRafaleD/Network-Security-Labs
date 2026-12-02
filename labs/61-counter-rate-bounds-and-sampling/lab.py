def review_delta(previous, current, modulus, elapsed_ms, max_per_second, same_generation):
    """Conservative delta for a synthetic monotonically increasing counter."""
    values = (previous, current, modulus, elapsed_ms, max_per_second)
    if any(type(value) is not int for value in values):
        raise ValueError("integers required")
    if modulus < 2 or elapsed_ms <= 0 or max_per_second < 0:
        raise ValueError("invalid sampling parameters")
    if not (0 <= previous < modulus and 0 <= current < modulus):
        raise ValueError("counter out of range")
    if same_generation is not True:
        return "unknown_generation", None
    # Round the rate bound upward to avoid claiming excessive precision.
    upper = (elapsed_ms * max_per_second + 999) // 1000
    candidate = (current - previous) % modulus
    if candidate > upper:
        return "inconsistent", None
    if candidate + modulus <= upper:
        return "ambiguous", None
    return "unique", candidate
