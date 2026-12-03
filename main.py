import glob,json,os,re
p=glob.glob('/input/*.in')[0]
d=json.load(open(p))
W=lambda s:re.findall(r'[^\W_]+',s)
m={w.lower()for w in W(d['message'])if len(w)>2}
r=[]
for h in d['history']:
 if h[:6]=='user: ':
  ws=W(h[6:])
  if m&{w.lower()for w in ws if len(w)>2}:
   r+=[w for w in ws if w[0].isupper()and w!='I'and w not in r]
mood=dict(zip(*[iter('sad hug happy yay tired nap anxious calm angry vent excited hype lonely visit bored game'.split())]*2))[d['mood']]
reply=f"{d['name']}, {mood}, dear!"+(' '+' '.join(r)+'.'if r else'')
names=[w for w in W(d['message'])if w[0].isupper()and w!='I']
os.makedirs('/output',exist_ok=1)
open('/output/'+p[7:-3]+'.out','w').write(json.dumps({'reply':reply,'remember':[' '.join(names)]if names else[]})+'\n')
