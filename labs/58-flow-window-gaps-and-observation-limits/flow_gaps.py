def gaps(size, ranges):
    if type(size) is not int or size < 0:
        raise ValueError("invalid size")
    for a, b in ranges:
        if not (type(a) is int and type(b) is int and 0 <= a < b <= size):
            raise ValueError("invalid interval")
    end, missing = 0, []
    for a, b in sorted(ranges):
        if a > end:
            missing.append((end, a))
        end = max(end, b)
    if end < size:
        missing.append((end, size))
    return missing

if __name__ == "__main__":
    assert gaps(12, [(0, 5), (3, 8), (10, 12)]) == [(8, 10)]
    assert gaps(4, [(2, 4), (0, 2)]) == []
    assert gaps(3, []) == [(0, 3)]
    assert gaps(0, []) == []
    try:
        gaps(4, [(0, 5)])
    except ValueError:
        pass
    else:
        raise AssertionError("invalid range accepted")
    print("5 cases passed")
