import collections,sys,json,pickle
sys.path.insert(0,'/root/w/smt')
from prep import *
S=load(SRC['MRI']);T=load(TGT['ahr']);tb={k[0] for k in T}
F=collections.Counter(w for k,v in S.items() if k[0] not in tb for w in tok(v,True))
L=collections.defaultdict(collections.Counter);R=collections.Counter()
D='/root/w/smt/m-ahr/'
for a,b,f,r in zip(open(D+'s'),open(D+'t'),open(D+'f'),open(D+'r')):
  a,b=a.split(),b.split()
  for x in set(f.split())&set(r.split()):
    i,j=map(int,x.split('-'));L[a[i]][b[j]]+=1;R[b[j]]+=1
pickle.dump((F,L,R),open('/root/w/ahr/lex.pkl','wb'))
if __name__=='__main__':
  n=int(sys.argv[1]);m=int(sys.argv[2]) if len(sys.argv)>2 else 0
  tot=sum(F.values());print(len(F),tot,'seen',sum(k for w,k in F.items() if w in L)/tot)
  for w,k in F.most_common(n)[m:]:
    c=L.get(w)
    print(w,k,' '.join(f'{y}{100*q//sum(c.values())}' for y,q in c.most_common(4)) if c else '-',end=' | ')
