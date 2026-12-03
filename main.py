import json, glob, re
W = re.compile(r"\w+").findall
f = glob.glob('/input/*.in')[0]
d = json.load(open(f))
n, m, h, s = d['name'], d['mood'], d['history'], d['message']
w = W(s)
mw = {x.lower() for x in w if len(x) > 2}
r = []
for l in h:
    if l[:6] == 'user: ':
        t = W(l[6:])
        if any(len(x) > 2 and x.lower() in mw for x in t):
            r += [x for x in t if x[0].isupper() and x != 'I' and x not in r]
o = 'yay sorry rest breathe vent thrilling company game'.split()[
    'happy sad tired anxious angry excited lonely bored'.split().index(m)]
p = f"{n}, {o}! tell me more"
if r:
    p += ', thinking of ' + ', '.join(r)
p += '.'
R, e = [], ''
for x in w:
    if x[0].isupper() and x != 'I':
        if e and len(e) + len(x) > 94:
            R.append(e)
            e = x
        else:
            e = e + ' ' + x if e else x
if e:
    R.append(e)
open('/output/' + f[7:-3] + '.out', 'w').write(
    json.dumps({'reply': p, 'remember': R}) + '\n')
