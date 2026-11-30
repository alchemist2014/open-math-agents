"""Upper bound over rank schedules satisfying all interval component-size tests."""
from collections import defaultdict
from itertools import combinations


def partitions(mask):
    if not mask:
        yield ()
        return
    root = mask & -mask
    rest = mask ^ root
    sub = rest
    while sub:
        for tail in partitions(rest ^ sub):
            yield (root | sub,) + tail
        sub = (sub - 1) & rest


def subsets(part):
    return [sum(sub) for k in range(len(part)+1) for sub in combinations(part,k)]


def maximal(points):
    best=[]
    for v in sorted(points,reverse=True):
        if not any(all(a<=b for a,b in zip(v,w)) for w in best):
            best.append(v)
    return best


def shape(p):
    return tuple(sorted(x.bit_count() for x in p))


def relabel(source, target):
    # Pair equally sized blocks, then their elements in increasing order.
    key=lambda b:(b.bit_count(), b)
    transform={}
    for a,b in zip(sorted(source,key=key), sorted(target,key=key)):
        xs=[1<<i for i in range(8) if a>>i&1]
        ys=[1<<i for i in range(8) if b>>i&1]
        transform.update(zip(xs,ys))
    return lambda mask:sum(y for x,y in transform.items() if mask & x)


def main():
    parts=list(partitions(255))
    reps={shape(p):p for p in parts}
    masks={s:subsets(p) for s,p in reps.items()}
    masks2=sum(1<<t for t in range(256) if t.bit_count()==2)
    masks23=sum(1<<t for t in range(256) if 2<=t.bit_count()<=3)
    frontier={s:{(0,0,int(s!=(2,2,2,2))):[tuple(1 for _ in ms)]} for s,ms in masks.items()}
    for depth in range(2,5):
        later={}
        for s,q in reps.items():
            proper={v for v in masks[s] if 2<=v.bit_count()<=4}
            options=defaultdict(set)
            for p in parts:
                k=shape(p)
                rename=relabel(reps[k],p)
                ordered=[rename(t) for t in masks[k]]
                common=[(orig,1<<new) for orig,new in zip(masks[k],ordered) if new in proper]
                j2=sum(bit for _,bit in common)
                if j2 & masks2: continue
                sums=[tuple(i for i,z in enumerate(ordered) if y&z==y) for y in masks[s]]
                def shared(flags):
                    return sum(bit for orig,bit in common if flags >> orig & 1)
                for (old2,old3,defects),vs in frontier[k].items():
                    j3=shared(old2)
                    if j3 & masks23 or shared(old3): continue
                    dest=options[(j2,j3,defects+int(s!=(2,2,2,2)))]
                    for v in vs:
                        dest.add(tuple(sum(v[i] for i in row) for row in sums))
            later[s]={key:maximal(opts) for key,opts in options.items()}
        frontier=later
    for s,states in sorted(frontier.items()):
        ms=masks[s]
        indices=[ms.index(255^t) for t in ms]
        reversed_states={h:[tuple(v[i] for i in indices) for v in vs] for h,vs in states.items()}
        bounds=[0]*8
        for (l2,l3,dl),vs in states.items():
            for (r2,r3,dr),ws in reversed_states.items():
                if l2&r2&masks23 or l3&r2 or l2&r3: continue
                d=dl+dr-int(s!=(2,2,2,2))
                bounds[d]=max(bounds[d],max(sum(x*y for x,y in zip(v,w)) for v in vs for w in ws))
        print(s,'states',len(states),'profiles',sum(map(len,states.values())),'upper by defects',bounds,flush=True)


if __name__=='__main__':
    main()
