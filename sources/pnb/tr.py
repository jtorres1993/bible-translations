import json,re,collections,unicodedata,difflib
W=re.compile(r"[\u0A00-\u0A7F]+")
pa=json.load(open('../x-bibles-now/pa.json'))['v'];ur=json.load(open('../x-bibles-39/ur.json'))['v']
N=lambda s:unicodedata.normalize('NFC',s)
cons=dict(zip('ਕਗਙਚਜਞਟਡਣਤਦਨਪਬਮਯਰਲਵੜਸਹ','ک گ ن چ ج ن ٹ ڈ ن ت د ن پ ب م ی ر ل و ڑ س ہ'.split()))
cons.update({'ਖ':'کھ','ਘ':'گھ','ਛ':'چھ','ਝ':'جھ','ਠ':'ٹھ','ਢ':'ڈھ','ਥ':'تھ','ਧ':'دھ','ਫ':'پھ','ਭ':'بھ','ਸ਼':'ش','ਖ਼':'خ','ਗ਼':'غ','ਜ਼':'ز','ਫ਼':'ف','ਲ਼':'ل'})
ind={'ਅ':'ا','ਆ':'آ','ਇ':'ا','ਈ':'ای','ਉ':'ا','ਊ':'او','ਏ':'اے','ਐ':'ای','ਓ':'او','ਔ':'او'}
def rule(w):
  w=unicodedata.normalize('NFD',w)
  for a,b in (('ਸ਼','ਸ਼'),('ਖ਼','ਖ਼'),('ਗ਼','ਗ਼'),('ਜ਼','ਜ਼'),('ਫ਼','ਫ਼'),('ਲ਼','ਲ਼')):w=w.replace(unicodedata.normalize('NFD',a),{'ਸ਼':'\u0A36','ਖ਼':'\u0A59','ਗ਼':'\u0A5A','ਜ਼':'\u0A5B','ਫ਼':'\u0A5E','ਲ਼':'\u0A33'}[unicodedata.normalize('NFC',a) if 0 else a])
  o='';n=len(w)
  for i,c in enumerate(w):
    end=i==n-1 or w[i+1:] in('ਂ','ਁ')
    if c in cons:o+=cons[c]
    elif c in ind:
      if i==0:o+=ind[c]
      else:
        v={'ਅ':'','ਆ':'آ' if o[-1:]=='ا' else 'ا','ਇ':'ئ','ਈ':'ئی','ਉ':'ؤ','ਊ':'ؤ','ਏ':'ئے' if end else 'ئی','ਐ':'ئے' if end else 'ئی','ਓ':'ؤ','ਔ':'ؤ'}[c]
        o+=v
    elif c=='\u0A36':o+='ش'
    elif c=='\u0A59':o+='خ'
    elif c=='\u0A5A':o+='غ'
    elif c=='\u0A5B':o+='ز'
    elif c=='\u0A5E':o+='ف'
    elif c=='\u0A33':o+='ل'
    elif c=='~':o+='@'
    elif c=='ਾ':o+='ا'
    elif c=='ੀ':o+='ی'
    elif c in 'ੇੈ':o+='ے' if i==n-1 else 'ی'
    elif c in 'ੂੋੌ':o+='و'
    elif c in 'ਂੰ':o+='ں' if i==n-1 else 'ن'
  return o
S=str.maketrans({'ص':'س','ث':'س','ذ':'ز','ض':'ز','ظ':'ز','ح':'ہ','ط':'ت','ع':'ا','آ':'ا','ق':'ک','ھ':'ہ','ں':'ن','ے':'ی','ئ':'ی','ۓ':'ی','أ':'ا','ؤ':'و','ۂ':'ہ','ۃ':'ہ','ف':'پ','خ':'ک','غ':'گ','ش':'س','ز':'ج','ڑ':'ر','ٹ':'ت','ڈ':'د'})
def sk(s):
  s=s.translate(S);s=re.sub('ہ$','',s);s=re.sub('^ی?س','س',s);return re.sub(r'(.)\1',r'\1',s)
def clean(s):
  s=re.sub('[\u064b-\u065f\u0670\u0610-\u061a\u06d6-\u06ed]','',unicodedata.normalize('NFC',s)).replace('ي','ی').replace('ك','ک').replace('هٔ','ہ').replace('ئ ','ئ ');return s.replace('یٔ','ئ')
if __name__=='__main__':
  C=collections.Counter();occ=collections.defaultdict(list);U=[];uc=collections.Counter()
  for b in pa:
    for c,ch in enumerate(pa[b]):
      for v,t in enumerate(ch):
        us=set(re.findall('[\u0621-\u06d3]+',clean(ur[b][c][v] or ''))) if c<len(ur[b]) and v<len(ur[b][c]) else set()
        U.append(us);uc.update(us)
        for w in W.findall(t or ''):
          C[w]+=1
          if len(occ[w])<60 and (not occ[w] or occ[w][-1]!=len(U)-1):occ[w].append(len(U)-1)
  ks={u:sk(u) for u in uc}
  out={}
  for w,k in C.most_common():
    r=rule(w);s=sk(r);cc=collections.Counter()
    for i in occ[w]:cc.update(U[i])
    best=None;bs=0
    n=len(occ[w])
    for u,m in cc.items():
      if abs(len(ks[u])-len(s))>2 or (m<max(1,.15*n)):continue
      if ks[u]==s:q=1
      else:q=difflib.SequenceMatcher(None,ks[u],s).ratio()
      if len(s)<4 and q<1:continue
      if q<.74:continue
      z=q+.4*min(1,m/n)
      if z>bs:bs=z;best=u;bq=q
    out[w]=[k,r,best if best else None,round(bq,2) if best else 0]
  json.dump(out,open('auto.json','w'),ensure_ascii=False)
  L=list(out.items());print(sum(1 for w,x in L if x[2]),sum(1 for w,x in L if x[2] and x[2]!=x[1]))
  open('list.txt','w').write('\n'.join(f"{i} {w} {x[1]}"+(f" {x[2]}" if x[2] and x[2]!=x[1] else '') for i,(w,x) in enumerate(L)))
