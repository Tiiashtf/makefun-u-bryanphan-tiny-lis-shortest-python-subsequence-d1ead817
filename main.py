import bisect, glob
a, = glob.glob('/input/*')
n = map(int, open(a).read().split())
s = open(a.replace('in','out'),'w')
for i in range(next(n)):
    b = []
    for i in range(next(n)):
        d = next(n); i = bisect.bisect(b, d - 1); b[i:i + 1] = d,
    print(len(b), file=s)