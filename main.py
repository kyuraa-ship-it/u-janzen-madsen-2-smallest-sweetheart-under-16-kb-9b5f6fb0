import json as j,re,os
K=lambda s:re.findall(r"[^\W_]+",s.lower())
N=lambda s:[w for w in re.findall(r"[^\W_]+",s)if w[0].isupper()and w!="I"]
L=lambda s:{w for w in K(s)if w[2:]}
for f in os.listdir("/input"):
 n,m,h,g=j.load(open("/input/"+f)).values();R=set();c=""
 for x in h:
  if x<"d":c=x[11:]
  elif L(g)&L(t:=x[6:]):R|={*N(t)}
 R-={n};r=" ".join(T:=[n,"yay hug nap safe vent hype visit game".split()["hstaaelb".find(m[0])+(m[2]=="g")]]+sorted(R));E=re.findall(r".{1,100}(?= |$)",' '.join(sorted({*N(g)})))[:10]
 if K(r)==K(c):r=" ".join(T[1:]+T[:1]);r+=" a"*(K(r)==K(c))
 open("/output/"+f[:-2]+"out","w").write(j.dumps({"reply":r,"remember":E}))
