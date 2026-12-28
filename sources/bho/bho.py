"""Hindi IRV -> Bhojpuri. python3 bho.py writes out/bho.json; python3 bho.py 'John 3:1-8' prints a trial."""
import json,re,sys,unicodedata,collections
H='/root/w/bho/'
N=lambda s:unicodedata.normalize('NFC',s)
F=json.load(open(H+'freq.json'));F={N(k):v for k,v in F.items()}
D={}
for l in N(open(H+'words.txt').read()).split('\n'):
  for x in l.split('|'):
    if ' ' in x:a,b=x.split(' ',1);D[a]=b
MA='ािीुूेैोौ'
A='ऽ'
# --- verb tables: form name -> Bhojpuri, per person
def reg(b):   # consonant root
  s=b
  return dict(root=b,cj=b+' के',part=b+'ल',p3=b+'ल',p3p=b+'लन',p1=b+'नी',p2=b+'ल'+A,pt=b+'ले',h3=b+'ेला',h3p=b+'ेलन',h1=b+'ीला',h2=b+'ेल'+A,ing=b+'त',obl=b+'े',f3=b+'ी',f3p=b+'िहन',f1=b+'ब',f2=b+'ब'+A,s3=b+'े',s3p=b+'स',s1=b+'ीं',s2=b+A,im=b+'िह'+A,cd=b+'ित')
def caus(b):  # transitive in -aa
  s=b[:-1];v=b+'व'
  return dict(root=b,cj=b+' के',part=v+'ल',p3=s+'वल',p3p=s+'वलन',p1=s+'वनी',p2=s+'वल'+A,pt=s+'वले',h3=v+'ेला',h3p=v+'ेलन',h1=b+'ईला',h2=v+'ेल'+A,ing=v+'त',obl=v+'े',f3=b+'ई',f3p=s+'इहन',f1=b+'इब',f2=s+'इब'+A,s3=v+'े',s3p=v+'स',s1=b+'ईं',s2=v+A,im=s+'इह'+A,cd=s+'इत')
def intr(b):
  s=b[:-1]
  return dict(root=b,cj=b+' के',part=b+'इल',p3=b+'इल',p3p=s+'इलन',p1=s+'इनी',p2=s+'इल'+A,pt=b+'इल',h3=b+'ला',h3p=b+'लन',h1=b+'ईला',h2=b+'ल'+A,ing=b+'त',obl=b+'ए',f3=b+'ई',f3p=s+'इहन',f1=b+'इब',f2=s+'इब'+A,s3=b+'ए',s3p=b+'स',s1=b+'ईं',s2=b,im=s+'इह'+A,cd=s+'इत')
K='root cj part p3 p3p p1 p2 pt h3 h3p h1 h2 ing obl f3 f3p f1 f2 s3 s3p s1 s2 im cd'.split()
IR={k:dict(zip(K,v.split())) for k,v in {
'हो':'हो होके भइल भइल भइलन भइनी भइलऽ भइल होला होलन होईला होलऽ होत होखे होई होइहन होखब होखबऽ होखे होखस होखीं होखऽ होइहऽ होइत',
'जा':'जा जाके गइल गइल गइलन गइनी गइलऽ गइल जाला जालन जाईला जालऽ जात जाए जाई जइहन जाइब जइबऽ जाए जास जाईं जा जइहऽ जाइत',
'आ':'आ आके आइल आइल अइलन अइनी अइलऽ आइल आवेला आवेलन आवीला आवेलऽ आवत आवे आई अइहन आइब अइबऽ आवे आवस आईं आवऽ अइहऽ आइत',
'दे':'दे देके दिहल दिहल दिहलन दिहनी दिहलऽ दिहले देला देलन देईला देलऽ देत देवे दिही दिहन देब देबऽ देवे देस देईं दऽ दिहऽ देत',
'ले':'ले लेके लिहल लिहल लिहलन लिहनी लिहलऽ लिहले लेला लेलन लेईला लेलऽ लेत लेवे लिही लिहन लेब लेबऽ लेवे लेस लेईं लऽ लिहऽ लेत',
'खा':'खा खाके खाइल खाइल खइलन खइनी खइलऽ खइले खाला खालन खाईला खालऽ खात खाए खाई खइहन खाइब खइबऽ खाए खास खाईं खा खइहऽ खाइत',
'पी':'पी पीके पीयल पियल पियलन पियनी पियलऽ पियले पीयेला पीयेलन पीहीला पीयेलऽ पीयत पीये पीही पीहन पीयब पीयबऽ पीये पीयस पीहीं पीयऽ पीहऽ पीहित',
'कर':'कर करके कइल कइल कइलन कइनी कइलऽ कइले करेला करेलन करीला करेलऽ करत करे करी करिहन करब करबऽ करे करस करीं करऽ करिहऽ करित'}.items()}
IR['ला']={k:('ले '+v) for k,v in IR['आ'].items()}
R={}
for l in N(open(H+'roots.txt').read()).split('\n'):
  for x in l.split('|'):
    if ' ' not in x:continue
    a,b=x.split(' ')
    if b[0]=='!' or b.endswith(':LA'):R[a]=IR[a];continue
    if b.endswith(':I'):R[a]=intr(b[:-2])
    elif b.endswith('ा') and len(b)>1:R[a]=caus(b)
    else:R[a]=reg(b)
R['सक']['h3']='सकेला'
# automatic roots from the Hindi text itself
for w,n in F.items():
  if w.endswith('ना') and len(w)>3:
    r=w[:-2]
    if r in R or not (F.get(r+'ता',0)+F.get(r+'ते',0)+F.get(r+'ती',0)>0 or F.get(r+'ने',0)>1 and F.get(r+'कर',0)>0):continue
    if r[-1]=='ा':R[r]=caus(r)
    elif r[-1] not in MA and r[-1]!='्':R[r]=reg(r)
TR=set() # filled below: roots that take ने
V={}
def put(w,r,t,extra=0):
  w=N(w)
  if w not in V:V[w]=(r,t)
IRP={'हो':('हुआ','हुए','हुई','हुईं'),'जा':('गया','गए','गई','गईं'),'दे':('दिया','दिए','दी','दीं'),'ले':('लिया','लिए','ली','लीं'),'कर':('किया','किए','की','कीं'),'पी':('पिया','पिए','पी','पीं')}
for r in R:
  c=r[-1] in MA or r=='आ'
  p=IRP.get(r) or ((r+'या',r+'ए',r+'ई',r+'ईं') if c else (r+'ा',r+'े',r+'ी',r+'ीं'))
  if r in('सो','रो','धो','बो','खो','ढो'):p=(r+'या',r+'ए',r+'ई',r+'ईं')
  if r=='जी':p=('जिया','जिए','जी','जीं')
  if r=='सी':p=('सिया','सिए','सी','सीं')
  if r=='छू':p=('छुआ','छुए','छुई','छुईं')
  for w,t in zip(p,('Ps','Pp','Pf','Pq')):
    if (r,w) not in(('कर','की'),('ले','लिए'),('पी','पी'),('जी','जी'),('सी','सी')):put(w,r,t)
  put(p[1].replace('ए','ये'),r,'Pp')
  put(r+'ता',r,'Hs');put(r+'ते',r,'Hp');put(r+'ती',r,'Hf');put(r+'तीं',r,'Hq')
  put(r+'ना',r,'I');put(r+'ने',r,'O');put(r+'नी',r,'I')
  put(r+'कर',r,'C');put(r+'करके',r,'C')
  put(r+'नेवाला',r,'W');put(r+'नेवाले',r,'W');put(r+'नेवाली',r,'Wf');put(r+'नेवालों',r,'Wo')
  if c and r not in('दे','ले','हो'):
    z=dict(f1='ऊँगा',f3='एगा',f3p='एँगे',f2='ओगे',s1='ऊँ',s3='ए',s3p='एँ',s2='ओ')
  elif r in('दे','ले'):
    q=r[0];z=None
    for t,w in dict(f1='ूँगा',f3='ेगा',f3p='ेंगे',f2='ोगे',s1='ूँ',s3p='ें',s2='ो').items():put(q+w,r,t)
    put(q+'ेगी',r,'f3');put(q+'ूँगी',r,'f1');put(q+'ेंगी',r,'f3p')
  elif r=='हो':
    z=None
    for w,t in dict(होऊँगा='f1',हूँगा='f1',होगा='f3',होगी='f3',होंगे='f3p',होंगी='f3p',होगे='f2',होगी_='f3',होऊँ='s1',होए='s3',हों='s3p',होओ='s2',होवे='s3').items():put(w,r,t)
  else:z=dict(f1='ूँगा',f3='ेगा',f3p='ेंगे',f2='ोगे',s1='ूँ',s3='े',s3p='ें',s2='ो')
  if z:
    for t,x in z.items():
      put(r+x,r,t)
      if x.endswith('गा'):put(r+x[:-1]+'ी',r,t)
      if x.endswith('गे'):put(r+x[:-1]+'ी',r,t)
      if 'एँ' in x:put(r+x.replace('एँ','एं'),r,t)
    if r=='पी':
      for w,t in dict(पीऊँगा='f1',पीएगा='f3',पीएँगे='f3p',पीओगे='f2',पिओ='s2',पीए='s3').items():put(w,r,t)
  put(r+('इए' if c else 'िए'),r,'s1');put(r+('इये' if c else 'िये'),r,'s1')
for r in R:put(r,r,'R')
for w in 'झाड़ी घटी सामने घुटने टुकड़े पहले दाने ताने बदले पाले जोड़ी चोटी बाटी घड़ी गाड़ी नापा जोड़े बाँटा माला माले ढाले ताले ताला डाली गड़े जूते साधे सीधे सीधी सीधा आपे पूजा आती_ सजा हरी हरे भरोसा गिनती चढ़ाई लड़ाई कमाई चराई बुवाई दुहाई सुनवाई बड़ाई भलाई छाती बत्ती बस्ती गले मेले ठीक फिर बस की पर जन्म हार फूल फल भर मन समझ बैर मेल सा भला सोना सोने गाए माने जी सी हो दे'.split():
  if w in('हो','दे'):continue
  V.pop(N(w),None)
V[N('किया')]=('कर','Ps')
for a,b in(('दीजि','दे'),('लीजि','ले'),('कीजि','कर')):
  for z in('ए','ये'):V[N(a+z)]=(b,'s1')
for w in list(V):
  if w in D and w not in('बचा','जल','होकर','लेकर'):V.pop(w)
COP={'है':'c3','हैं':'c3p','हूँ':'c1','हो':'c2','था':'w3','थे':'w3p','थी':'w3','थीं':'w3p'}
PRE={'1':'बानी','2':'बाड़'+A,'3':'बा','3p':'बाड़न'}
PAS={'1':'रहनी','2':'रहल'+A,'3':'रहे','3p':'रहलन'}
NEGP={'1':'नइखीं','2':'नइख'+A,'3':'नइखे','3p':'नइखन'}
HON=set('यीशु परमेश्वर यहोवा प्रभु मूसा दाऊद राजा अब्राहम याकूब इसहाक यूसुफ पतरस पौलुस यूहन्ना हारून शाऊल सुलैमान यहोशू शमूएल एलिय्याह एलीशा यिर्मयाह यशायाह मसीह फ़िरौन पिलातुस हेरोदेस नबी याजक दूत स्वर्गदूत अय्यूब नूह अब्राम योनातान पिता गिदोन शिमशोन दानिय्येल नबूकदनेस्सर हिजकिय्याह मरियम सारा एस्तेर मोर्दकै एसाव लाबान बिलाम योआब अबशालोम आसा अहाब येहू यारोबाम शमौन'.split())
HON={N(x) for x in HON}
SUB=HON|{N(x) for x in 'लोग प्रजा सेना मनुष्य पुरुष स्त्री कोई वह यह वे ये जो कौन दास पुत्र भाई याजकों'.split()}
POST=set('ने को का की के से में पर तक लिये लिए पास साथ समान ओर द्वारा'.split())
PH=[tuple(x.split('=')) for x in N(open(H+'phrases.txt').read()).strip().split('\n')]
W=re.compile('[\u0900-\u0963\u0971-\u097f]+(?:-[\u0900-\u0963\u0971-\u097f]+)*')
def noun(w):
  if w in D:return D[w]
  if '-' in w:return '-'.join(noun(x) if x not in V else x for x in w.split('-'))
  for a,b in(('ियों','ियन'),('ओं','अन'),('ों','न')):
    if w.endswith(a) and len(w)>len(a)+1:
      s=w[:-len(a)]
      if a=='ियों':
        return (D.get(s+'ी') or snd(s+'ी'))[:-1]+'ियन' if (D.get(s+'ी') or s+'ी').endswith('ी') else snd(s)+'ियन'
      if a=='ओं':return (D.get(s) or snd(s))+' लोग' if s.endswith(('ा','ु')) and s in PEOPLE else (D.get(s) or snd(s))+'अन' if s[-1]!='ा' else (D.get(s) or snd(s))[:-1]+'न'
      b=D.get(s) or D.get(s+'ा') or snd(s)
      if b.endswith('ी'):return b[:-1]+'ियन'
      b=re.sub('ा$','',b)
      return b+'न' if b[-1] not in MA else b+'अन'
  for a,b in(('ियाँ','ी'),('ियां','ी'),('ाएँ','ा'),('ाएं','ा'),('ुएँ','ु'),('ें','')):
    if w.endswith(a) and len(w)>len(a)+1:
      s=w[:-len(a)]+b
      if F.get(s,0)>0 or a!='ें':return D.get(s) or snd(s)
  if w.endswith('े') and len(w)>2 and F.get(w[:-1]+'ा',0)>0:
    s=w[:-1]+'ा';return D.get(s) or snd(s)
  return snd(w)
PEOPLE={N(x) for x in 'राजा नेता दाता वक्ता माता पिता श्रोता कर्ता भविष्यद्वक्ता देवता'.split()}
INTR=set(N('बोल भूल ला टल आ बैठ उठ निकल चल पहुँच गिर मर लौट मिल रह बच भाग उतर चढ़ बन लग पड़ ठहर बढ़ घट फैल कट सूख काँप थक सो रो फूट टूट जाग दौड़ जल मिट बस हट फिर घूम बीत रुक झुक जी डूब छिप डर बह गूँज चमक जन्म घबरा उग पक खुल छूट चुक सक जुड़ बिगड़ भटक बुझ बिखर घिर फँस फल गल सड़ उपज दिख दीख उजड़').split())
def nx_(w,gap,i):
  if i+1>=len(w) or gap[i].strip():return False
  y=w[i+1];return y in('सब','दोनों','दो','तीन','तीनों','ही') or (y not in V and re.search('(ें|याँ|एँ|यां)$',y) is not None)
def sing(x):
  if x=='लोगों':return 'लोग'
  s=x[:-2]
  if x.endswith('ियों'):s=x[:-4]+'ी'
  elif x.endswith('इयों'):s=x[:-4]+'ई'
  elif x.endswith('ों') and not x.endswith('ओं'):s=x[:-2]+'ा' if F.get(x[:-2]+'ा',0)>F.get(x[:-2],0) else x[:-2]
  y=D.get(s,s);return re.sub(' लोग$','',y)
NAME=re.compile('(य्याह|एल|आह)$')
def snd(w):
  return w
def conv(t):
  t=N(t)
  t=t.replace('अतः','इसलिए')
  hold=[]
  for a,b in PH:
    if a in t:
      t=re.sub('(?<![\u0900-\u0963])'+a+'(?![\u0900-\u0963])',lambda m:(hold.append(b),chr(0xe000+len(hold)-1))[1],t)
  tk=list(W.finditer(t));w=[m[0] for m in tk];n=len(w)
  gap=[t[tk[i].end():tk[i+1].start()] if i+1<n else '।' for i in range(n)]
  pre=[(gap[i-1] if i else '।') for i in range(n)]
  R1=[None]*n;subj='3';hon=False;erg=False;drop=set()
  adj=lambda i:gap[i].strip()==''
  pp=lambda i:(adj(i) and i+1<n and (w[i+1] in POST or w[i+1]=='सब' and i+2<n and w[i+2] in POST)) or (gap[i].strip()!='' and '\ue000'<=gap[i].strip()[0]<='\uf8ff' and hold[ord(gap[i].strip()[0])-0xe000].split(' ')[0] in('के','खातिर','नियन'))
  ov={};seen=True;mark=False;stack=None
  i=0
  def pers(form): # person for ambiguous Hindi forms
    return subj
  while i<n:
    x=w[i]
    if re.search('[।?!“”‘’;:]',pre[i]):
      if re.search('[।?!“”‘’]',pre[i]):subj='3';hon=False;erg=False
    if re.search('[।?!“”‘’]',pre[i]):seen=True;mark=False
    if x=='जो' and i and w[i-1] not in('मैं','तू','तुम','हम','हे') and subj!='3' and stack is None:stack=(subj,erg,hon,seen);subj='3';erg=False;hon=False;keep=True
    elif stack and i and (w[i-1] in COP or V.get(w[i-1],('',''))[1][:1] in('P','f','s')) and not(x in COP):subj,erg,hon,seen=stack;stack=None
    if re.search('[।?!“”‘’]',pre[i]):stack=None
    if x in('ताकि','यदि','चाहे','तक','जबतक','ऐसा'):mark=True
    if x in('मैं','मैंने','हम','हमने') and not pp(i) and not(x=='हम' and erg and not seen):subj='1';hon=False;erg=x.endswith('ने');seen=not erg
    elif x in('तू','तूने','तुम','तुमने') and not pp(i) and not(x=='तुम' and erg and not seen):subj='2';hon=False;erg=x.endswith('ने');seen=not erg
    elif x=='ने':subj='3';erg=True;hon=True;seen=False
    elif x in('उसने','उन्होंने','जिसने','किसने','जिन्होंने','इसने'):subj='3';erg=True;hon=True;seen=False
    elif x in SUB and not pp(i) and not(erg and not seen):subj='3';hon=x in HON;erg=False
    if x=='की' and (re.search('[।?!”’;]',gap[i]) or adj(i) and i+1<n and (w[i+1] in COP or w[i+1] in V and V[w[i+1]][0]=='जा')) and i and pre[i].strip()=='':V_=('कर','Pf')
    else:V_=None
    if x in COP:
      p=subj
      if x=='हूँ':p='1'
      elif x=='हो':
        p='2'
        if not(subj=='2') or (i+1<n and adj(i) and w[i+1] in V and V[w[i+1]][1][0] in 'PHfsOIC'):  # subjunctive/root हो
          nx=w[i+1] if i+1<n and adj(i) else ''
          R1[i]='हो' if nx in V or nx in('गया','गए','गई') else ('होखे' if subj!='2' else IR['हो']['s2'])
          i+=1;continue
      elif x in('है','था','थी') and p=='1':p='3'
      elif x in('हैं','थे','थीं'):p=subj if subj!='3' else '3p'
      seen=True
      if x=='थी' and p=='3p':p='3'
      if p=='3' and hon and x!='थी' and not(i+1<n and w[i+1]=='कि') and not(i and w[i-1] in('अवश्य','यह','आवश्यक','उचित')):p='3p'
      T=PAS if x[0]=='थ' else PRE
      pv=w[i-1] if i and adj(i-1) else ''
      if pv=='नहीं' and T is PRE:R1[i-1]='';R1[i]=NEGP[p]
      else:R1[i]=T[p]
      i+=1;continue
    if V_ or x in V and not(x in D and V[x][1]=='R' and not(x=='जल' and i+1<n and adj(i) and w[i+1] in('रहा','रहे','रही','गया','गई','गए','जाए','जाता','जाती','जाएगा','जाएगी','जाते','उठी','उठा'))):
      r,ty=V_ or V[x];nx=w[i+1] if i+1<n and adj(i) else '';end=not adj(i) or i+1>=n
      nt=V.get(nx,(None,''))
      if i in ov:r=ov[i]
      if x=='रहे' and nx not in COP and not erg:R1[i]='रहे';i+=1;continue
      if ty[0]=='P' and x in R and nt[0] in('सक','दे','ले','चुक','डाल','रख'):r,ty=x,'R'
      if ty[0]=='P' and x in R and nx in('रहा','रहे','रही'):r,ty=x,'R'
      if ty=='Pp' and x not in('दिखाई',) and nt[0]!='रख' and nx not in COP and nx not in('हुए','हुआ','हुई') and not erg and r not in('हो','जा') and nt[0]!='जा' and (r not in INTR or mark or i and w[i-1]=='न'):ty='s3'
      if ty=='R' and r in('दे','ले') and end and subj=='3' and (mark or 'कि' in w[max(0,i-8):i]):ty='s3'
      T=R[r]
      if x=='दिखाई' and nt[0]=='दे':R1[i]='';ov[i+1]='दिख';erg=False;i+=1;continue
      if ty=='Pp' and nt[0]=='रख':R1[i]=T['pt'];i+=1;continue
      if ty[0]=='P' and nx in('हो','हों') and subj!='2':R1[i]=T['pt'] if erg else T['part'];i+=1;continue
      if r=='चल' and x=='चला' and nt[0]=='आ':R1[i]='चल';i+=1;continue
      if ty[0]=='P' and nt[1][:1] in('P','H') and nt[0] not in('हो','कर') and not erg and r!=nt[0]:R1[i]=T['part'];i+=1;continue
      if ty[0] in 'PHfs':seen=True
      if ty[0]=='P' and nt[0]=='कर' and nt[1][0]=='H' and not erg:R1[i]='';ov[i+1]=r;i+=1;continue
      if r=='चल' and ty[0]=='P' and nt[0]=='जा':R1[i]='चल';i+=1;continue
      aux=nx if nx in COP else ''
      if ty[0]=='H' and ty!='H':
        pl=ty in('Hp','Hq')
        if aux and not(nx=='हो' and subj!='2'):
          if nx[0]=='थ':
            p=subj if subj in '12' and not(subj=='1' and 0) else ('3p' if nx in('थे','थीं') or hon else '3')
            R1[i]=T['ing'];R1[i+1]=PAS[p];i+=2;continue
          p='1' if nx=='हूँ' else '2' if nx=='हो' else (subj if nx=='हैं' and subj!='3' else '3p' if nx=='हैं' else '2' if subj=='2' and ty!='Hf' else '3p' if hon else '3')
          R1[i]=T['h'+p];R1[i+1]='';i+=2;continue
        if nx in('हुए','हुआ','हुई'):R1[i]=T['ing'];R1[i+1]='';i+=2;continue
        if nx=='ही':R1[i]=T['ing']+' ही';R1[i+1]='';i+=2;continue
        if nx in V or ty=='Hp' and not end:R1[i]=T['ing'];i+=1;continue
        # bare habitual: present after a negative, otherwise conditional
        neg=i and w[i-1] in('नहीं','न')
        R1[i]=T['h'+('3p' if pl and subj=='3' or hon and subj=='3' else subj)] if neg or not re.search('यदि|काश',t) else T['cd'];i+=1;continue
      if ty[0]=='P':
        p=subj if subj in '12' else('3p' if erg or hon or r not in INTR and r not in('हो','जा') or ty in('Pp','Pq') else '3')
        if nx in('हुआ','हुए','हुई'):R1[i]=T['part'];R1[i+1]='';i+=2;continue
        if nt[0]=='जा' or nx in('गया','गए','गई','जाए','जाएगा'):R1[i]=T['part'];i+=1;continue
        if nt[0]=='कर' and nt[1][0]!='P':R1[i]=T['part'];i+=1;continue
        if aux and not(nx=='हो' and subj!='2'):
          q='1' if nx=='हूँ' else '2' if nx=='हो' else p
          tr=erg
          R1[i]=T['pt'] if tr else T['part']
          R1[i+1]=(PAS if nx[0]=='थ' else PRE)[q];i+=2;continue
        if r=='रह' and i and adj(i-1) and w[i-1] in V and V[w[i-1]][1]=='R': # progressive
          pass
        if nx and nx not in V and nx not in D and ty in('Pp',) and not end and pre[i].strip()=='' and not erg and subj=='3' and F.get(nx,0)>0 and nx not in COP and 0:
          R1[i]=T['part'];i+=1;continue
        R1[i]=T['p'+p];i+=1;continue
      if ty=='R':
        if nx in('रहा','रहे','रही'):
          a2=w[i+2] if i+2<n and adj(i+1) else ''
          if a2 in('होगा','होंगे','होगी','हो','हों'):R1[i]=T['root'];R1[i+1]='रहल';i+=2;continue
          if a2 in COP:
            q='1' if a2=='हूँ' else '2' if a2=='हो' else subj if subj=='2' or a2 in('हैं','थे','था') and subj=='1' else '3p' if a2 in('हैं','थे','थीं') or hon else '3'
            if a2[0]=='थ':R1[i]=T['ing'];R1[i+1]='';R1[i+2]=PAS[q]
            else:R1[i]=T['root'];R1[i+1]='रहल';R1[i+2]=PRE[q]
            i+=3;continue
        if nx=='के' or nx=='करके':
          R1[i]=T['cj'];R1[i+1]='';i+=2;continue
        if end and pre[i].strip()=='' or end and i==0:R1[i]=T['s2'];i+=1;continue
        R1[i]=T['root'];i+=1;continue
      if ty=='I':
        if nt[0] in('चाह','पड़') or nx in('चाहिए','चाहिये','है','था','होगा','चाहता','चाहते','चाहा') :R1[i]=T['obl']+' के';i+=1;continue
        if (end or nx=='और') and (subj=='2' or re.search('तू|तेर|तुम|तुझ|हे |अपन',t) and nx!='है' or i and w[i-1] in('न','मत','नहीं')) and x.endswith('ना'):R1[i]=T['im'];i+=1;continue
        R1[i]=T['part'];i+=1;continue
      if ty=='O':R1[i]=T['obl'];i+=1;continue
      if ty=='C':R1[i]=T['cj'];i+=1;continue
      if ty[0]=='W':R1[i]=T['obl']+' '+('वालन' if ty=='Wo' else 'वाली' if ty=='Wf' else 'वाला');i+=1;continue
      if ty[0]=='f':
        q=ty[1:]
        if q=='3' and subj=='2':q='2'
        elif q=='3' and hon and not x.endswith('ी'):q='3p'
        elif q=='3p' and subj=='1':q='1'
        elif q=='3p' and subj=='2':q='2'
        R1[i]=T['f'+q];i+=1;continue
      if ty[0]=='s':
        q=ty[1:]
        if q=='3' and subj=='2':q='2'
        elif q=='3p' and subj=='1':q='1'
        elif q=='3p' and subj=='2':q='2'
        R1[i]=T['s'+q];i+=1;continue
    if x=='आप' and i and w[i-1] in('वह','वे','मैं','तू','यीशु','यहोवा','परमेश्वर','हम','तुम','राजा'):R1[i]='खुद'
    elif x in('हुआ','हुए','हुई') and 0:pass
    elif x=='उत्तर' and not(i+1<n and (V.get(w[i+1],('',))[0]=='दे' or w[i+1] in('में','न','नहीं','के')) or i+2<n and w[i+2] in('दिया','देकर','देने')):R1[i]='उत्तर'
    elif x=='तुम' and pp(i):R1[i]='तोहनी'
    elif x in('ये','वे') and nx_(w,gap,i):R1[i]='ई' if x=='ये' else 'ऊ'
    elif x.endswith('ों') and i+1<n and adj(i) and w[i+1]=='ने' and len(x)>3:R1[i]=sing(x)+' लोग'
    elif x.endswith('ओं') and i+1<n and adj(i) and w[i+1]=='ने':R1[i]=sing(x)+' लोग'
    elif x=='पर' and (pre[i].strip() or i==0):R1[i]='बाकिर'
    elif x=='और' and not(i and pre[i].strip()=='') :R1[i]='आ'
    elif x in('है',):R1[i]='बा'
    else:R1[i]=noun(x)
    i+=1
  s='';pos=0
  for m,r in zip(tk,R1):s+=t[pos:m.start()]+(r if r is not None else m[0]);pos=m.end()
  s+=t[pos:]
  for k,b in enumerate(hold):s=s.replace(chr(0xe000+k),b)
  s=s.replace('_',' ')
  s=re.sub(' +',' ',s);s=re.sub(' ([,।;?!”’])',r'\1',s);s=re.sub('([“‘]) ',r'\1',s)
  s=s.replace('के के ','के ').replace('के खातिर','खातिर') if 0 else re.sub('हमनी के खातिर','हमनी खातिर',s)
  for a in('तोहनी','हमनी','ओह लोग','एह लोग'):
    s=re.sub(a+' के (खातिर|से|में|पर|के)(?![\u0900-\u0963])',a+r' \1',s)
  for a,b in FIX:s=re.sub(a,b,s)
  return s.strip()
FIX=[('कि नीमन बाड़न','कि नीमन बा'),('लिखल बाड़न','लिखल बा'),('लिखल रहलन','लिखल रहे'),('(मन|दिल) (सुद्ध|पवित्र|साफ) बाड़न',r'\1 \2 बा'),('चंगा हो जास','चंगा हो जाईं'),('जात रहले रह(नी|लन)','बीत गइल'),('(बान्ह|चला) के के',r'\1 के'),('“देख,','“देखऽ,'),('चमकलन कि','चमके कि'),('काम खराब रहलन','काम खराब रहे')]
def book(c):return [[conv(v) if v and v!='<range>' else v for v in ch] for ch in c]
if __name__=='__main__':
  d=json.load(open('/root/w/x-bibles-now/hi.json'))
  if len(sys.argv)>1:
    for a in sys.argv[1:]:
      b,r=a.rsplit(' ',1);c,vs=r.split(':');p,q=(vs.split('-')+[vs])[:2]
      for k in range(int(p),int(q)+1):print(k,conv(d['v'][b][int(c)-1][k-1]))
    sys.exit()
  from multiprocessing import Pool
  bs=list(d['v'])
  with Pool(4) as pool:o=dict(zip(bs,pool.map(book,[d['v'][b] for b in bs],chunksize=1)))
  json.dump({'v':o,'gaps':d.get('gaps',[]),'merged':d.get('merged',[])},open('/root/w/out/bho.json','w'),ensure_ascii=False)
