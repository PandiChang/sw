import json as j,os,re
W='yay hug nap calm rant hype alone game'.split()
f=os.listdir('/input')[0]
d=j.load(open('/input/'+f))
w=lambda s:re.findall(r'\w+',s)
N=lambda s:[x for x in w(s)if x!='I'and x[0].isupper()]
m={x.lower()for x in w(d['message'])if x[2:]}
r=[]
for h in d['history']:
 if h[0]=='u'and any(x.lower()in m and x[2:]for x in w(h[6:])):
  r+=[n for n in N(h[6:])if n not in r]
v=W['hap sad tir anx ang exc lon bor'.split().index(d['mood'][:3])]
R=' '.join([d['name']+',',v,v+'!']+r)
j.dump({'reply':R,'remember':N(d['message'])[:10]},open('/output/'+f[:-3]+'.out','w'))
