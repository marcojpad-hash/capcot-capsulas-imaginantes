import re, json
def sentences(text):
    text=" ".join(text.split())
    parts=re.split(r'(?<=[.?!])\s+(?=[«¿¡A-ZÁÉÍÓÚÑ0-9"])',text)
    return [p.strip() for p in parts if p.strip()]
def group(sents,n=7):
    w=[len(s.split()) for s in sents]; tot=sum(w); k=min(n,len(sents))
    # partición contigua que minimiza la desviación respecto a tot/k
    best=None
    import itertools
    m=len(sents)
    # DP
    INF=1e9
    pre=[0]
    for x in w: pre.append(pre[-1]+x)
    tgt=tot/k
    dp=[[INF]*(m+1) for _ in range(k+1)]; bk=[[0]*(m+1) for _ in range(k+1)]
    dp[0][0]=0
    for g in range(1,k+1):
        for i in range(g,m+1):
            for j in range(g-1,i):
                c=dp[g-1][j]+(pre[i]-pre[j]-tgt)**2
                if c<dp[g][i]: dp[g][i]=c; bk[g][i]=j
    out=[]; i=m
    for g in range(k,0,-1):
        j=bk[g][i]; out.append(sents[j:i]); i=j
    return [" ".join(x) for x in reversed(out)]
if __name__=="__main__":
    import sys
    G={int(k):v for k,v in json.load(open(sys.argv[1])).items()}
    for n in sorted(G):
        gs=group(sentences(G[n]))
        print("=====",n,len(gs),"escenas",[len(g.split()) for g in gs])
        for i,g in enumerate(gs): print(f"  [{i+1}] {g}")
