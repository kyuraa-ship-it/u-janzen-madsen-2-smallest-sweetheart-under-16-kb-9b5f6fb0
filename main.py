import json as j,re,os
W=re.compile(r"\w+").findall
K=lambda s:[*map(str.lower,W(s))]
N=lambda s:[w for w in W(s)if w[0].isupper()and w!="I"]
L=lambda s:{w for w in K(s)if w[2:]}
for f in os.listdir("/input"):
 n,m,h,g=j.load(open("/input/"+f,"rb")).values()
 mw=L(g);R=set();c=""
 for x in h:
  if x<"d":c=x[11:]
  elif mw&L(t:=x[6:]):R|=set(N(t))
 y="yay hug nap calm vent hype visit game".split()["hstaaelb".find(m[0])+(m[2]=="g")]
 R-=set(W(n));T=[n,y]+sorted(R);r=",".join(T)
 if K(r)==K(c):r=",".join(T[1:]+T[:1])
 E=[]
 for a in sorted({*N(g)}):
  if E and len(E[-1]+a)<100:E[-1]+=" "+a
  else:E.append(a)
 open("/output/"+f[:-2]+"out","w").write(j.dumps(dict(reply=r,remember=E[:10])))