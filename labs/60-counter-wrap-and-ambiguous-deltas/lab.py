def delta(previous, current, modulus, same_generation, single_wrap_bound):
    if any(type(x) is not int for x in (previous,current,modulus)):
        raise ValueError("integer counters required")
    if modulus <= 1 or not (0 <= previous < modulus and 0 <= current < modulus):
        raise ValueError("counter out of range")
    if same_generation is not True or single_wrap_bound is not True:
        return None
    return (current - previous) % modulus
