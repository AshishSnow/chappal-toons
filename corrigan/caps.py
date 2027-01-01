def caps():
    o=[]
    for k,(a,b,x) in K.items():
        A=x.split(); ws=[(re.sub(r'\W','',w[0].lower()),w[1]) for w in WD_ if w[3]==k]; T=[None]*len(A); j=0
        for i,q in enumerate(A):
            z=re.sub(r'\W','',q.lower()); h=[m for m in range(j,min(j+4,len(ws))) if ws[m][0]==z]
            if h: T[i]=ws[h[0]][1]; j=h[0]+1
        T[0]=a; L=np.cumsum([0]+[len(q)+1 for q in A]); kn=[(i,u) for i,u in enumerate(T) if u is not None]+[(len(A),b)]
        for i in range(len(A)):
            if T[i] is None: p=[q for q in kn if q[0]<i][-1]; n=[q for q in kn if q[0]>i][0]; T[i]=p[1]+(n[1]-p[1])*(L[i]-L[p[0]])/max(1,L[n[0]]-L[p[0]])
        sent=[]; cur=[]
        for i,q in enumerate(A):
            cur.append(i)
            if q[-1] in '.?!,' or i==len(A)-1: sent.append(cur); cur=[]
        out=[]
        for s in sent:
            n=sum(len(A[i])+1 for i in s); c_=max(1,math.ceil(n/30)); tgt=n/c_; g=[]; acc=0
            for i in s:
                g.append(i); acc+=len(A[i])+1
                if acc>=tgt-2.5 and i!=s[-1]: out.append(g); g=[]; acc=0
            g and out.append(g)
        mg=[]
        for g in out:
            if mg and WHO[k]!='n' and sum(len(A[i])+1 for i in mg[-1]+g)<=30: mg[-1]=mg[-1]+g
            else: mg.append(g)
        o+=[[T[g[0]],None,' '.join(A[i] for i in g),WHO[k],b] for g in mg]
    for i,q in enumerate(o): nx=o[i+1][0] if i+1<len(o) else 99; q[1]=min(nx,q[4]+.25)
    return o
