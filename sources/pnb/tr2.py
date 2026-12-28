import json,re,sys,os
from tr import rule,W,sk,clean,S
A=json.load(open('auto.json'))
def norm(w):
  import unicodedata
  return unicodedata.normalize('NFC',w)
def r2(w):
  tail=''
  m=re.match(r'^(.+?)(ਾਂ|ਆਂ|ੇਂ|ੀਂ|ੇ|ਏਂ|ਏ|ਈਏ)(ਗਾ|ਗੇ|ਗੀ|ਗੀਆਂ)$',w)
  if m and len(m[1])>0: w=m[1]+m[2];tail=' '+rule(m[3])
  m=re.match(r'^(.+?)(ਣ|ਨ|ਉ)(ਗੇ|ਗੀਆਂ)$',w)
  if not tail and m and len(m[1])>1: w=m[1]+m[2];tail=' '+rule(m[3])
  w=w.replace('ੰਮ','ਮ').replace('ੰਨ','ਨ').replace('ੰਣ','ਣ')
  w=re.sub('ਿਆ','ਯਾ',w);w=re.sub('ਿਓ','ਯੋ',w);w=re.sub('ਿਉ','ਯੂ',w)
  w=re.sub('(?<=.)ਇਆ','ਯਾ',w);w=re.sub('(?<=.)ਇਓ','ਯੋ',w)
  w=w.replace('ਾਵੋ','ਾਓ')
  r=rule(re.sub('੍ਹ','~',w)).replace('@','ھ')

  r=re.sub('([ای])ؤن',r'\1ون',r.replace('آؤند','آوند'));r=re.sub('^آپن','اپن',r)
  if w[0]=='ਉ' and len(w)>1:r='اُ'+r[1:]
  if w[0]=='ਇ' and len(w)>1:r='اِ'+r[1:]
  if w[0]=='ਏ' and r.startswith('اے') and len(r)>2:r='ای'+r[2:]
  if w.startswith('ਜਿਹ') or w.startswith('ਕਿਹੜ'):r=r[0]+'ی'+r[1:]
  if len(w)>2 and w.endswith('ੋਂ') : pass
  return r+tail
T=str.maketrans({'ص':'س','ث':'س','ذ':'ز','ض':'ز','ظ':'ز','ح':'ہ','ط':'ت','ق':'ک'})
def st(s):
  s=re.sub('[\u064b-\u0652]','',s).translate(T).replace('پھ','ف').replace('کھ','خ').replace('غ','گ').replace('ز','ج').replace('آ','ا').replace('ع','ا').replace('ئ','ی').replace('ؤ','و').replace('ے','ی')
  return re.sub('(.)\\1','\\1',re.sub('ہ$','',s))
arab=set('صثذضظحطقعفخغزش')
def deflt(w):
  k,r,u,q=A[w];d=r2(w)
  if u and u!=d and ' ' not in d:
    if st(u)==st(d) and (set(u)&arab)-(set(d)&arab): return d if False else u,None
    return d,u
  return d,None
SUF=sorted(['ਾ','ੇ','ੀ','ਾਂ','ੀਆਂ','ਿਆਂ','ਆਂ','ਂ','ਈ','ੋ','ੀਂ','ਿਓ','ਣ','ਦਾ','ਦੇ','ਦੀ','ਦੀਆਂ',''],key=len,reverse=True)
SA={'ਾ':'ا','ੇ':'ے','ੀ':'ی','ਾਂ':'اں','ੀਆਂ':'یاں','ਿਆਂ':'یاں','ਆਂ':'اں','ਈ':'ی','ੋ':'و','ੀਂ':'یں','ਿਓ':'یو','':'','ਂ':'ں'}
def load():
  F={}
  L=list(A)
  for f in sorted(os.listdir('fix')):
    for ln in open('fix/'+f):
      for it in ln.strip().split('|'):
        it=it.strip()
        if not it:continue
        i,_,v=it.partition(' ')
        i=int(i);w=L[i];v=v.strip()
        if v=='u' and not A[w][2]:
          print('NO-U',it,w,file=sys.stderr);continue
        F[w]=A[w][2] if v=='u' else v
  return F
def table():
  F=load();st0={}
  for w,v in F.items():
    if len(w)>=4 and ' ' not in v:st0[w]=v
    for s in ('ਾ','ੀ','ੇ'):
      if w.endswith(s) and len(w)>=5 and v.endswith(SA[s]):st0[w[:-1]]=v[:-1]
  out={}
  for w in A:
    if w in F:out[w]=(F[w],None,2);continue
    d,u=deflt(w);fl=0
    for s in SUF:
      if s in SA and s and w.endswith(s) and w[:-len(s)] in st0:
        d=st0[w[:-len(s)]]
        d=(d[:-1] if d.endswith('ہ') and s!='ਂ' and len(d)>3 and SA[s][0] in 'اےی' and 0 else d)+SA[s];fl=1;u=None;break
    out[w]=(d,u,fl)
  return out
if __name__=='__main__':
  a,b=int(sys.argv[1]),int(sys.argv[2]);t=table();L=list(A)
  o=[]
  for i in range(a,min(b,len(L))):
    d,u,f=t[L[i]]
    if f==2:continue
    o.append(f"{i} {d}"+(f"({u})" if u else ''))
  print('|'.join(o))
