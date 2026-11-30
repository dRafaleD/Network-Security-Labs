def interval(previous, current, max_gap=10):
    t0, c0, g0 = previous
    t1, c1, g1 = current
    if any(type(x) is not int for x in (t0,t1,c0,c1,max_gap)) or min(t0,c0,c1) < 0 or max_gap < 1 or t1 <= t0:
        raise ValueError("invalid sample")
    if g0 != g1 or c1 < c0:
        return "reset_or_discontinuity", None
    if t1-t0 > max_gap:
        return "gap", None
    return "observed", c1-c0

if __name__ == "__main__":
    print(interval((0,100,"A"),(5,150,"A")))
    print(interval((5,150,"A"),(8,3,"B")))
