import json,re,os
W=lambda s:re.findall(r"[^\W_]+",s)
N=lambda s:[w for w in W(s)if w[0].isupper()and w!="I"]
L=lambda s:{w.lower()for w in W(s)if w[2:]}
M=dict(zip("hap sad tir anx ang exc lon bor".split(),"yay hug nap calm vent hype visit game".split()))
def S(d):
 n,m,h,g=d["name"],d["mood"],d["history"],d["message"]
 mw=L(g);R=[];c=""
 for x in h:
  if x[0]=="u":
   if mw&L(x[6:]):R+=N(x[6:])
  else:c=x[11:]
 R=[*dict.fromkeys(R)]
 K=lambda s:[w.lower()for w in W(s)]
 Q=lambda r:K(r)==K(c)
 r=n+" "+M[m[:3]]+"! "+",".join(R)+"."
 if Q(r):r=r[:-1]+" ok."
 if len(r)>400:
  r=n+","+M[m[:3]]+","+",".join(R)
  if Q(r):r+=" ok"
 E=[]
 for a in dict.fromkeys(N(g)):
  if E and len(E[-1]+a)<100:E[-1]+=" "+a
  else:E.append(a)
 return{"reply":r,"remember":E[:10]}
os.makedirs("/output",exist_ok=1)
for f in os.listdir("/input"):
 if f[-3:]==".in":open("/output/"+f[:-3]+".out","w").write(json.dumps(S(json.load(open("/input/"+f,"rb"))))+"\n")
