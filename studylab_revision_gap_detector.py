import math
def retention(days_since,revisions):
    stability=2*(1.8**revisions)  # days; each revision strengthens memory
    return round(math.exp(-days_since/stability),3)
def status(r): return "URGENT" if r<0.5 else "revise soon" if r<0.8 else "safe"
def report(topics):
    rows=[(name,retention(d,rev),status(retention(d,rev))) for name,d,rev in topics]
    return sorted(rows,key=lambda x:x[1])
def main():
    topics=[("Optics formulas",12,1),("Organic reactions",3,2),("Trigonometry identities",20,3),
            ("Cell biology",1,0),("Indian history dates",30,1)]
    for name,r,s in report(topics): print(f"{name}: retention {r:.0%} -> {s}")
    assert retention(0,0)==1.0 and retention(30,1)<retention(3,2)
    print("Self-check passed.")
if __name__=="__main__": main()
