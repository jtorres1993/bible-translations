import json,re,unicodedata,collections,sys
H='/root/w/ctg/'
N=lambda s:unicodedata.normalize('NFC',s)
F=json.load(open(H+'freq.json'))
D={}
V={} # nonfinite/finite ambiguous
def put(k,v):D.setdefault(k,v)
for l in open(H+'words.txt'):
  for x in N(l.strip()).split('|'):
    if ' ' in x:
      a,b=x.split(' ',1);D[a]=b
vow='ািীুূেৈোৌ'
def ep(r): # epenthetic i before last consonant : গর→গইর
  m=re.match('^(.*?)([ক-হড়ঢ়য়ৎ]়?(?:্[ক-হ])*)$',r)
  if not m or not m[1]:return r
  if m[1][-1] in 'িুইউ':return r
  return m[1]+'ই'+m[2]
def verb(forms,c):
  lo=forms[0];hi=forms[0];o=forms[-1]
  e=ep(c)
  if c=='বঅ':e='বই';past='বইয়'
  P=e+'গ' if c.endswith('র') else e+'্য'
  if c=='বঅ':P='বইস্য'
  p=P[:-0] if 0 else P
  T={}
  hs={re.sub('া(?=[^া]*$)','ে',r) for r in forms if re.search('া(ঁ)?[ক-হড়ঢ়]',r)}|{re.sub('াঁ','েঁ',r) for r in forms if 'াঁ' in r}|({'এ'+r[1:] for r in forms if r[0]=='আ'})
  for r in hs:
    for a,z in(('ছি','ি'),('ছ','ো'),('ছে','ে'),('ছেন','ে'),('ছিল','িল'),('ছিলেন','িল'),('ছিলাম','িলাম'),('ছিলে','িলা')):put(r+'ে'+a,P+z)
    put(r+'ে',c+'ি');put(r+'ো',P+'ো')
  for r in set(forms):
    T.update({r+'ি':c+'ি',r:c,r+'ো':c+'ো',r+'েন':c+'ে',r+'ছি':c+'ির',r+'ছ':c+'র',r+'ছে':c+'ের',r+'ছেন':c+'ের',
    r+'েছি':P+'ি',r+'েছ':P+'ো',r+'েছে':P+'ে',r+'েছেন':P+'ে',r+'েছিল':P+'িল',r+'েছিলেন':P+'িল',r+'েছিলাম':P+'িলাম',r+'েছিলে':P+'িলা',
    r+'ল':e+'লো',r+'লো':e+'লো',r+'লেন':e+'লো',r+'লাম':e+'লাম',r+'লে':e+'লে',r+'ত':e+'তো',r+'তো':e+'তো',r+'তেন':e+'তো',r+'তাম':e+'তাম',r+'তে':e+'তে',
    r+'ছিল':e+'তে আছিল',r+'ছিলেন':e+'তে আছিল',r+'ছিলাম':e+'তে আছিলাম',r+'বে':c+'িবো',r+'বেন':c+'িবো',r+'ব':(P+'ুম'),r+'বো':(P+'ুম'),
    r+'ুক':c+'ক',r+'ুন':c+'ন',r+'া':c+'ন',r+'ার':c+'িবার',r+'বার':c+'িবার',r+'িনি':'ন '+c+'ি',r+'েনি':'ন '+c+'ে',r+'েননি':'ন '+c+'ে',r+'বেই':c+'িবোই',r+'লেও':e+'লেও',r+'তেও':e+'তেও',r+'তেই':e+'তেই'})
    V[r+'ে']=(c+'ে',c+'ি')
  for k,v in T.items():put(k,v)
def averb(r,c):
  st=r[:-1]
  pre='';b=c
  if ' ' in c:pre,b=c.rsplit(' ',1);pre+=' '
  if b=='মার':
    P='মাইরগ';e='মাইর';T=dict(i='মারি',e='মারে');fu='মাইরগুম';fut='মারিবো';past='মাইর';imp='মার'
  else:
    P=b+'ইয়';past=b+'ই';fu=b+'ইয়ুম';fut=b+'ইবো'
  s=[('ই','ই'),('য়','য়'),('ন','ন'),('ও','ও'),('চ্ছি','ইর'),('চ্ছে','র'),('চ্ছেন','র')]
  g=lambda k,v:put(k,pre+v)
  if b!='মার':
    for a,z in s:g(r+a,b+z)
    g(r+'বার',b+'ইবার');g(r+'নোর',b+'ইবার');g(r+'নো',b+'ন')
  for a,z in(('ল','লো'),('লো','লো'),('লেন','লো'),('লাম','লাম'),('লে','লে'),('তে','তে'),('ত','তো'),('তেন','তো')):g(r+a,past+z)
  g(r+'বে',fut);g(r+'বেন',fut);g(r+'ব',fu);g(r+'বো',fu)
  nf=st
  for x in {st,re.sub('ে([^ে]*)$',r'ি\1',st),re.sub('ো([^ো]*)$',r'ু\1',st)}:
    g(x+'িয়ে',b+('ই' if b!='মার' else 'ি'));
    for a,z in(('ছে','ে'),('ছেন','ে'),('ছি','ি'),('ছ','ো'),('ছিল','িল'),('ছিলেন','িল'),('ছিলাম','িলাম')):g(x+'িয়ে'+a,P+z)
for l in open(H+'aroots.txt'):
  for x in N(l.strip()).split('|'):
    a,b=x.split(' ',1);
    if a.endswith('া'):averb(a,b)
for l in open(H+'roots.txt'):
  for x in N(l.strip()).split('|'):
    a,b=x.split(' ');verb(a.split(','),b)
NAT=set()
def names():
  return set()
LEX={}
PN=N('(পলেষ্ট|পিতর|পৌল|পারস|পেরস|পীলাত|পিলাত|পেলগ|পারণ|পতীফর|পোটীফর|পোটী|পদ্দন|পিস্গা|পশহূর|পশ্হূর|পূট|পূল|পেকহ|পমফুল|পাম্ফু|পন্ত|পাফ|পাতারা|পনূয়েল|পনুয়েল|পিনহস|পীনহস|পিয়োর|পেরিৎসীয়|পরিষীয়|পার্থীয়|পর্গ|পর্গাম|পত্ম|পাতাল|পুবলিয়|পুটী|পারোশ|পহৎ|পলটি|পেলেথ|পরোশ|পেথা|পীথোম|পোরা|পেনিন্না|পাস্কা|পীশোন|পীলদ)')
exec(open(H+'lex.py').read()) if __import__('os').path.exists(H+'lex.py') else None
def ph(w): # native sound shifts
  if w in LEX:return LEX[w]
  if w in KEEP or re.match(PN,w):return w
  if re.match('প[^্]',w):w='ফ'+w[1:]
  elif w.startswith('প্র'):w='ফ্র'+w[3:] if 0 else w
  w=w.replace('ড়','র').replace('ড়','র').replace('ঢ়','র').replace('ঢ়','র')
  return w
NM=json.load(open(H+'names.json')) if __import__('os').path.exists(H+'names.json') else []
KEEP=set(NM)
SUF=[('েদেরকে','অলরে'),('দেরকে','অলরে'),('েদের','অলর'),('দের','অলর'),('গুলোর','গুনর'),('গুলির','গুনর'),('গুলোকে','গুনরে'),('গুলিকে','গুনরে'),('গুলোতে','গুনত'),('গুলিতে','গুনত'),('গুলো','গুন'),('গুলি','গুন'),('য়েরা','অল'),('েরা','অল'),('রা','অল'),('টিকে','ইবারে'),('টির','ইবার'),('টাকে','ইবারে'),('টি','ইবা'),('টা','ইবা'),('য়ের','র'),('ের','অর'),('র','র'),('কেও','রেও'),('কে','রে'),('েতে','ত'),('তে','ত'),('য়','ত'),('ে','অত')]
base=lambda s:s in LEX or s in KEEP or s in D or F.get(s,0)>=1
def noun(w):
  if w.endswith('নি') and len(w)>3 and w[:-2] in D:return 'ন '+D[w[:-2]]
  if w in LEX or w in KEEP:return ph(w)
  for x,y in(('ই','ই'),('ও','ও')):
    if w.endswith(x) and len(w)>3 and (w[:-1] in D or F.get(w[:-1],0)>F.get(w,0)*2) and w[-2] not in 'ািুেো':return word(w[:-1])+x
  if w.endswith(N('য়ের')) and (F.get(w[:-2],0)>1 or w[:-2] in D):return ph(w[:-2])+'র' if w[:-2] not in D else D[w[:-2]]+'র'
  if w.endswith(N('য়েরা')) and F.get(w[:-3],0)>1:return ph(w[:-3])+'অল'
  for a,b in SUF:
    if w.endswith(a) and len(w)-len(a)>=2:
      s=w[:-len(a)]
      if a=='র' and s[-1] not in vow+'ঁঃইউয়':continue
      if a=='য়' and s[-1]!='া':continue
      if a=='ে' and s[-1] in vow:continue
      ok=base(s) or (a!='ে' and base(s+'ের')) or (a=='ে' and base(s+'ের')) 
      if a in('রা','র','টা','টি','কে','তে','য়') and not base(s):continue
      if not ok:continue
      n=ph(s) if s not in D else (D[s] if ' ' not in D[s] else ph(s))
      if n.endswith('্'):continue
      if b[0]=='অ' and b in('অর','অত') and n[-1] in vow+'ইউয়':b=b[1:]
      elif b in('অর','অত') :b=b[1:]
      return n+b
  return ph(w)
C={}
def word(w):
  if w not in C:
    C[w]=D[w] if w in D else noun(w)
  return C[w]
NP='[।,;:?!”’—\\-]'
W=re.compile('[\u0980-\u09e5\u09f0-\u09ff]+')
FIN=set('এবং ও আর কিন্তু না যে কারণ তবে তাই যদি যেন তখন যারা নি অথবা কিংবা কি'.split())
PRO=set('তাকে তাঁকে তার তাঁর তাদের তাদেরকে আমি তাঁরা সেই তারা সে তিনি'.split());REL=set('যে যারা যিনি যা যাঁরা কেউ যদি যখন'.split())
# noun + করা said with one verb: প্রবেশ করলেন -> ঢুকলেন
_en='করলেন করেছিলেন করেছিল করেছেন করেছে করেছি করেছ করছিলেন করছিল করছেন করছে করছি করতেন করতে করত করবেন করবে করব করবো করলে করলাম করল করুন করুক করার করা করেন করে করি করো কর'.split()
_kha=dict(zip(_en,'খেলেন খেয়েছিলেন খেয়েছিল খেয়েছেন খেয়েছে খেয়েছি খেয়েছ খাচ্ছিলেন খাচ্ছিল খাচ্ছেন খাচ্ছে খাচ্ছি খেতেন খেতে খেত খাবেন খাবে খাব খাব খেলে খেলাম খেল খান খাক খাওয়ার খাওয়া খান খেয়ে খাই খাও খাও'.split()))
_ni=dict(zip(_en,'নিলেন নিয়েছিলেন নিয়েছিল নিয়েছেন নিয়েছে নিয়েছি নিয়েছ নিচ্ছিলেন নিচ্ছিল নিচ্ছেন নিচ্ছে নিচ্ছি নিতেন নিতে নিত নেবেন নেবে নেব নেব নিলে নিলাম নিল নিন নিক নেওয়ার নেওয়া নেন নিয়ে নিই নাও নাও'.split()))
_de={k:'দ'+v[1:] for k,v in _ni.items()}
def _a(st,imp):
  z='ালেন িয়েছিলেন িয়েছিল িয়েছেন িয়েছে িয়েছি িয়েছ াচ্ছিলেন াচ্ছিল াচ্ছেন াচ্ছে াচ্ছি াতেন াতে াত াবেন াবে াব াব ালে ালাম াল ান াক ানোর ানো ান িয়ে াই াও াও'.split()
  return dict(zip(_en,[st+x for x in z]))
CV=[(N(a),b) for a,b in (('জন্মগ্রহণ',('জন্ম ',_ni)),('আহ্বান','ডাক'),('প্রবেশ','ঢুক'),('ত্যাগ','ছাড়'),('শয়ন','ফুত'),('আরোহণ','উঠ'),('শ্রবণ','শুন'),('আনয়ন','আন'),('ভোজন',_kha),('আহার',_kha),('পান',_kha),('গ্রহণ',_ni),('বহন',_ni),('প্রসব',('জন্ম ',_de)),('প্রদান',_de),('রক্ষা',_a('বাঁচ','')),('প্রাপ্ত',None)) if b]
_cr=re.compile('(?<![\u0980-\u09ff])('+'|'.join(a for a,_ in CV)+') ('+'|'.join(sorted(map(N,_en),key=len,reverse=True))+')(?![\u0980-\u09ff])')
_cd=dict(CV)
def cvb(m):
  b=_cd[m[1]];pre=''
  if isinstance(b,tuple):pre,b=b
  return pre+(b[m[2]] if isinstance(b,dict) else b+m[2][2:] if len(m[2])>2 else b)
PHR=[(N(a),b) for a,b in (x.split('=') for x in open(H+'phrases.txt').read().strip().split('\n'))]
PRN=N('(ইতারার|আঁরার|তোঁয়ারার|অনারার)')
def conv(t):
  s=conv0(t)
  for i,(a,b) in enumerate(PHR):s=s.replace(chr(0xe000+i),b)
  s=re.sub(PRN+' বলি(?![\u0980-\u09ff])',r'\1ে কই',s)
  s=re.sub('আঁই (তোঁয়ারে|অনরে|ইতেরে) বলি(?![\u0980-\u09ff])',r'আঁই \1 কই',s)
  s=re.sub(N(PRN+' (?=(?:ন |আর |হাছা |হাছা হাছা |ইয়ান |হিয়ান |এই হতা )?(?:কইলো|কইয়|কইর|কইবো|কইলাম|কইতে|কয়|কও|ক[ ,।]|দিলো|দিয়ে|দিবো|দিতে|দের|দিয়ুম|ফাডা|ফুচ|জোয়াব|শিক্ষা|হুকুম|দেখা|উনা|ডাকি|ডাইক|লই যাই|লই আ))'),r'\1ে ',s).replace('রে ে','রে')
  for a,b in (('লই লই','লই'),('হাছে তুন','হাছ তুন'),('ভিতরে তুন','ভিতর তুন'),('উয়রে তুন','উয়র তুন')):s=re.sub(N('(?<![\u0980-\u09ff])'+a+'(?![\u0980-\u09ff])'),N(b),s)
  return s
def conv0(t):
  t=N(t).replace('৷','।')
  t=N(_cr.sub(cvb,t))
  t=re.sub(N('(?<![\u0980-\u09ff])(এ|সে) (?=(সব|সমস্ত|সকল|কথা|জায়গা|স্থান|দেশ|দিন|সময়|বিষয়|লোক|মানুষ|ব্যক্তি|ঘর|কাজ|জন্য|কারণ|যুগ|রাত|বছর|গাছ|পাপ|নগর|শহর|প্রকার|পথ|ভাবে|দিকে))'),lambda m:'এই ' if m[1]=='এ' else 'সেই ',t)
  for i,(a,b) in enumerate(PHR):t=re.sub('(?<![\u0980-\u09ff])'+a+'(?![\u0980-\u09ff])',chr(0xe000+i),t)
  t=re.sub('(\\S) নি(?=[ ।,;!?”’])',r'\1 না',t)
  for a,b in(('এই ভাবে','এইভাবে'),('এই কারণে','সেইজন্য'),('সেই ভাবে','সেইভাবে'),('সেই কারণে','সেইজন্য'),('ও চ','ও চ')):t=t.replace(a,b)
  t=re.sub('(?<![\u0980-\u09ff])মারা (?=[যগপ])','মরে ',t)
  out=[];pos=0;tk=list(W.finditer(t));R=[]
  for i,m in enumerate(tk):
    w=m[0]
    if w in V and (w not in D or w in ('বলে',)):
      nx=tk[i+1][0] if i+1<len(tk) else ''
      gap=t[m.end():tk[i+1].start()] if i+1<len(tk) else '।'
      fin=gap.strip()!='' or nx in FIN or (nx in PRO and any(x[0] in REL for x in tk[max(0,i-6):i]))
      if w=='বলে':r='কয়' if fin else 'কই'
      else:r=V[w][0 if fin else 1]
    else:r=word(w)
    R.append([r,w])
  # negation before the verb
  s='';pos=0
  verbs=lambda w:w in V or (w in D and w in VB)
  i=0
  while i<len(tk):
    if tk[i][0]=='না' and i>0 and t[tk[i-1].end():tk[i].start()]==' ' and verbs(tk[i-1][0]):
      R[i-1][0]='ন '+R[i-1][0];R[i][0]='\0'
    i+=1
  for m,r in zip(tk,R):
    g=t[pos:m.start()]
    s+=g+r[0];pos=m.end()
  s+=t[pos:]
  s=s.replace('_',' ').replace(' \0','').replace('\0','')
  s=s.replace('বঅি','বই')
  s=re.sub('(?<![\u0980-\u09ff])ন ন ','ন ',s)
  return re.sub(' +',' ',s).strip()
VB={k for k in D if k in V}
_nonverb=set()
for l in open(H+'words.txt'):
  if l.startswith(('ছিল','যায়','আসে','দেয়','নেয়','পায়','খায়','চায়','বলল')):
    for x in N(l.strip()).split('|'):VB.add(x.split(' ')[0])
exec("_b=set()")
VB|={N(x) for x in 'কোরো থেকো রেখো দেখো হয়ো যেও দিও নিও খেও বোলো করিনি করেনি'.split()}
VB|={k for k in D if k not in {x.split(' ')[0] for l in open(H+'words.txt') for x in N(l.strip()).split('|')}}
def book(c):return [[conv(v) if v else v for v in ch] for ch in c]
if __name__=='__main__':
  d=json.load(open('/root/w/x-bibles-now/bn.json'))
  if len(sys.argv)>1:
    a,b=map(int,sys.argv[1:3]);L=sorted(F,key=lambda w:-F[w])
    print('|'.join(f'{w} {word(w)}' for w in L[a:b] if w not in V and word(w)==w or w not in D and w not in V));sys.exit()
  from multiprocessing import Pool
  bs=list(d['v'])
  with Pool(4) as pool:out=dict(zip(bs,pool.map(book,[d['v'][b] for b in bs],chunksize=1)))
  json.dump({'v':out,'gaps':d.get('gaps',[]),'merged':d.get('merged',[])},open('/root/w/out/ctg.json','w'),ensure_ascii=False)
