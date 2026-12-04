def summarize(deltas):
    if any(x is not None and (type(x) is not int or x<0) for x in deltas):
        raise ValueError("invalid delta")
    known=[x for x in deltas if x is not None]
    return {"observed_total":sum(known),"known":len(known),"unknown":len(deltas)-len(known)}

if __name__ == "__main__":
    assert summarize([0,None,10])=={"observed_total":10,"known":2,"unknown":1}
    assert summarize([None])["known"]==0
    assert summarize([])["unknown"]==0
    print("3 checks passed")
