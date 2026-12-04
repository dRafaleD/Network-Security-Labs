from fractions import Fraction

def observed_rate(windows):
    total=duration=unknown=0
    for ms, delta in windows:
        if type(ms) is not int or ms<=0:
            raise ValueError("invalid duration")
        if delta is None:
            unknown += ms
            continue
        if type(delta) is not int or delta<0:
            raise ValueError("invalid delta")
        total += delta
        duration += ms
    return (Fraction(total*1000,duration) if duration else None, duration, unknown)

if __name__ == "__main__":
    assert observed_rate([(1000,10),(3000,90)])==(25,4000,0)
    assert observed_rate([(1000,None),(1000,0)])==(0,1000,1000)
    assert observed_rate([(1000,None)])==(None,0,1000)
    print("3 checks passed")
