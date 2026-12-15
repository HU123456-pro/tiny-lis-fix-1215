import os
from bisect import bisect_left

name = os.listdir('/input')[0]
data = list(map(int, open('/input/' + name).read().split()))
pos, out = 1, []
for _ in range(data[0]):
    n, tails = data[pos], []
    pos += 1
    for x in data[pos:pos + n]:
        i = bisect_left(tails, x)
        if i == len(tails):
            tails.append(x)
        else:
            tails[i] = x
    pos += n
    out.append(str(len(tails)))
os.makedirs('/output', exist_ok=True)
open('/output/' + name[:-2] + 'out', 'w').write('\n'.join(out) + '\n')
