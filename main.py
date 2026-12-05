import json,re,os
W=re.compile(r"[^\W_]+").findall
K=lambda s:[*map(str.lower,W(s))]
N=lambda s:[w for w in W(s)if w[0].isupper()and w!="I"]
L=lambda s:{w for w in K(s)if w[2:]}
def S(d):
 n,m,h,g=d["name"],d["mood"],d["history"],d["message"]
 mw=L(g);R={};c=""
 for x in h:
  if x>"d":
   if mw&L(x[6:]):R|=dict.fromkeys(N(x[6:]))
  else:c=x[11:]
 y="yay hug nap calm vent hype visit game".split()["hpsdtraxageclnbr".find(m[0]+m[2])//2]
 r=f"{n},{y},{','.join(R)}"
 if K(r)==K(c):r+=" a"
 E=[]
 for a in dict.fromkeys(N(g)):
  if E and len(E[-1]+a)<100:E[-1]+=" "+a
  else:E.append(a)
 return{"reply":r,"remember":E[:10]}
os.makedirs("/output",exist_ok=1)
for f in os.listdir("/input"):
 if f[-2:]=="in":open("/output/"+f[:-2]+"out","w").write(json.dumps(S(json.load(open("/input/"+f,"rb")))))
