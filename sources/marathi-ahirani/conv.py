import pickle,collections,re,sys,json
sys.path.insert(0,'/root/w/smt')
from prep import *
F,L,R=pickle.load(open('/root/w/ahr/lex.pkl','rb'))
AF=collections.Counter()
for k in R: AF[k]=R[k]
VIR='्'
def con(c): return 'क'<=c<='ह' or c in 'ळऱ'
# ---- hand words
H={}
try:
  for l in open('/root/w/ahr/words.txt'):
    l=l.split('#')[0]
    for p in l.split(';'):
      if '=' in p:
        a,b=p.split('=');
        for x in a.split(','): H[x.strip()]=b.strip()
except FileNotFoundError: pass
# ---- suffix tables: marathi -> (class, ahirani)
CASE=[('पैकी','मातीन'),('च्यापैकी','नामातीन'),('च्यावतीने','नाकडतीन'),('वतीने','कडतीन'), # (marathi endings, ahirani ending) attached to oblique
('च्यासाठी','नाकरता'),('च्याकरिता','नाकरता'),('च्याकरता','नाकरता'),('च्याकडून','नाकडतीन'),('च्याकडे','नाकडे'),('च्याबरोबर','नासंगे'),('च्याविषयी','नाबद्दल'),('च्यामुळे','नामुये'),
('च्याविरुद्ध','नाविरुध्द'),('च्यापासून','नापाईन'),('च्यापुढे','नामोरे'),('च्यासमोर','नामोरे'),('च्याजवळ','नाजोडे'),('च्यावर','नावर'),('च्यावरून','नावरतीन'),('च्यामध्ये','नामा'),('च्यात','नामा'),
('च्यातून','नामातीन'),('च्यापर्यंत','नापावत'),('च्यापेक्षा','नापेक्षा'),('च्याद्वारे','नाद्वारा'),('च्याप्रमाणे','नाप्रमाणे'),('च्याशी','नासंगे'),('च्यामागे','नामांगे'),('च्याखाली','नाखाल'),
('च्यांनी','नासनी'),('च्यांना','नासले'),('च्यांचा','नासना'),('च्याने','नाघाई'),('च्याला','नाले'),('च्यास','नाले'),
('च्या','ना'),('चा','ना'),('ची','नी'),('चे','नं'),('ला','ले'),('स','ले'),('ना','ले'),('नी','नी'),('ने','नी'),
('साठी','करता'),('करिता','करता'),('करता','करता'),('करीता','करता'),('कडून','कडतीन'),('कडे','कडे'),('कडील','कडला'),('कडची','कडली'),('कडचा','कडला'),('बरोबर','संगे'),('सोबत','संगे'),('सह','संगे'),('सहित','संगे'),('विषयी','बद्दल'),('बद्दल','बद्दल'),('मुळे','मुये'),
('विरुद्ध','नाविरुध्द'),('विरूद्ध','नाविरुध्द'),('पासून','पाईन'),('पासूनचा','पाईनना'),('पुढे','नामोरे'),('समोर','नामोरे'),('समोरील','नामोरला'),('जवळ','नाजोडे'),('जवळील','नाजोडला'),('जवळचा','नाजोडला'),('जवळून','नाजोडतीन'),('पाशी','नाजोडे'),('शी','संगे'),
('वरून','वरतीन'),('वरुन','वरतीन'),('वरील','वरला'),('वरचा','वरला'),('वरची','वरली'),('वरचे','वरलं'),('वर','वर'),('मध्ये','मा'),('मध्येही','माबी'),('मधून','मातीन'),('मधील','मधला'),('मधले','मधला'),('मधला','मधला'),('मधली','मधली'),
('तून','मातीन'),('तील','मधला'),('तल्या','मधला'),('तला','मधला'),('तली','मधली'),('तले','मधलं'),('त','मा'),
('पर्यंत','पावत'),('पर्यंतचा','पावतना'),('पर्यंतची','पावतनी'),('पेक्षा','पेक्षा'),('हून','पेक्षा'),('द्वारे','घाई'),('प्रमाणे','प्रमाणे'),('नुसार','प्रमाणे'),('मागे','नामांगे'),('मागून','नामांगतीन'),('मागचा','नामांगला'),('खाली','नाखाल'),('खालची','नाखालनी'),('खालून','नाखालतीन'),
('भोवती','ना आजुबाजू'),('भोवतीच्या','ना आजुबाजूना'),('सभोवती','ना आजुबाजू'),('सभोवार','ना आजुबाजू'),('सारखा','नामायक'),('सारखी','नामायक'),('सारखे','नामायक'),('सारख्या','नामायक'),('शिवाय','शिवाय'),('वाचून','शिवाय'),('विना','शिवाय'),('मधे','मा'),('मार्फत','नाद्वारा'),('ऐवजी','नाऐवजी'),('नंतर','नंतर'),('पलीकडे','नापलीकडे'),('देखत','नादेखत'),('भर','भर'),('पुरता','पुरता'),('समवेत','संगे'),('संगती','नासंगे'),('शेजारी','नाशेजारी'),('शेजारील','नाशेजारना'),('जागी','ना जागावर'),('करवी','घाई'),('बाहेर','ना बाहेर'),('पुढील','नामोरला'),('विरुध्द','नाविरुध्द'),('संबंधी','नाबद्दल'),('बाबत','नाबाबत'),('पूर्वी','ना पहिले'),('प्रीत्यर्थ','करता'),('मधल्या','मधला'),('मागोमाग','नामांगोमांग'),('आधी','ना पहिले'),('इतका','इतला'),('इतके','इतलं'),('जवळच्या','नाजोडला'),('जवळचे','नाजोडलं'),('वरच्या','वरला')]
CASE.sort(key=lambda x:-len(x[0]))
VERB=[ # after stem
('ण्यासाठी','आकरता'),('ण्याकरिता','आकरता'),('ण्याकरता','आकरता'),('ण्यास','आले'),('ण्यासही','आलेबी'),('ायला','आले'),('ावयास','आले'),('ायचे','आनं'),('ण्याचा','आना'),('ण्याची','आनी'),('ण्याचे','आनं'),('ण्याच्या','आना'),('ण्याने','आघाई'),('ण्यात','आमा'),('ण्यापासून','आपाईन'),('ण्यापूर्वी','आनापहिले'),('ण्याआधी','आनापहिले'),('ण्यामुळे','आमुये'),('ण्याप्रमाणे','आप्रमाणे'),('ण्याविषयी','आबद्दल'),('ण्याबद्दल','आबद्दल'),
('णारा','णारा'),('णारी','णारी'),('णारे','णारा'),('णार','णार'),('णाऱ्या','णारा'),('णाऱ्याला','णाराले'),('णाऱ्यास','णाराले'),('णाऱ्याने','णारानी'),('णाऱ्याचा','णाराना'),('णाऱ्याची','णारानी'),('णाऱ्याचे','णारानं'),('णाऱ्याच्या','णाराना'),('णाऱ्यांना','णारासले'),('णाऱ्यांस','णारासले'),('णाऱ्यांनी','णारासनी'),('णाऱ्यांचा','णारासना'),('णाऱ्यांची','णारासनी'),('णाऱ्यांचे','णारासनं'),('णाऱ्यांच्या','णारासना'),('णाऱ्यांनो','णारासवन'),('णाऱ्यावर','णारावर'),('णाऱ्यांवर','णारासवर'),
('लेल्यांना','ेलसले'),('लेल्यांनी','ेलसनी'),('लेल्यांच्या','ेलसना'),('लेल्यांचा','ेलसना'),('लेल्यांची','ेलसनी'),('लेल्यांचे','ेलसनं'),('लेल्यास','ेलले'),('लेला','ेल'),('लेली','ेल'),('लेले','ेल'),('लेल्या','ेल'),('लेल्याला','ेलले'),
('लेलो','ेल'),
('ल्यामुळे','ामुये'),('ल्यावर','ावर'),('ल्यानंतर','ानंतर'),('ल्याप्रमाणे','ाप्रमाणे'),('ल्याशिवाय','ाशिवाय'),('ल्यास','ावर'),('ल्याने','ामुये'),('ल्याबद्दल','ाबद्दल'),('ल्याबरोबर','ाबरोबर'),
('तो','स'),('ते','स'),('ती','स'),('तात','तस'),('तोस','स'),('तेस','स'),('तेस','स'),('ता','तस'),('तोच','सच'),('तील','तीन'),('तीलच','तीनच'),
('ईल','ी'),('ेल','ी'),('ील','ी'),('ीत','त'),('ेनात','ेत नही'),('ेना','े ना'),('ल्याचा','ाना'),('ल्याची','ानी'),('ल्याचे','ानं'),('ल्याच्या','ाना'),('ीन','सू'),('ेन','सू'),('शील','शी'),('ाल','शात'),('ू','ू'),('ून','ीसन'),('ुन','ीसन'),('त','त'),('ताना','तांना'),('तांना','तांना'),('तच','तच'),('ताच','ताच'),
('णे','णं'),('ावे','ानं'),('ावा','ाना'),('ावी','ानी'),('ाव्या','ान्या'),('ावेत','ानात'),('ावीत','ानात'),('ावेस','ानं'),('ो','ो'),('ोत','ोत'),('ा','ा'),('ू नका','ू नका')]
PT={'ला':('ना','ा'),'ली':('नी','ी'),'ले':('नात','ं'),'ल्या':('न्यात','्यात'),'लो':('नू','ा'),'लास':('ना','ा'),'लीस':('नी','ी'),'लेस':('नात','ं'),'लात':('नात','ात'),'लीत':('नात','्यात'),'ल्यात':('न्यात','्यात'),'लीत':('न्यात','्यात')}
MAT={'ा':1,'ि':1,'ी':1,'ु':1,'ू':1,'े':1,'ै':1,'ो':1,'ौ':1,'ं':1,'्':1}
def join(st,suf):
  if suf.startswith('आ'):
    if st and con(st[-1]): return st+'ा'+suf[1:]
    return st+'वा'+suf[1:]
  if suf and suf[0] in 'ािीुूेो' :
    if st and con(st[-1]): return st+suf
    ind={'ा':'वा','ि':'यि','ी':'ई','ु':'उ','ू':'ऊ','े':'ये','ो':'वो'}
    return st+ind[suf[0]]+suf[1:]
  if suf.startswith('ं') and st and not con(st[-1]): return st+'यं'
  if suf.startswith('्') and not con(st[-1]): return st+suf[1:]
  return st+suf
# ---- verb stems known in Marathi: those with several endings
VS=collections.Counter();vend=['ण्यास','ण्यासाठी','तात','तील','ून','तो','ावे','ावा','णार','णारा','णारे','लेला','लेले','लेल्या','ील','ईल','ेल','णे','ता','ावी','ले','ला','ली']
AL=set(F)|set(L)
_c=collections.defaultdict(set)
for w in AL:
  for e in vend:
    if w.endswith(e) and len(w)>len(e): _c[w[:-len(e)]].add(e)
VS={s for s,e in _c.items() if len(e)>=4 and len(e&{'ण्यास','तात','तील','ून','तो','णार','णारे','णारा','णे'})>=2 and not s.endswith('्')}
PAST=lambda s:s # stem for past tense
def vsplit(w):
  """yield (stem, marathi ending) for a verb form"""
  out=[]
  for m in list(PT)+[v[0] for v in VERB]:
    if w.endswith(m) and len(w)>len(m):
      s=w[:-len(m)]
      c=[s]
      if m in PT or m.startswith('ले') or m.startswith('ल्या'):
        if s.endswith('ि') or s.endswith('व') or s.endswith('त'): pass
        if s[-1:]=='ि': c=[s[:-1],s]          # मागितला -> no; लिहिला
        if s.endswith('वि'):
          out.append((len(m),s[:-1],m)); continue
        if s.endswith('ित'): c=[s[:-2],s]     # सांगितले
        if s[-1:]=='ा': c=[s,s[:-1]+'']
      if m in('ईल','ेल','ील'): pass
      for x in c:
        if x in VS: out.append((len(m),x,m)); break
  out.sort(key=lambda z:-z[0]); return [(s,m) for _,s,m in out]
VD=dict(VERB)
VSET={x+'ता' for x in VS}
# ---- learn verb stems
SV=collections.defaultdict(collections.Counter);TR=collections.defaultdict(collections.Counter)
AH={'आले':['ाले'],'आकरता':['ाकरता']}
def ends(cls,m):
  if m in PT: return [PT[m][0],PT[m][1],'ेल']
  x=VD[m]
  if x.startswith('आ'): x='ा'+x[1:]
  r=[x]
  if x=='ीसन': r+=['ीसनी','ीसनं','ीन']
  if x=='सू': r+=['सु']
  if x=='ू':r+=['ु']
  if x=='णारा':r+=['नारा']
  return r
def norm(s): return s
for w,c in L.items():
  if w in H: continue
  for s,m in vsplit(w)[:1]:
    for a,k in c.items():
      for e in ends(0,m):
        if a.endswith(e) and len(a)>len(e):
          b=a[:-len(e)]
          if b.endswith('ा') and e.startswith('ाल'): continue
          SV[s][b]+=k
          if m in PT: TR[s]['i' if e==PT[m][0] else 't']+=k if e!='ेल' else 0
          break
def vstem(s):
  if '@'+s in H: return H['@'+s]
  c=SV.get(s)
  if c:
    b,k=c.most_common(1)[0]
    if (k>=2 and k/sum(c.values())>=.3) and (b[0]==s[0] or k>=4): return b
  return s[:-1] if s.endswith('ि') and len(s)>3 else s
def intr(s):
  if '%'+s in H: return H['%'+s]=='i'
  c=TR.get(s)
  if c and c['i']+c['t']>=3: return c['i']>c['t']
  return False
def verb(w):
  for s,m in vsplit(w)[:1]:
    b=vstem(s)
    if m in PT:
      if not intr(s): return join(b,PT[m][1])
      if m=='ले': return join(b,'नं')+'|'+join(b,'नात')
      if m=='लो': return join(b,'नु')+'|'+join(b,'नुत')
      return join(b,PT[m][0])
    e=VD[m]
    if m=='त' : e='त'
    return join(b,e)
# ---- nouns
def bare(ob):
  """oblique singular -> bare Marathi form"""
  c=[ob]
  if ob.endswith('ा'): c.append(ob[:-1])
  if ob.endswith('्या'): c+=[ob[:-3]+'ा',ob[:-3]+'ी',ob[:-3]+'े',ob[:-3]]
  if ob.endswith('ऱ्या'): c+=[ob[:-4]+'रा',ob[:-4]+'री',ob[:-4]+'रे']
  if ob.endswith('े'): c+=[ob[:-1],ob[:-1]+'ा']
  if ob.endswith('ी'): c+=[ob[:-1]]
  if ob.endswith('ि'): c+=[ob[:-1]+'ी']
  if ob.endswith('ु') : c+=[ob[:-1]+'ू']
  if ob.endswith('ू'): c+=[ob[:-1]+'ु']
  b=[(F.get(x,0)+sum(L[x].values() if x in L else [0]),-i,x) for i,x in enumerate(c)]
  m=max(b)
  if m[0]>0 and m[2]!=ob and (m[0]>=1): return m[2],m[0]
  if m[0]>0: return m[2],m[0]
  if len(ob)>3 and ob.endswith('ा') and not ob.endswith('्या'): return ob[:-1],0
  return ob,0
SN=collections.defaultdict(collections.Counter)
SEEN=lambda b:b in L and sum(L[b].values())>1
def nsplit(w):
  for m,a in CASE:
    if w.endswith(m) and len(w)-len(m)>=2:
      o=w[:-len(m)]
      if o[-1]==VIR: continue
      if m in('त','स','ना','नी','ला','शी','भर','चे','ची','चा','तील','ने','वर','तून') and con(o[-1]) and m not in('चा','ची','चे','भर','ला'): 
        continue
      pl=o.endswith('ं')
      if m in('ना','नी') and not pl: continue
      if m=='शी' and o[-1] in 'ेि': continue
      ob=o[:-1] if pl else o
      if not ob: continue
      b,k=bare(ob)
      if m in('त','स') and (k<2 or ob[-1] in 'िु' or (F.get(b,0)==0 and not SEEN(b))): continue
      if k==0 and m in('ला','भर','ने','शी','ना'):
        if not(ob[-1] in 'ाेीिूु' and len(ob)>=3): continue
      return b,m,a,pl,k
for w,c in L.items():
  if w in H: continue
  n=nsplit(w)
  if n and not vsplit(w):
    b,m,a,pl,k=n
    for y,q in c.items():
      for e in ([ 's'+a] if pl else [a]):
        e='स'+a if pl else a
        for e2 in {e,e.replace('मा','मां'),e.replace('नामोरे','मोरे'),e.replace('नं','ना'),e.replace('नाजोडे','जोडे')}:
          if y.endswith(e2) and len(y)>len(e2): SN[b][y[:-len(e2)]]+=q;break
        else: continue
        break
def ph(s):
  s=s.replace('विश्वास','ईश्वास') if s.startswith('विश्वास') else s
  return s
def nstem(b):
  if '~'+b in H: return H['~'+b]
  if b in H and ' ' not in H[b]: return H[b]
  c=collections.Counter(SN.get(b,{}))
  for y,q in L.get(b,{}).items(): c[y]+=q
  if c:
    y,q=c.most_common(1)[0]
    if q>=2 and q/sum(c.values())>=.3 and (y[0]==b[0] or q>=5): return y
  return ph(b)
def anim(b): return b in NM or sum(F.get(b+x,0)+(sum(L[b+x].values()) if b+x in L else 0) for x in ('ाला','ास','ला','स'))>=2
INAN=set('हात शब्द ओठ डोळे डोळा कृत्ये कृत्य पाप पापे वचन वचने बाण दगड तलवारी तलवार दोरी साखळी साखळ्या मूर्ती भेट पाय कान दात धोंडे वस्त्रे भाले भाला काठी काठ्या नख डाग रत्न रत्ने फळ फुले'.split())
def noun(w):
  n=nsplit(w)
  if not n: return
  b,m,a,pl,k=n
  s=nstem(b)
  if a.startswith('ना') and m not in('च्या','चा') and not pl and a!='ना': pass
  if m=='ने' and not anim(b): a='घाई'
  if m=='नी' and b in INAN: a='घाई'
  if pl: s=re.sub('े$','',s) if s in('लोके',) else s; s+='स'
  return s+a
NM=set()
for _v in load(SRC['MRI']).values():
  _w=re.findall('[\u0900-\u0963]+',_v)
  for a,b in zip(_w,_w[1:]):
    if a in('पुत्र','राजा','मुलगा','भाऊ','संदेष्टा','याजक') and b not in H: NM.add(b)
    if b in('याने','राजा','ह्याने','राजाने'): NM.add(a)
  for a,b in zip(_w,_w[2:]):
    if b in('मुलगा','पुत्र') and a.endswith('चा'):NM.add(bare(a[:-2])[0])
NM-=set('आणि व हा तो एक त्या माझा तुझा त्याचा देश'.split())
MISS=collections.Counter();HOW={}
def lexi(w,mn=2,sh=.34):
  c=L.get(w)
  if not c: return
  t=sum(c.values());y,q=c.most_common(1)[0]
  if y in PUN: return
  # one spelling group: add shares of candidates equal but for vowel length/nasal
  g=collections.Counter()
  for a,k in c.items(): g[key(a)]+=k
  if key(y)[:1]!=key(w)[:1] and not(q>=3 and g[key(y)]/t>=.5): return
  if q>=mn and g[key(y)]/t>=sh: return y
PUN=set('.,;:!?“”‘’"\'()|।')
def key(a):
  for x,y in (('ी','ि'),('ू','ु'),('ं',''),('ँ',''),('ऱ्ह','र्ह'),('ई','इ'),('ऊ','उ'),('न','ण'),('ळ','य'),('स्त्र','स्र'),('राह','र्ह')): a=a.replace(x,y)
  return a
def shape(w,y):
  """does the learned word carry the ending the rules expect?"""
  r=None
  v=vsplit(w)
  if v:
    s,m=v[0]
    return any(key(y).endswith(key(e)) for e in ends(0,m)) 
  n=nsplit(w)
  if n:
    a=n[2]; 
    if n[1]=='ने' or n[1]=='नी': return any(y.endswith(e) for e in('नी','घाई','तीन','मा','ने','नीच'))
    return key(y).endswith(key(a)) or key(y).endswith(key(a.replace('ना',''))) or (n[1]=='चे' and y.endswith('ना'))
  return True
def word(w):
  if w in H: HOW[w]='h';return H[w]
  y=lexi(w)
  if y and (shape(w,y) or (L[w][y]>=12)): HOW[w]='l';return y
  if y:
    for a,k in L[w].most_common(4):
      if k>=2 and shape(w,a): HOW[w]='l2';return a
  for e,r in (('ही','बी'),('च','च'),('सुद्धा','बी')):
    if w.endswith(e) and len(w)>len(e)+1 and w[:-len(e)] in AL and (F.get(w[:-len(e)],0)+sum(L.get(w[:-len(e)],{}).values()))>1:
      HOW[w]='e';return '|'.join(q+r for q in word(w[:-len(e)]).split('|'))
  v=verb(w)
  if v: HOW[w]='v';return v
  n=noun(w)
  if n: HOW[w]='n';return n
  for m in('तात','तील','तोस','णारा','णाऱ्या','णारे','लेल्या','लेले','लेला','लेली'):
    if w.endswith(m) and len(w)-len(m)>=2 and w[-len(m)-1]!=VIR:
      b=w[:-len(m)];b=b[:-1] if b.endswith('ि') else b
      HOW[w]='f';return join(b,VD[m])
  if w.endswith('ांनो'): HOW[w]='n';return nstem(bare(w[:-3])[0])+'सवन'
  if y: HOW[w]='l3'; return y
  HOW[w]='-';MISS[w]+=1;return nstem(w)
CHE=collections.defaultdict(lambda:[0,0])
for a,b,f,r in zip(*(open('/root/w/smt/m-ahr/'+x) for x in 'stfr')):
  a,b=a.split(),b.split()
  for x in set(f.split())&set(r.split()):
    i,j=map(int,x.split('-'))
    if i+1<len(a) and a[i].endswith('चे') and b[j][-2:] in('नं','ना'): CHE[a[i+1]][b[j].endswith('ना')]+=1
def che(n):
  z=CHE.get(n,(0,0))
  if sum(z)>=2: return 'ना' if z[1]>z[0] else 'नं'
  return 'ना' if n.endswith('े') or n in PLS else 'नं'
C={}
W=re.compile('[\u0900-\u0963\u0970-\u097f\u200c\u200d]+')
def pre(t):
  t=re.sub('(?<=[\u0900-\u0963]):(?=[\u0900-\u0963])','ः',t.replace('स्वत:','स्वतः'));t=re.sub('(?<!स्वत)(?<!अंत)(?<!दु)(?<!नि)(?<!पुन)ः(?![\u0900-\u0963])',':',t);t=t.replace('र्‍','ऱ्').replace('\u200d','').replace('\u200c','')
  return t
CONT={'आहे':'राहिना शे','आहेत':'राहिनात शेतस','आहेस':'राहिना शे','आहात':'राहिनात शेतस','आहोत':'राहिनुत शेतस','होता':'राहिंता','होती':'राहिंती','होते':'राहिंतं|राहिंतात','होत्या':'राहिंत्यात','होतो':'राहिंतु|राहिंतुत','होतास':'राहिंता','असे':'राहे','असत':'राहेत'}
KI={'जा':'जाई','ये':'ई','दे':'दि','घे':'लि','पी':'पी','पि':'पी','हो':'व्हई','खा':'खाई','ने':'लई जाई','राह':'राही','रह':'राही'}
CR=re.compile('([\u0900-\u0963]+?)(ी?)त ('+'|'.join(sorted(CONT,key=len,reverse=True))+')(?![\u0900-\u0963])')
def cont(m):
  s=m.group(1)
  if s not in VS and s not in KI: return m.group(0)
  k=KI.get(s) or join(vstem(s),'ी')
  return '\x01'+k+' '+CONT[m.group(3)]+'\x02'
PLS=set('ते लोक लोके सर्व सगळे दोघे त्या स्त्रिया माणसे राजे पुत्र मुले याजक लेवी सेवक शिष्य सैनिक शत्रू दोन तीन चार पाच सहा सात आठ नऊ दहा बारा वीस तीस चाळीस पन्नास शंभर हजार आम्ही तुम्ही दिवस पुरुष भाऊ संदेष्टे अनेक पुष्कळ बरेच काहीजण जे नगरे वंशज रथ घोडे डोळे पाय हात'.split())
SGS=set('हे असे काय वचन नगर राज्य काम मंदिर सैन्य पाणी रक्त हृदय मन डोके तोंड मूल घर कोणी एक तसे सर्वकाही नाव भय कोण गोष्ट'.split())
def resolve(src,out):
  if '|' not in out: return out
  w=set(W.findall(src))
  pl=bool(w&PLS) or bool(re.search('(हेत|तात|तील|होत)(?![\u0900-\u0963])',src))
  if not pl and any(x.endswith(('ेल्या','ले')) for x in w) and not w&SGS and re.search('[\u0900-\u0963]े [\u0900-\u0963]*(ले)( |$)',src): pl=True
  if 'मी' in w and 'आम्ही' not in w: pl=False
  if 'आम्ही' in w: pl=True
  return re.sub('([\u0900-\u0963]+)\\|([\u0900-\u0963]+)',lambda m:m.group(2 if pl else 1),out)
def text(t):
  t=pre(t)
  return re.sub(' +',' ',''.join(p if i%2 else resolve(p,text1(p)) for i,p in enumerate(re.split('([.,;:!?“”‘’"()—]+)',t))))
def text1(t):
  t=CR.sub(cont,t)
  P=PH
  t=''.join(p if i%2 else PHR.sub(lambda m:P[m.group(0)],p) for i,p in enumerate(re.split('(\x01[^\x02]*\x02)',t))) if P else t
  def f(m):
    w=m.group(0)
    if w.endswith('चे') and len(w)>3:
      y=C.setdefault(w,word(w))
      if y.endswith('नं'):
        n=W.search(m.string,m.end());return y[:-2]+(che(n.group(0)) if n else 'नं')
    if w not in C: C[w]=word(w)
    if w=='करता' and 'तुम्ही' in t: return 'करतस'
    if w.endswith('ता') and m.string[:m.start()].endswith(' न ') and w in VSET: return join(vstem(w[:-2]),'ता')
    if w=='ते' and (re.search('(एक|दोन|तीन|चार|पाच|सहा|सात|आठ|नऊ|दहा|वीस|तीस|चाळीस|पन्नास|साठ|शंभर|पासून|पर्यंत) $',m.string[:m.start()]) ): return 'ते'
    if w=='ते' and re.search('(हेत|तात|तील|ले|सत|होते|त)(?![\u0900-\u0963])',t): return 'त्या'
    return C[w]
  # protected pieces are written between \x01 \x02
  out=[]
  for i,p in enumerate(re.split('[\x01\x02]',t)):
    out.append(W.sub(f,p) if i%2==0 else p)
  t=''.join(out)
  return post(t)
PH={k[1:]:'\x01'+v+'\x02' for k,v in H.items() if k.startswith('=')}
for k in list(H):
  if ' ' in k: PH[k]='\x01'+H[k]+'\x02'
PHR=re.compile('(?<![\u0900-\u0963])(?:'+'|'.join(map(re.escape,sorted(PH,key=len,reverse=True)))+')(?![\u0900-\u0963])') if PH else None
def post(t):
  t=re.sub('(मना|तुना|त्याना|तिना|आमना|तुमना|त्यासना|याना|यासना|ज्याना|ज्यासना|कोणना|आपला)ना(?=जोडे|मायक|विरुध्द|मोरे|मांगे|खाल| आजु|द्वारा)','\\1',t)
  return t
if __name__=='__main__':
  import random
  S=load(SRC['MRI']);T=load(TGT['ahr'])
  if sys.argv[1]=='show':
    ks=[k for k in S if k[0] not in {q[0] for q in T}] if sys.argv[2]=='new' else [k for k in T if held(k) and k in S]
    random.seed(int(sys.argv[3]));
    for k in random.sample(ks,int(sys.argv[4])):
      print(k,'\n M',S[k],'\n A',text(S[k]),*(('\n P',T[k]) if k in T else ()))
  if sys.argv[1]=='test':
    ks=[k for k in T if held(k) and k in S]
    def sc(f):
      a=n=0
      for k in ks:
        x,y=collections.Counter(map(key,tok(f(S[k])))),collections.Counter(map(key,tok(T[k])))
        a+=2*sum((x&y).values());n+=sum(x.values())+sum(y.values())
      return a/n
    print(len(ks),'marathi as is',round(sc(lambda t:t),3),'converted',round(sc(text),3))
  if sys.argv[1]=='how':
    q=collections.Counter()
    for w,k in F.items():
      if W.fullmatch(w): word(w);q[HOW[w]]+=k
    print({a:round(b/sum(q.values()),3) for a,b in q.items()})
    n=0;sel=sys.argv[2].split(',');lo,hi=int(sys.argv[3]),int(sys.argv[4])
    for w,k in F.most_common():
      if HOW.get(w) in sel:
        n+=1
        if lo<=n<hi: print(w,k,word(w),end=' | ')
